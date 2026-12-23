#!/usr/bin/env node
/**
 * Automates private deployment and Cloudflare wiring for `ami-alkotmanyunk-feedback`
 * and the `a-mi-alkotmanyunk` Pages project.
 *
 * Security invariants:
 * - Reads the private recipient address from `../../private/feedback-delivery.json` (gitignored).
 * - NEVER logs, prints, or writes the recipient address or secrets to stdout, stderr, or tracked files.
 * - Generates a gitignored `../../private/wrangler.feedback.deploy.json` that restricts the
 *   `send_email` binding via `destination_address` to that exact recipient.
 */

import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync, chmodSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const WORKER_DIR = resolve(__dirname, '..');
const REPO_ROOT = resolve(WORKER_DIR, '../..');
const PRIVATE_CONFIG_PATH = resolve(REPO_ROOT, 'private/feedback-delivery.json');
const PRIVATE_WRANGLER_PATH = resolve(REPO_ROOT, 'private/wrangler.feedback.deploy.json');
const WRANGLER_BIN = resolve(WORKER_DIR, 'node_modules/.bin/wrangler');

const DOMAIN = 'amialkotmanyunk.hu';
const PAGES_PROJECT = 'a-mi-alkotmanyunk';
const WORKER_NAME = 'ami-alkotmanyunk-feedback';
const DEFAULT_SENDER = `javaslat@${DOMAIN}`;

export function buildRestrictedWranglerConfig(recipient, enabled = false) {
  if (typeof recipient !== 'string' || !/^[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+$/.test(recipient.trim())) {
    throw new Error('Missing or invalid recipient in private/feedback-delivery.json');
  }
  return {
    name: WORKER_NAME,
    main: resolve(WORKER_DIR, 'src/index.js'),
    compatibility_date: '2026-09-16',
    workers_dev: false,
    preview_urls: false,
    observability: {
      enabled: true,
      head_sampling_rate: 0.1,
      logs: { enabled: true, head_sampling_rate: 1, invocation_logs: false },
      traces: { enabled: true, head_sampling_rate: 0.1 },
    },
    vars: {
      FEEDBACK_ENABLED: enabled ? 'true' : 'false',
      FEEDBACK_HOSTNAMES: DOMAIN,
    },
    send_email: [
      {
        name: 'EMAIL',
        destination_address: recipient.trim(),
      },
    ],
    ratelimits: [
      {
        name: 'FEEDBACK_RATE_LIMIT',
        namespace_id: '1',
        simple: { limit: 5, period: 60 },
      },
    ],
  };
}

function cleanEnv(extra = {}) {
  const env = { ...process.env, WRANGLER_SEND_METRICS: 'false', ...extra };
  for (const key of ['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy']) {
    delete env[key];
  }
  return env;
}

function runWrangler(args, options = {}) {
  return spawnSync(WRANGLER_BIN, args, {
    cwd: WORKER_DIR,
    env: cleanEnv(options.env),
    stdio: options.stdio ?? 'pipe',
    input: options.input,
    encoding: 'utf-8',
  });
}

function readWranglerOAuthToken() {
  if (process.env.CLOUDFLARE_API_TOKEN) return process.env.CLOUDFLARE_API_TOKEN;
  const candidates = [
    resolve(homedir(), 'Library/Preferences/.wrangler/config/default.toml'),
    resolve(homedir(), '.config/.wrangler/config/default.toml'),
    resolve(homedir(), '.wrangler/config/default.toml'),
  ];
  for (const file of candidates) {
    if (!existsSync(file)) continue;
    const content = readFileSync(file, 'utf-8');
    const match = content.match(/oauth_token\s*=\s*"([^"]+)"/);
    if (match?.[1]) return match[1];
  }
  return null;
}

async function cfApi(token, path, options = {}) {
  const response = await fetch(`https://api.cloudflare.com/client/v4${path}`, {
    method: options.method ?? 'GET',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
      ...(options.headers ?? {}),
    },
    body: options.body ? JSON.stringify(options.body) : undefined,
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok || data.success === false) {
    const msg = (data.errors ?? []).map((e) => `${e.code}: ${e.message}`).join('; ') || `HTTP ${response.status}`;
    throw new Error(`Cloudflare API ${options.method ?? 'GET'} ${path} failed: ${msg}`);
  }
  return data.result;
}

async function main() {
  const args = new Set(process.argv.slice(2));
  const prepareOnly = args.has('--prepare-only');
  const forceEnable = args.has('--enable');

  if (!existsSync(PRIVATE_CONFIG_PATH)) {
    throw new Error('private/feedback-delivery.json not found.');
  }
  const privateMeta = JSON.parse(readFileSync(PRIVATE_CONFIG_PATH, 'utf-8'));
  const recipient = privateMeta.recipient?.trim();
  const deployConfig = buildRestrictedWranglerConfig(recipient, false);
  writeFileSync(PRIVATE_WRANGLER_PATH, JSON.stringify(deployConfig, null, 2) + '\n', { mode: 0o600 });
  chmodSync(PRIVATE_WRANGLER_PATH, 0o600);
  console.log('[1/6] Wrote gitignored restricted Wrangler config (send_email.destination_address locked to private recipient).');

  if (prepareOnly) {
    const dryRun = runWrangler(['deploy', '--dry-run', '--config', PRIVATE_WRANGLER_PATH], {
      env: { XDG_CONFIG_HOME: '/tmp/wrangler-xdg' },
    });
    if (dryRun.status !== 0) {
      throw new Error(`Restricted dry-run failed:\n${dryRun.stderr || dryRun.stdout}`);
    }
    console.log('[2/6] Verified restricted Worker bundle via wrangler deploy --dry-run.');
    return;
  }

  for (const key of ['HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy']) {
    delete process.env[key];
  }

  let whoami = runWrangler(['whoami']);
  if (whoami.status !== 0 || /not authenticated/i.test((whoami.stdout || '') + (whoami.stderr || ''))) {
    console.log('[2/6] Wrangler is not authenticated yet. Launching browser login (`wrangler login`)...');
    const login = runWrangler(['login'], { stdio: 'inherit' });
    if (login.status !== 0) {
      throw new Error('Wrangler login did not complete.');
    }
    whoami = runWrangler(['whoami']);
  }

  const token = readWranglerOAuthToken();
  if (!token) {
    throw new Error('Could not locate Cloudflare OAuth/API token after authentication.');
  }

  const accounts = await cfApi(token, '/accounts');
  if (!Array.isArray(accounts) || !accounts.length) {
    throw new Error('No Cloudflare accounts accessible with current token.');
  }
  const accountId = accounts[0].id;
  const zones = await cfApi(token, `/zones?name=${encodeURIComponent(DOMAIN)}`);
  const zoneId = zones?.[0]?.id;
  console.log(`[2/6] Authenticated with Cloudflare account ${accountId}${zoneId ? ` (zone ${zoneId} for ${DOMAIN})` : ''}.`);

  // Step 3: Check or create Turnstile widget for amialkotmanyunk.hu
  let sitekey = privateMeta.turnstile_site_key || '';
  let turnstileSecret = privateMeta.turnstile_secret || '';
  const widgets = await cfApi(token, `/accounts/${accountId}/challenges/widgets`);
  const existingWidget = Array.isArray(widgets)
    ? widgets.find((w) => Array.isArray(w.domains) && w.domains.includes(DOMAIN))
    : null;

  if (existingWidget) {
    sitekey = existingWidget.sitekey;
    const detail = await cfApi(token, `/accounts/${accountId}/challenges/widgets/${sitekey}`);
    turnstileSecret = detail.secret || turnstileSecret;
    console.log(`[3/6] Found existing Turnstile widget for ${DOMAIN} (sitekey: ${sitekey}).`);
  } else {
    const created = await cfApi(token, `/accounts/${accountId}/challenges/widgets`, {
      method: 'POST',
      body: {
        name: 'A mi alkotmányunk — javaslat',
        domains: [DOMAIN],
        mode: 'managed',
        region: 'world',
      },
    });
    sitekey = created.sitekey;
    turnstileSecret = created.secret;
    console.log(`[3/6] Created Turnstile widget for ${DOMAIN} (sitekey: ${sitekey}).`);
  }

  // Step 4: Check or register Email Routing destination address
  let destinationVerified = false;
  try {
    const addresses = await cfApi(token, `/accounts/${accountId}/email/routing/addresses`);
    let entry = Array.isArray(addresses)
      ? addresses.find((a) => typeof a.email === 'string' && a.email.toLowerCase() === recipient.toLowerCase())
      : null;
    if (!entry) {
      entry = await cfApi(token, `/accounts/${accountId}/email/routing/addresses`, {
        method: 'POST',
        body: { email: recipient },
      });
      console.log('[4/6] Registered private destination address in Cloudflare Email Routing (verification email sent to recipient inbox).');
    } else {
      destinationVerified = Boolean(entry.verified);
      console.log(`[4/6] Private destination address is registered in Cloudflare Email Routing (verified: ${destinationVerified}).`);
    }
  } catch (err) {
    console.warn(`[4/6] Note: Email Routing destination check returned: ${err.message}`);
  }

  const enableWorker = forceEnable || destinationVerified;
  const activeConfig = buildRestrictedWranglerConfig(recipient, enableWorker);
  writeFileSync(PRIVATE_WRANGLER_PATH, JSON.stringify(activeConfig, null, 2) + '\n', { mode: 0o600 });

  // Step 5: Deploy Worker and upload secrets via stdin
  console.log(`[5/6] Deploying Worker ${WORKER_NAME} (FEEDBACK_ENABLED=${enableWorker})...`);
  const deploy = runWrangler(['deploy', '--config', PRIVATE_WRANGLER_PATH]);
  if (deploy.status !== 0) {
    throw new Error(`Worker deploy failed:\n${deploy.stderr || deploy.stdout}`);
  }

  const secretsPayload = JSON.stringify({
    FEEDBACK_TO: recipient,
    FEEDBACK_FROM: privateMeta.sender || DEFAULT_SENDER,
    TURNSTILE_SECRET: turnstileSecret,
  });
  const secretUpload = runWrangler(['secret', 'bulk', '--config', PRIVATE_WRANGLER_PATH], {
    input: secretsPayload,
  });
  if (secretUpload.status !== 0) {
    throw new Error(`Secret bulk upload failed:\n${secretUpload.stderr || secretUpload.stdout}`);
  }
  console.log(`[5/6] Deployed ${WORKER_NAME} and uploaded FEEDBACK_TO, FEEDBACK_FROM, and TURNSTILE_SECRET.`);

  // Step 6: Bind FEEDBACK service on Cloudflare Pages project `a-mi-alkotmanyunk`
  const project = await cfApi(token, `/accounts/${accountId}/pages/projects/${PAGES_PROJECT}`);
  const prodConfig = project?.deployment_configs?.production ?? {};
  const existingEnvVars = prodConfig.env_vars ?? {};
  const existingServices = prodConfig.services ?? {};

  await cfApi(token, `/accounts/${accountId}/pages/projects/${PAGES_PROJECT}`, {
    method: 'PATCH',
    body: {
      deployment_configs: {
        production: {
          env_vars: {
            ...existingEnvVars,
            NODE_VERSION: { value: '24' },
            PUBLIC_TURNSTILE_SITE_KEY: { value: sitekey },
            PUBLIC_FEEDBACK_ENABLED: { value: enableWorker ? 'true' : 'false' },
          },
          services: {
            ...existingServices,
            FEEDBACK: {
              service: WORKER_NAME,
              environment: 'production',
            },
          },
        },
      },
    },
  });
  console.log(`[6/6] Bound FEEDBACK service and configured production env vars on Pages project ${PAGES_PROJECT} (PUBLIC_FEEDBACK_ENABLED=${enableWorker}).`);

  const updatedMeta = {
    ...privateMeta,
    sender: privateMeta.sender || DEFAULT_SENDER,
    turnstile_site_key: sitekey,
    provider_status: enableWorker
      ? 'configured and enabled'
      : 'worker deployed and bound; awaiting destination email verification click',
    destination_verified: destinationVerified,
    updated_at: new Date().toISOString(),
  };
  writeFileSync(PRIVATE_CONFIG_PATH, JSON.stringify(updatedMeta, null, 2) + '\n', { mode: 0o600 });
}

if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch((err) => {
    console.error(err.message || err);
    process.exit(1);
  });
}

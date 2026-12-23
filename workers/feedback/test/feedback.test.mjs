import { test } from 'node:test';
import assert from 'node:assert/strict';
import { handleFeedback, validate, emailText, failureCode } from '../src/index.js';
import { onRequest } from '../../../site/functions/api/javaslat.js';
import siteWorker from '../../../site/worker/index.js';
import { buildRestrictedWranglerConfig } from '../scripts/provision.mjs';

const input = () => ({ article: '13. cikk', suggestion: 'Pontosítsuk a rendelkezés hatályát.', replacement: '', name: '', email: '', publication: 'private', privacyConsent: true, website: '', turnstileToken: 'valid-test-token' });
function context() {
  const sent = [];
  const keys = [];
  const env = {
    FEEDBACK_ENABLED: 'true', FEEDBACK_HOSTNAMES: 'amialkotmanyunk.hu',
    FEEDBACK_FROM: 'form@example.invalid', FEEDBACK_TO: 'editor@example.invalid',
    TURNSTILE_SECRET: 'test-only-secret',
    FEEDBACK_RATE_LIMIT: { async limit({ key }) { keys.push(key); return { success: true }; } },
    EMAIL: { async send(message) { sent.push(message); return { messageId: 'test-ack' }; } },
  };
  const verify = async () => Response.json({ success: true, action: 'javaslat', hostname: 'amialkotmanyunk.hu' });
  return { sent, keys, env, verify };
}
function request(data = input(), options = {}) {
  return new Request(options.url || 'https://amialkotmanyunk.hu/api/javaslat', {
    method: 'POST', headers: { Origin: 'https://amialkotmanyunk.hu', 'Content-Type': 'application/json', 'CF-Connecting-IP': '192.0.2.1', ...options.headers },
    body: typeof data === 'string' ? data : JSON.stringify(data),
  });
}

test('private anonymous contribution needs no reply address; acknowledgement hides all private configuration', async () => {
  const c = context(); const response = await handleFeedback(request(), c.env, c.verify); const body = await response.json();
  assert.equal(response.status, 200); assert.equal(body.ok, true); assert.match(body.reference, /^[a-f0-9-]{36}$/);
  assert.equal(c.sent.length, 1); assert.equal(c.sent[0].to, c.env.FEEDBACK_TO); assert.equal(c.sent[0].replyTo, undefined);
  assert.ok(!JSON.stringify(body).includes('example.invalid')); assert.ok(!c.keys[0].includes('192.0.2.1'));
  assert.match(c.sent[0].text, /Csak magánjelzés/); assert.equal(response.headers.get('Cache-Control'), 'no-store');
});

test('recipient and sender supplied by a visitor cannot redirect mail; HTML content is escaped', async () => {
  const c = context(); const data = { ...input(), to: 'attacker@example.invalid', from: 'attacker@example.invalid', suggestion: '<script>alert(1)</script>' };
  await handleFeedback(request(data), c.env, c.verify);
  assert.equal(c.sent[0].to, c.env.FEEDBACK_TO); assert.equal(c.sent[0].from.email, c.env.FEEDBACK_FROM);
  assert.ok(c.sent[0].html.includes('&lt;script&gt;')); assert.ok(!c.sent[0].html.includes('<script>'));
});

for (const [name, verification] of [
  ['invalid or replayed token', { success: false }],
  ['wrong action', { success: true, action: 'login', hostname: 'amialkotmanyunk.hu' }],
  ['different host', { success: true, action: 'javaslat', hostname: 'localhost' }],
]) test(name + ' never sends email', async () => {
  const c = context(); const r = await handleFeedback(request(), c.env, async () => Response.json(verification));
  assert.equal(r.status, 403); assert.equal(c.sent.length, 0);
});

test('single-use Siteverify rejection prevents a second send', async () => {
  const c = context(); let used = false;
  const verify = async () => { const success = !used; used = true; return Response.json({ success, action: 'javaslat', hostname: 'amialkotmanyunk.hu' }); };
  assert.equal((await handleFeedback(request(), c.env, verify)).status, 200);
  assert.equal((await handleFeedback(request(), c.env, verify)).status, 403); assert.equal(c.sent.length, 1);
});

test('provider outage or rejection never reports success or leaks its error', async () => {
  const c = context(); c.env.EMAIL.send = async () => { throw new Error('private provider detail editor@example.invalid'); };
  const r = await handleFeedback(request(), c.env, c.verify); const text = await r.text();
  assert.equal(r.status, 503); assert.ok(!text.includes('private provider')); assert.ok(!text.includes('example.invalid')); assert.match(text, /Őrizd meg/);
});

test('a failed send logs the provider code and nothing about the reader or the provider message', async t => {
  const lines = []; for (const m of ['log', 'info', 'warn', 'error', 'debug']) t.mock.method(console, m, (...a) => { lines.push(a.join(' ')); });
  const c = context(); const data = { ...input(), name: 'Teszt Olvasó', email: 'reader@example.invalid' };
  c.env.EMAIL.send = async () => { throw Object.assign(new Error('sender private@example.invalid refused'), { code: 'E_SENDER_DOMAIN_NOT_AVAILABLE' }); };
  const r = await handleFeedback(request(data), c.env, c.verify);
  assert.equal(r.status, 503); assert.ok(!(await r.text()).includes('E_SENDER'));
  assert.deepEqual(lines, ['{"event":"feedback_delivery_failure","code":"E_SENDER_DOMAIN_NOT_AVAILABLE"}']);
});

test('a successful send logs only its random reference', async t => {
  const lines = []; for (const m of ['log', 'info', 'warn', 'error', 'debug']) t.mock.method(console, m, (...a) => { lines.push(a.join(' ')); });
  const c = context(); const r = await handleFeedback(request({ ...input(), name: 'Teszt Olvasó', email: 'reader@example.invalid' }), c.env, c.verify);
  const { reference } = await r.json();
  assert.deepEqual(lines, [JSON.stringify({ event: 'feedback_accepted', reference })]);
});

test('anything that is not a fixed provider code is logged as uncoded', () => {
  for (const code of [undefined, null, 550, 'reader@example.invalid', 'E_X reader@example.invalid', 'E_SENDER\nreader', 'e_lower', 'E_' + 'A'.repeat(61), { toString: () => 'E_FAKE' }]) {
    assert.equal(failureCode({ code, message: 'reader@example.invalid' }), 'uncoded');
  }
  for (const thrown of [undefined, null, 'E_STRING', new Error('E_IN_MESSAGE')]) assert.equal(failureCode(thrown), 'uncoded');
  assert.equal(failureCode(new Error('missing_mail_ack')), 'missing_mail_ack');
});

test('success waits for the email service acknowledgement', async () => {
  const c = context(); let release; let called;
  const waiting = new Promise(resolve => { called = resolve; });
  c.env.EMAIL.send = () => { called(); return new Promise(resolve => { release = resolve; }); };
  let completed = false; const pending = handleFeedback(request(), c.env, c.verify).then(r => { completed = true; return r; });
  await waiting; assert.equal(completed, false); release({ messageId: 'accepted' }); assert.equal((await pending).status, 200);
});

test('cross-origin, unconfigured and rate-limited requests fail before sending', async () => {
  const c = context();
  assert.equal((await handleFeedback(request(input(), { headers: { Origin: 'https://elsewhere.invalid' } }), c.env, c.verify)).status, 403);
  assert.equal((await handleFeedback(request(), { ...c.env, FEEDBACK_ENABLED: 'false' }, c.verify)).status, 503);
  assert.equal((await handleFeedback(request(), { ...c.env, FEEDBACK_RATE_LIMIT: { limit: async () => ({ success: false }) } }, c.verify)).status, 429);
  assert.equal(c.sent.length, 0);
});

test('oversized, malformed and honeypot submissions are rejected', async () => {
  const c = context();
  assert.equal((await handleFeedback(request('x'.repeat(96 * 1024 + 1)), c.env, c.verify)).status, 413);
  assert.equal((await handleFeedback(request('{'), c.env, c.verify)).status, 400);
  assert.equal((await handleFeedback(request({ ...input(), website: 'spam' }), c.env, c.verify)).status, 400);
  assert.equal(c.sent.length, 0);
});

test('validation requires informed consent and publication choice; named quotation requires a name', () => {
  assert.ok(validate({ ...input(), privacyConsent: false }).fields.privacyConsent);
  assert.ok(validate({ ...input(), publication: 'named' }).fields.name);
  assert.ok(validate({ ...input(), publication: 'anything' }).fields.publication);
  assert.ok(validate({ ...input(), email: 'a@example.invalid\r\nBcc: other@example.invalid' }).fields.email);
  assert.ok(validate({ ...input(), suggestion: [] }).fields.suggestion);
  assert.match(emailText({ ...input(), publication: 'anonymous' }, 'reference'), /Név nélkül/);
});

test('Siteverify timeout, upstream failure and missing acknowledgement all fail closed', async () => {
  const c = context();
  assert.equal((await handleFeedback(request(), c.env, async () => { throw new Error('timeout'); })).status, 503);
  assert.equal((await handleFeedback(request(), c.env, async () => new Response('', { status: 500 }))).status, 503);
  c.env.EMAIL.send = async () => undefined;
  assert.equal((await handleFeedback(request(), c.env, c.verify)).status, 503);
});

test('Pages proxy uses its private service binding and returns Hungarian failure when absent', async () => {
  const r = request(); let forwarded;
  const response = await onRequest({ request: r, env: { FEEDBACK: { fetch: async value => { forwarded = value; return Response.json({ ok: true, reference: 'test' }); } } } });
  assert.equal(forwarded, r); assert.equal(response.status, 200);
  const missing = await onRequest({ request: request(), env: {} }); assert.equal(missing.status, 503); assert.match(await missing.text(), /küldés/);
});

test('Site Worker normalizes /api/javaslat/, handles errors in Hungarian, and delegates static assets', async () => {
  const c = context();
  const feedbackBinding = { fetch: async req => handleFeedback(req, c.env, c.verify) };
  const direct = await siteWorker.fetch(request(), { FEEDBACK: feedbackBinding });
  assert.equal(direct.status, 200);
  const trailing = await siteWorker.fetch(request(input(), { url: 'https://amialkotmanyunk.hu/api/javaslat/' }), { FEEDBACK: feedbackBinding });
  assert.equal(trailing.status, 200);
  assert.equal(c.sent.length, 2);

  const methodNotAllowed = await siteWorker.fetch(new Request('https://amialkotmanyunk.hu/api/javaslat', { method: 'GET' }), { FEEDBACK: feedbackBinding });
  assert.equal(methodNotAllowed.status, 405);
  assert.equal(methodNotAllowed.headers.get('Cache-Control'), 'no-store');

  const missingBinding = await siteWorker.fetch(request(), {});
  assert.equal(missingBinding.status, 503);
  assert.match(await missingBinding.text(), /küldés/);

  const throwingBinding = await siteWorker.fetch(request(), { FEEDBACK: { fetch: async () => { throw new Error('down'); } } });
  assert.equal(throwingBinding.status, 503);

  let assetUrl = '';
  const assetResponse = await siteWorker.fetch(new Request('https://amialkotmanyunk.hu/alkotmany/'), {
    ASSETS: { fetch: async req => { assetUrl = req.url; return new Response('ok'); } },
  });
  assert.equal(assetResponse.status, 200);
  assert.equal(assetUrl, 'https://amialkotmanyunk.hu/alkotmany/');
});

test('restricted deployment config locks send_email destination_address and rejects invalid recipients', () => {
  const cfg = buildRestrictedWranglerConfig('editor@example.invalid', true);
  assert.equal(cfg.send_email[0].destination_address, 'editor@example.invalid');
  assert.equal(cfg.vars.FEEDBACK_ENABLED, 'true');
  assert.equal(cfg.workers_dev, false);
  assert.deepEqual(cfg.observability.logs, { enabled: true, head_sampling_rate: 1, invocation_logs: false });
  assert.throws(() => buildRestrictedWranglerConfig(''));
});

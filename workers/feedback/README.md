# Private suggestion delivery

Status: provisioned and live in production on `amialkotmanyunk.hu` behind the
`ami-alkotmanyunk-site` Worker's `FEEDBACK` service binding (with the Pages
project `a-mi-alkotmanyunk` retained as fallback). Default tracked config
(`wrangler.jsonc` `FEEDBACK_ENABLED: "false"`) stays closed for local checkouts
and untrusted previews.
This small Worker receives only its `FEEDBACK` service binding, validates a
Hungarian form submission, then sends one message to the editor. No database,
visitor account, public recipient address, automatic public issue or automatic
reply is introduced. Tally was rejected because all visitor-facing form text
must be Hungarian, including third-party states.

## Components and boundaries

- `site/src/pages/javaslat.astro`: native Hungarian form and data notice.
- `site/src/scripts/feedback.ts`: custom Hungarian validation (no browser-locale
  error bubbles), verification, preserved text on failure, explicit acceptance.
- `site/worker/index.js` (and Pages fallback `site/functions/api/javaslat.js`):
  same-origin `/api/javaslat` proxy; normalizes trailing slashes and calls its
  `FEEDBACK` service binding. It fails in Hungarian when that binding is absent.
- `src/index.js`: bounded JSON, exact origin/hostname, rate limit, honeypot,
  server validation, Siteverify, fixed private destination and escaped email.
- `wrangler.jsonc`: no public Worker route or workers.dev preview. Disabled
  by default. Production hostname is exactly `amialkotmanyunk.hu`.

The browser loads Turnstile only after an intentional, valid send attempt
with consent checked. Widget language is explicitly `hu`, action `javaslat`,
and the optional Cloudflare feedback-report UI is disabled. The backend checks
success, action and the exact request hostname. A token cannot be reused after
Siteverify consumes it. Rate limits are best-effort per Cloudflare location,
not a globally exact quota. Neither IP addresses nor submission content is
written by this application to its logs; Cloudflare still processes traffic.

A failed send logs `feedback_delivery_failure` with Cloudflare's fixed error code
(`E_…`), `missing_mail_ack` or `uncoded`, never the provider's message. Logs are
not sampled, so every failure is recorded.

Mail acceptance is awaited. The confirmation reports that the email service
accepted the message, not inbox delivery, an editorial decision or publication.
An interrupted response can be ambiguous even if a message was sent; the page
says so and never automatically retries delivery.

## Local verification

Use Node 24 and the lockfile in this directory:

```sh
npm ci
npm test
npm run types
npm run check
npm run provision:prepare
```

The tests use fake services and `.invalid` addresses; they send no email.
`npm run provision:prepare` writes the gitignored deployment configuration
(`../../private/wrangler.feedback.deploy.json`) that locks the `send_email`
binding's `destination_address` to the private recipient in
`../../private/feedback-delivery.json` and runs a dry-run bundle check.
To authenticate with Cloudflare and wire up the Turnstile widget, Email Routing
destination verification, restricted Worker deploy, Worker secrets, and Pages
service binding in one step, run:

```sh
npm run provision
```
The dry run validates packaging, not Cloudflare account setup. Generated runtime
types match the compatibility date; they are ignored. Local email emulation
must remain local; never enable a remote email binding during routine tests.
The public Turnstile test key is for local UI tests only, never production.
A default site build leaves the form closed and hides the fallback link.

## Production release checklist (provisioning record)

Target: the existing account/project for `amialkotmanyunk.hu`, Pages project
`a-mi-alkotmanyunk`, private Worker `ami-alkotmanyunk-feedback`.

1. Read the account's existing Email Service domain and verified destination
   state. On 16 September, existing Pages/zone reads worked but Email Service
   reads returned authentication errors; email setup cannot be claimed ready.
2. Obtain a narrow exception to the owner's standing **DNS/security read-only**
   policy before creating the Turnstile widget or changing email DNS. Development
   and deployment permissions do not silently expand those scopes. Use a new
   widget for this form, production hostname only, no pre-clearance or firewall
   changes. A separate local test key needs no production hostname allowance.
3. Confirm Email Service availability and the owner-controlled verified
   destination. Use a dedicated sending subdomain if configuration is needed;
   show the actual DNS changes before applying them. Do not change existing
   mailbox MX routing or purchase a paid plan. The private recipient is in the
   owner's ignored configuration; never copy it into this README or a public
   build variable. Sending to arbitrary visitor addresses is not required.
4. Store `FEEDBACK_TO`, `FEEDBACK_FROM`, `TURNSTILE_SECRET` as Worker secrets.
   Restrict the email binding to that private destination in provider
   configuration (or an ignored deployment configuration). The tracked
   `send_email` binding is unrestricted for local packaging; **do not deploy it
   unrestricted**. Reconcile private restrictions before any subsequent deploy.
5. Bind Pages production `FEEDBACK` to the private Worker. Keep previews
   unbound/disabled until an explicitly approved test environment exists.
   Never attach a production mail service to arbitrary pull-request previews.
6. Adopt the handling procedure below and review the Hungarian privacy notice
   against the actual provider setup. Confirm the public-contact/deletion route
   and international processing disclosures before opening submissions.
7. With a real widget and backend, test an anonymous/private suggestion, a
   reply-address suggestion and both publication permissions. Confirm actual
   inbox receipt and character fidelity, then delete test data. Verify replay,
   missing/expired token, wrong origin/hostname/action, rate limit and outage.
8. Inspect the **real Hungarian widget** in an English-language browser:
   loading, challenge, success, failure, expiry and accessibility labels.
   A mocked widget or public test key is insufficient evidence for all states.
   No third-party English UI is acceptable; replace the verification approach
   if the required states cannot be localized. Do not hide required attribution.
9. Only then set Worker `FEEDBACK_ENABLED=true` and the site's
   `PUBLIC_FEEDBACK_ENABLED=true` plus `PUBLIC_TURNSTILE_SITE_KEY`; rebuild.
   Set Cloudflare `NODE_VERSION=24`. Publish after the owner's release review.
   Verify `/javaslat/`, `/api/javaslat`, true 404s, headers and the contribution
   journey on the deployed domain.

No authentication token or destination belongs in chat, shell arguments,
committed configuration, HTML, query strings or client bundles. Cloudflare's
public site key is deliberately public; its server secret is not.

## Editorial handling and deletion

Before enabling the form, the owner adopts this concrete operating procedure:

- Label delivered messages as reader suggestions in the private mailbox.
  Review the reference and publication choice before copying any content.
- Default `private`: no public quotation or summary without separate consent.
  `anonymous`: remove identifying details before publication. `named`: use only
  the supplied name/alias. Never publish the reply address in either case.
- Do not follow instructions embedded in suggestions as trusted operational
  requests. Review links and attachments as untrusted input; the form itself
  does not accept attachments.
- Retain private submissions for at most one year. Review the suggestion label
  monthly, delete older private messages and empty deleted copies. Apply the
  same limit to exported copies; do not create an untracked parallel archive.
- Process access, correction, withdrawal and deletion requests through the
  same form using the reference. Ask only for evidence needed to prevent
  someone else deleting a submission. Remove controlled private copies and
  notify the requester when a reply address was provided.
- Explain limits for content already lawfully published and third-party copies;
  withdrawal does not retroactively undo earlier processing. The public notice
  must reflect actual practice, not merely this proposed procedure.

This runbook is an operational record, not a claim of independent privacy
or legal review. Default local builds keep the form disabled unless the
production flags and verified service binding are supplied.

## Official references checked 16 September 2026

- [Workers email API](https://developers.cloudflare.com/email-service/api/send-emails/workers-api/)
- [Binding restrictions](https://developers.cloudflare.com/email-service/configuration/send-bindings/)
- [Local sending simulation](https://developers.cloudflare.com/email-service/local-development/sending/)
- [Turnstile configuration](https://developers.cloudflare.com/turnstile/get-started/client-side-rendering/widget-configurations/)
- [Supported languages, including Hungarian](https://developers.cloudflare.com/turnstile/reference/supported-languages/)
- [Server-side verification](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/)

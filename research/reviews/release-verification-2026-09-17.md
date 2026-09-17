# Discussion release verification — 17 September 2026

The September changes are prepared locally on `codex/media-launch-refresh`
from `5f3e77d`. This record describes what was checked, not independent legal
approval, native proofreading, a published release or successful mail delivery.

## Constitutional and research review

- Appointment and promulgation scenario reviews cover E1/E2. The rights review
  and two final reports cover the remaining repaired clauses and their coupled
  procedures. Together the final reviewers use all seven requested perspectives.
- The lifecycle reviewer found three residual defects: repeated confidence
  refusals could reset formation; withholding an oath opportunity could defeat
  an election; and electing a Prime Minister during the dissolution-execution
  window did not clearly stop dissolution. All were repaired in EN/HU and
  reread by that reviewer. No remaining blocker was identified in either final
  review's stated scope.
- The Hungarian companion was synchronized after those changes, including the
  45-day minimum formation period and affected electoral-mandate bridges.
- Source repairs preserve the original 234-entry inventory. The generated live
  inventory has 236 entries / 24 identifiers; this is not blanket verification.
- Eleven labelled statistical checks for ten selected claims pass against the
  pinned Characteristics data. Missing chronology data, imputed coding and
  limits of prevalence/causal inference remain explicit in the evidence errata.
- No article was upgraded to hu-final. The exact reviewed or metadata-only
  pairs are attributed in the bilingual ledger; unchanged pairs retain their
  baseline-import status without a newly invented semantic review.

## Mechanical and application checks

| Check | Result and scope |
| --- | --- |
| Complete bilingual consistency | Pass: 102 units in both languages, reference metadata/prose, full masters, SKELETON, CROSS-REFS, glossary/schema checks and exact source/body hashes. |
| Python regression/mutation tests | 17 pass, including omission/duplicate detection, HU references, whole-master comparison and changed-source review tracking. |
| CI label/security tests | 11 pass against mocked APIs. No GitHub comments or labels were sent. |
| Feedback backend/proxy tests | 13 pass with fake Siteverify/email bindings. Validate origin/action/hostname, replay rejection, consent/publication choices, size/rate checks, escaping, fixed recipient and waiting for provider acceptance. No email sent. |
| Site type checks | 0 errors, 0 warnings, 0 hints across 30 Astro files. |
| Default static build | 213 HTML pages, 212 sitemap URLs, 207 indexed pages in HU/EN. Form is absent/closed and fallback link hidden. |
| Worker packaging | Wrangler dry run passed; generated binding types inspected. This is not a workerd integration or account-configuration test. |
| Dependency advisories | Site audit reported zero known advisories on 15 September; a dated observation, not a general security guarantee. |
| Whitespace / private destination | Diff checked; private delivery address checked against indexed text, changed public files and generated site. No address belongs in client or public configuration. |

An attempted optional Miniflare runtime harness did not execute: the installed
version's configuration API differed from the harness. It is not counted as a
passing runtime test. The production email/widget integration remains untested.

The in-project `site/dist` directory accumulated duplicate `index 2.html` /
`index 3.html` files after the initial build. Verification was therefore repeated
into a clean output directory outside the project, followed by Pagefind there:
213 HTML pages, 212 sitemap URLs, 207 indexed pages, no duplicate filenames and
no private recipient in any output file. Use a fresh CI build or equivalently
clean verified output for deployment; do not upload the stale local directory.

## Rendered website and language checks

Local Chrome checks exercised both-language search, article counterparts,
mobile contents, keyboard focus, no-JavaScript reading and overflow. Earlier
seven-page axe checks reported no detected violations; that is not full
assistive-technology certification. Reader screenshots and QA scripts are
local review artifacts outside the repository.

The native form was tested at 1440px desktop and 390px mobile widths with an
English browser locale. Required-field focus, clause prefill, private default,
separate consent, name-required-for-credit, preserved text on failure, successful
reset, no-JS explanation and absence of horizontal overflow passed. Siteverify
and delivery were mocked for these form-flow checks.

Actual Cloudflare public success/failure test keys were also loaded locally;
no mail endpoint was allowed to send. The provider widget visibly displayed
Hungarian success/failure text and Hungarian privacy/help links. The frame's
HTML language attribute remained `en-US` despite its Hungarian visible UI.
Production challenge, expiry and accessibility states therefore remain a
release gate; the screenshot checks do not certify every provider state.
There is no Tally embed or Tally form in the implementation.

Safari, Firefox, real assistive technology, deployed security/cache headers,
edge 404 status, current Lighthouse/CWV and actual inbox receipt were not
verified by these local tests. Old July performance numbers are not reused.

## Exact final text fingerprints

SHA-256 of the local reviewed artifacts (before publication):

| Artifact | SHA-256 |
| --- | --- |
| constitution.md | e939abc854a1d8cd3a4b7be017acb1df75941939e947d5292a99808817a0cc90 |
| alkotmany.md | d71e8ff1dbdf972574b4ddce2156d2cc3e690f0257eb8b50bf6d4279c750a5ef |
| kozertheto-kiadas.md | 53a2bb3065959a80a88eeb8220940c0e329d708395614b97142ecac517703999 |
| research/bilingual-revisions.json | ca396c94142e0ebf25c025aff44d8aaafc7a02dde4ef7bd9768d224598cfef84 |
| site/package-lock.json | bd4c9ee2cdb6c5b4e4dec4006cf794080d424c3ac88c4e6041357b16d5b947c5 |
| workers/feedback/package-lock.json | a0814424c0364ca9dc94448742cfe4a13fc9e53816dfaf4a5eaa88a9c6fe3736 |

## Release actions still open

See HANDOFF and the feedback runbook. Cloudflare Email Service/Turnstile reads
return authentication errors; the requested one-widget security exception has
not been answered. No DNS/security change, paid purchase, actual delivery,
production deployment, outlet submission or public post has been performed.
The native form stays disabled while those setup and language checks are open.
Owner release review and later native legal/prose review remain separate tasks.

## Repository hygiene finding

The final public-file inspection found 4,370 tracked files from `.venv-pass2`,
a compiled Python cache, and `logs/pass2-03/latest_full.pkl`, a serialized
pandas table with country/year/CCP identifiers and source data. These local
runtime/cache artifacts do not belong in the public source snapshot. They are
removed from the index while preserved on disk, with matching ignore rules.
The research dossiers, analysis scripts and aggregate findings are retained.
This is the separate local cleanup commit `2e44321`.

This is a forward-only cleanup, not a history rewrite; the earlier cache remains
in existing history. Any separate history-removal decision needs explicit owner
authorization and coordination. The June removal of named original restricted
files does not establish absence of all derived data copies. When publishing,
land the large environment cleanup separately from the functional release: its
4,000+ files exceed the GitHub REST PR-file limit that the safe label guard
intentionally refuses to treat as a complete file list.

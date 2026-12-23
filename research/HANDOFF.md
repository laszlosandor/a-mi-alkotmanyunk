# HANDOFF

Current state and next actions, updated **2026-12-23**. Historical records live
in [HANDOFF-archive.md](HANDOFF-archive.md); reasons in [DECISIONS.md](DECISIONS.md).

## Release state

The public discussion draft is live on `https://amialkotmanyunk.hu/` and pushed
to `main`. László Sándor has editorial authority. English is the initial
baseline; Hungarian-only contributions are welcome and accepted changes are
reconciled both ways. GitHub is primary; the repository
`laszlosandor/a-mi-alkotmanyunk` has been public since 3 December 2026 (recreated
fresh, see DECISIONS). The private `a-mi-alkotmanyunk-archive` must stay private. The fallback recipient exists only in
ignored private configuration; never publish it in code, documentation or build
output.

## Completed

- Targeted evidence reproduction and errata, with the historical dossiers
  preserved. Source corrections integrated; the dated baseline inventory remains
  distinguishable from the source registers produced in later rounds.
- Paired substantive and translation repairs E1–E9, followed by the October
  style-tightening pass across Articles 42, 48, 54, 57, 63, 67, 83, 84 and 91
  (removing statutory bloat while preserving all anti-capture safeguards) and
  the 2026-10-22 editorial and cross-reference pass (pruning redundant Article 24
  limitation boilerplate in Part II and pure table-of-contents signposts across
  Parts I–XV; refining Articles 7(3), 10(3), 13, 16(2), 20(2)(b), 21(1)/(4),
  24(3), 26(3), 34(2), and 59(1)).
  Shared scaffolding, generated prompts, both masters (`constitution.md`,
  `alkotmany.md`) and the Hungarian companion (`kozertheto-kiadas.md`) are
  synchronized.
- Executed all four phases of `research/RESEARCH-UPDATE-PLAN.md` (2026-10-26):
  - Built `scripts/constitute_client.py` (Constitute Services API + linked XML
    dumps in `data/constitute/`) and `scripts/compare_constitution_corpus.py`
    (Concept Integration segment-cohesion analysis + 47-indicator CCP v5 /
    Constitute / Sartori Network corpus alignment), and removed the external
    `pandas` dependency from `scripts/verify-pass2-claims.py` (all 11 pass-2
    claims verified).
  - Produced `research/reviews/peer-revisions-2024-2026.md` (auditing 2022–2026
    constitutional revisions in FR, BE, FI, DE, GR, LV, LT, SI and the
    Constitute Data Stories on Parents, Courts, and Rights),
    `research/reviews/corpus-alignment-2026.md` (65.9% weighted EU-26 alignment,
    87.2% alignment with Hungary 1989, zero `<20%` outliers), and
    `research/reviews/nber-empirical-synthesis-2026.md` (17 high-credibility
    NBER / published empirical studies across POL, Culture & Institutions, DAE,
    PE, Law and Economics, and Crime), and updated seven topic dossiers in
    `research/topics/`.
  - Applied paired Two-Gate refinements to Articles 14(5) (access to data on the
    use of public funds and public property), 52(3) (self-contained removal
    ruling), 66(3) (peer election of the Constitutional Court President and
    procedural autonomy), 79(1) (public accounting for every body managing
    public funds or public property), and 80(2) (signpost cleanup), and
    synchronized all scaffolding, masters, prompts, `kozertheto-kiadas.md`, and
    website methodology pages.
- All 102 paired source versions recorded in `research/bilingual-revisions.json`.
  Full mechanical consistency passes (11 layers); 17 Python tests, 11 CI-label
  tests and 14 feedback Worker tests pass.
- Refreshed Hungarian public guides (`README.md`, `CONTRIBUTING.md`,
  `SZERKESZTES.md`, `VITAKERDESEK.md`, `kozertheto-kiadas.md`) and website copy
  (`/modszertan/`, `/en/methodology/`, `/reszvetel/`, `/` and `/en/`) to blend
  warm, plain-language Hungarian with accurate September/October institutional
  detail.
- Astro 7.3.2/Node 24 site: 214-page clean build, Preamble-first landing page,
  in-place global and per-article language toggles, bilingual search and
  standalone English counterparts (including `/en/methodology/`).
- Cloudflare Turnstile widget (`amialkotmanyunk.hu`), Email Routing destination
  verification (`verified: true`), restricted private Worker
  `ami-alkotmanyunk-feedback` (`send_email.destination_address` locked via
  ignored config, `FEEDBACK_ENABLED=true`), Worker secrets and Pages `FEEDBACK`
  service binding + `NODE_VERSION=24` + `PUBLIC_FEEDBACK_ENABLED=true` wired on
  `a-mi-alkotmanyunk` via `workers/feedback/scripts/provision.mjs`.

## November 2026 round — merged and live

Merged to `main` and pushed on 13 November. Since 16 November the domain is
served by the Worker `ami-alkotmanyunk-site`; the Pages project stays behind
the route as a fallback (`site/README.md`). `www` redirects to the apex and
HSTS is at one week.

- Audit: `research/reviews/round-audit-2026-11-09.md`. Owner rulings of
  10 November and what was drafted: `research/DECISIONS.md`, entry 2026-11-11.
- Text: 43 paired article drafts. Auxiliary pages are Markdown in `tartalom/`.
- Site: one shell, quiet full text, article pages with "Lásd még", linked
  references with previews. See `site/ARCHITECTURE.md`.

## Session of 17 November 2026

Research and source metadata only. No article body changed.

- **Sources read.** The foreign citations were audited beside their articles
  (`python3 scripts/peer_corpus.py read 0-101`). 6 entries removed, 16 ranges
  narrowed, 5 provisions corrected, 6 duplicates merged, 505 entries added
  with coverage limits documented in the register. All 26 EU peers are now cited
  (Denmark 38 units, Malta 27, Ireland 38, Austria 44). Report and limits:
  `research/reviews/source-resolution-2026-11.md`.
- **Alignment recomputed in both directions.** `scripts/peer_alignment.py`
  compares the draft, coded on the CCP questionnaire
  (`research/reviews/draft-ccp-coding-2026-11.csv`), with the 26 peers. The
  draft agrees with the weighted peers 68.0%, the median peer with the others
  67.9%. Report, with seven candidate additions:
  `research/reviews/peer-alignment-2026-11.md`. The October report is marked
  superseded.
- **Evidence checked.** `research/reviews/empirical-alignment-2026-11.md`
  grades the evidence behind each main choice and corrects two wrong paper
  numbers in the October synthesis.
- **Hungarian full read not started.** Tool and plan below.

## November 18 discussion release

Eight paired articles incorporate the owner's rulings. Articles 5, 20 and 30
cover nationalities, criminal defence and child employment. Articles 39, 51 and
68 address loss of a seat and prior treaty review. Articles 14 and 55 cover
optional public media and appointments by the Prime Minister. The source
register has 811 entries. Earlier Hungarian constitutional citations now have
their own links, and the Luxembourg citations were checked against the 2023 text.
The 18 November CCP comparison used 336 items and gave 67.7% weighted agreement.
See the 18 November DECISIONS entry and the consistency and cross-reference
reviews in `research/reviews/`.

## November 19 Hungarian read and site audit

All 102 bilingual units received a line-by-line reading. The [consistency review](reviews/consistency-2026-11-19.md) and [reference audit](reviews/cross-refs-2026-11-19.md) cover the resulting changes. The revised discussion text includes the selection-by-lot option, population per seat, municipal targeting, treaty procedures and clearer rights language. The [CCP comparison](reviews/peer-alignment-2026-11.md) gives 67.4% weighted agreement on 336 items. The [reader audit](reviews/site-audit-2026-11-19.md) records mobile and desktop checks, article payloads and scope.

## November 20 discussion text

Ten paired articles revise prior hearings, covert surveillance, parliamentary oversight, local self-government, public finance and independent tenure. The [round review](reviews/consistency-2026-11-20.md) records the length comparison, the search for omissions and the municipal choices. The [oversight review](reviews/oversight-2026-11-20.md) distinguishes forecast scrutiny, programme evaluation and executive research. Article numbers and public URLs remain stable.

## November 22 follow-up

The [full weighted alignment](reviews/weighted-alignment-2026-11-22.md) covers all 50 countries whose weights were published. The [broader source review](reviews/beyond-eu-2026-11-22.md) gives candidate changes to consider alongside the editor’s next full-text notes. The [institutional inventory](reviews/institutional-grounding-2026-11-22.md) examines who needs constitutional recognition, independence or ordinary-law authority. The Hungarian site hosts [reader prompts](../tartalom/mintakeresek.md).

## November 24 amendments and comparison

Articles 10, 25 and 42 implement the three approved amendments. The [scenario review](reviews/consistency-2026-11-24.md) records the legal choices. The [public comparison](reviews/public-alignment-2026-11-24.md) documents the country table, article-level questions, histogram and checked edition of the Fundamental Law. The November 22 tables remain dated research snapshots.

## November 30 discussion questions

The public questions now ask how to evaluate a training programme using linked data and how young people hear about opportunities outside their families. Articles 12, 46 and 83 already cover safeguarded research and public evaluation. Portugal and Switzerland offer different precedents for supporting voluntary youth activities. [Evidence and peer provisions](reviews/evaluation-and-social-capital-2026-11-30.md)

## December 2 native Hungarian polish, cross-reference pruning, and mobile header refresh

- Relaxed rigid word/clause caps and the blanket ban on *szükséges* in `STYLE-HU.md` and `STYLE.md`, endorsing Hungarian-first prose polishing reconciled back to English.
- Broadened Articles 46(3) and 83(1) (`kiértékelés`) to cover laws, public policies, and public programmes—including both raising public revenue and using public funds.
- Deduplicated Articles 53/55/56 (ministers/ministries), 6/33, 7/21/24, 47/89, and 50/51, and pruned foreshadowing cross-references across 27 articles (leaving 9 units with numbered outbound references, mostly closed lists in 24, 43, 86, and 101).
- Refreshed the mobile iOS topbar/button alignment (`Base.astro`, `global.css`), unified `tartalom/vitakerdesek.md` around concise peer-text alternatives (downsizing the digital-twins and social-mobility notes), and linked peer mentions across `tartalom/`, `README.md`, and the private Qubit suite. All 11 mechanical consistency layers, `bilingual-revisions.json`, and `alignment.json` are synchronized.

## December 8 procedural-bill response across companion pages, site, and Qubit suite

- Responded to the Ministry of Justice's December 2026 procedural bill (*Magyarország új alkotmányának előkészítéséről szóló eljárás egyes kérdéseiről*, `research/procedural_proposal/`) across `README.md`, `tartalom/` (`vitakerdesek.md`, `modszertan.md`, `en/methodology.md`, `reszvetel.md`, `szerkesztes.md`, `kozerthetoen.md`), `site/src/pages/index.astro`, `site/src/pages/en/index.astro`, and the ignored `private/` Qubit and social drafts (`qubit-vazlat.md`, `qubit-kozepes.md`, `qubit-rovid.md`, `kozossegi-bevezeto.md`, `media-release-notes.md`; previous Dec 1 draft archived as `qubit-vazlat-2026-12-01-archiv.md`).
- Added comparative debate sections to `tartalom/vitakerdesek.md` on MP/PM term limits (absent across all 26 EU peers), transitional continuity of fixed-term mandates (Articles 86 and 100–101), and the procedural bill's executive-drafting structure, and audited the revised suite with EGM Goldfish reviewers (`egm-comprehension`, `egm-style`) plus full CI checks.

## December 21 Qubit publication and first day

- **Published.** László Sándor, [„Megírattam az új magyar alkotmányt a géppel – most te jössz!”](https://qubit.hu/2026/12/21/megirattam-az-uj-magyar-alkotmanyt-a-geppel-most-te-jossz), Qubit, 21 December 2026, 07:46 CET. This is the final public text; the `private/` Qubit drafts are superseded. All its links into the site return 200.
- **Traffic** (Cloudflare, 21 December, Budapest time). The browser beacon counted 1,258 visits and 4,180 page views; 933 visits came from Qubit. Hungary supplied 1,072 visits. The peak hour was 09:00–10:00. The zone served 46,061 requests, against 206–4,389 a day in the four weeks before. The beacon misses readers who block it; request counts include bots.
- **Speed.** At the 75th percentile, largest contentful paint was 372 ms, interaction to next paint 16 ms and layout shift 0. No page returned a server error. The hourly totals also show 2,921 `503` responses, of which the detailed log attributes only 15 to visitor requests, all on the form. The rest fit Speed Brain's documented reply to an unsuccessful prefetch.
- **The proposal form failed on 21 December.** The feedback Worker handled 19 posts between 09:48 and 15:14 UTC and delivered none. Three reused a spent Turnstile token (`403`). The other 16 passed the bot check and were then refused by the mail service within about a third of a second (`503`); about 13 came from ordinary browsers. No post of any kind was recorded in the preceding four weeks, so nothing had exposed the fault. Submitted text is not stored anywhere (no storage binding, mail record or browser copy; rechecked on 23 December) and cannot be recovered; the page asks readers to keep it and try again.
- **The form works since 22 December; the cause of the failure is not established.** A reader's submission from Hungary was accepted and logged as delivered at 11:45 UTC, while Email Routing was still off, so its being off does not by itself explain the failures. No Worker was redeployed. The zone's Email Routing settings record was created at 05:20:52 UTC that day, when a settings query first ran; this may have made the sender domain usable, but that is a guess. The Worker discarded the provider error at the time, so there is no direct evidence.
- **Email Routing enabled, 22 December, 17:56 CET,** with the owner's approval, on `amialkotmanyunk.hu` only: three MX records, SPF and DKIM, all new. It is the documented setup for sending to a verified destination. Cloudflare's log shows no SPF or DKIM result for messages sent before or after the change, so whether they arrive authenticated is unconfirmed; the headers of a received message would show it. There are no routing rules and the catch-all is off, so the domain does not accept incoming mail. Two posts at 20:17 and 20:18 UTC were delivered, and the owner confirmed that the test arrived. Another message was delivered at 22:36 UTC.
- **Form failures are now logged.** Since 23 December, 01:31 CET (version `1a05a9a0`; the previous one is `9f75a0e5`), the feedback Worker logs Cloudflare's fixed error code when a send fails, and nothing else from the error. Its logs are no longer sampled at 10%, which would have lost most failures; request details stay out of them.
- **Site deployed by hand, 23 December.** When the article appeared, the live Worker still dated from 3 December (`0c56aab`), without the companion-page and landing-page changes in `778805b`. The build from `80274b2` is now live (version `dd18c813`; the previous one is `308d9293`). All 216 sitemap pages return 200 and match the build once the scripts Cloudflare adds are set aside; every link from the Qubit article resolves.
- **GitHub.** First reader issue ([1](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/1), Article 5(4)) and first outside pull request ([2](https://github.com/laszlosandor/a-mi-alkotmanyunk/pull/2), Hungarian Article 2(4)). Neither has been answered or merged.

## Next actions

The [ranked peer review](reviews/ranked-peer-reading-2026-11-21.md) records the 21 November notes. The [bilingual consistency review](reviews/consistency-2026-11-22.md) records the scenario checks. Four paired articles now cover private initiative (3), public-task records and court enforcement (14), property and IP (18), and entry to a trade (19). Readers can use the [portable Hungarian prompts](../prompts/olvasok/README.md). The [20 November plan](reviews/constitutional-depth-2026-11-20.md) remains a guide to issues such as citizenship redress, protection for readers and timely parliamentary scrutiny of EU proposals. Its illustrative word allowances do not set a target length.

0. **Watch the proposal form.** The cause of the 21 December failure is unknown and could return. If a send fails, filter the `ami-alkotmanyunk-feedback` logs in the Cloudflare dashboard for `feedback_delivery_failure` and read its `code`; `uncoded` means that Cloudflare gave no recognised code.
1. **Owner and legal review.** Decide issue 1 and pull request 2. Article 8(2) already prohibits discrimination by language, so 5(4) may be redundant; an accepted change must land in both languages. Collect further article-specific comments from Hungarian readers. Independent native constitutional-law proofreading is pending.
2. **Automatic deployment.** On 23 December the `ami-alkotmanyunk-site` Worker's build link was moved from the private archive to the public repository, with `main` only, previews off and the existing build token. Verified the same day: the push of `0cac774` started its own build, **Workers Builds: ami-alkotmanyunk-site** passed, and version `38421e87` went live about a minute later with all 216 pages matching the checked build and the proposal form showing. The Pages fallback still follows the archive and is therefore out of date. See `site/README.md`.
   On outside pull requests, `sync-guard` needs the owner's approval to run, and its label job cannot start because GitHub now restricts `pull_request_target` on public repositories by default.
3. **Sources, later.** Add Luxembourg's 2023 text and Malta's post-2020 text to
   the corpus when Constitute carries them; order each article's entries by
   closeness (they are still in historical order, oldest first).
4. Raise HSTS to a month, then a year; tighten the report-only CSP; retire the
   Pages project after the Worker has run quietly.
5. Native constitutional-law review and Hungarian legal-prose proofreading
   remain scheduled by the owner; retain `hu-vN` statuses until completed.
6. After a text change, follow the [comparison update procedure](../site/README.md#updating-the-peer-comparisons). The published measurements and their review state are checked on every build.

## Later milestone / standing constraints

- Adoption route, initial office/seat inventory, full transition and enabling
  laws are a separate milestone. Article 101 does not authorize adoption.
- Preserve documented policy choices unless explicitly reopened: indirect
  President, parliamentary prosecutor, closed cardinal-Act list, eternity core;
  no Joint Committee or blanket numerical emergency cap. See `tartalom/vitakerdesek.md`.
- Historical numbering and research remain historical. The local chronology
  CSV is absent; no new longitudinal durability certification is claimed.
- Do not redistribute restricted datasets/PDFs or ignored private materials.
  No force-push, account purchase, DNS or security change has been made here.

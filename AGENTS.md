# AGENTS.md

Guidance to Codex (Codex.ai/code) when working in this repository.
Read this file at the start of every session before touching anything else.

---

## Project overview

A crowdsourced draft for a new Hungarian constitution. Working language is
English; the deliverable includes a Hungarian translation. Public-facing
materials are in Hungarian. Research and drafting artefacts are in English.

The project is **past the open-ended research phase** and now follows a
structured drafting protocol with shared scaffolding files. Read the
scaffolding first; do not improvise.

## Project status (as of 2026-12-01)

- **Milestone:** a media discussion release; no deadline. László Sándor has
  final editorial authority. English is the initial baseline; Hungarian-only
  suggestions are welcome, and accepted changes are reconciled in both texts.
  Publication/adoption and native legal review are separate from local checks.
- **Research:** both passes and reconciliation completed. The September audit
  preserves that work, repairs concrete errors and documents evidence limits in
  `research/reviews/evidence-errata-2026-09-14.md` and the source register.
  The local chronology CSV is absent; no new survival-count verification is
  claimed. Do not reopen the entire literature review or treat ranking weights
  as evidence of institutional effectiveness.
- **Scaffolding:** SKELETON, STYLE, GLOSSARY, DECISIONS, CROSS-REFS and HANDOFF
  remain authoritative. HANDOFF keeps current actions; its archive keeps history.
- **Drafting:** 102 units = Preamble + Articles 1–101. September paired repairs
  cover appointments, promulgation, rights, emergencies, elections, government
  and presidential lifecycle, remedies, hierarchy and continuity; the October
  polish tightened statutory bloat in Articles 42, 48, 54, 57, 63, 67, 83, 84
  and 91 while preserving all anti-capture safeguards. They have bounded
  scenario/adversarial review, not external legal certification.
- **November 2026 round:** merged to `main` and live since 13 November. It
  follows the audit in `research/reviews/round-audit-2026-11-09.md` and the
  owner's rulings recorded in DECISIONS (2026-11-11): baseline restorations,
  budget dissolution, common rules and devolution for independent offices
  (Article 86), shorter procedure (42, 47, 48, 54, 57, 91), Part III as rights
  and objectives of the State. Three gates apply to any text change: a peer
  anchor, the evidence standard, and likelihood of the failure addressed. No
  article is ever renumbered: public URLs are keyed to article numbers.
- **Sources, alignment, evidence (17 November 2026, branch `round-2026-11b`):**
  the citation audit recorded the provisions it could verify and its coverage
  limits. The source lists were widened to all 26 EU peers (`research/reviews/source-resolution-2026-11.md`;
  `scripts/peer_corpus.py read`). Alignment is measured in both directions on
  the CCP questionnaire (`scripts/peer_alignment.py`,
  `research/reviews/peer-alignment-2026-11.md`, with the draft's coding in
  `draft-ccp-coding-2026-11.csv`); the October corpus-alignment report is
  superseded. `research/reviews/empirical-alignment-2026-11.md` grades the
  evidence behind the main choices. Feature counts cannot show whether
  safeguards work: the 2011 text scores like the draft. Claim evidence only
  where that review grades it.
- **Numbering:** current articles, translations, scaffolding, masters, companion
  and prompts use 1–101. Historical research/reviews/decisions keep their original
  numbering: pre-consolidation 42a became 43 and old 43–100 became 44–101.
  `scripts/renumber-42a.py` records the mapping.
- **November 18 discussion text:** owner rulings implemented in Articles 5, 14,
  20, 30, 39, 51, 55 and 68. Read the 18 November DECISIONS entry and current
  handoff before reopening those choices. The November 19 line-by-line Hungarian
  read covered all 102 units. See the dated consistency and site audits and the
  November 19 decisions on sortition, local laws, boundaries and treaties. The
  updated comparison gives 67.4% weighted agreement on 336 items.
- **November 20 discussion text:** Articles 11, 23, 46, 71, 72, 74, 79, 80, 83 and
  86 revise administrative and independent oversight, local powers and finances.
  See the November 20 DECISIONS entry and the dated consistency and oversight reviews.
- **November 21 notes (completed 22 November):** Articles 3, 14, 18 and 19 cover private initiative, public information, property and market access. See `research/reviews/ranked-peer-reading-2026-11-21.md` and the linked topic reviews. The revised CCP comparison gives 67.2% on 340 items. Public reader prompts live at `prompts/olvasok/README.md`.
- **November 22 research and participation:** See `research/reviews/weighted-alignment-2026-11-22.md`, `beyond-eu-2026-11-22.md` and `institutional-grounding-2026-11-22.md` in the same directory. All 50 published weights enter the main benchmark. The Hungarian site offers reader prompts at `/mintakeresek/`.
- **November 24 discussion text:** Articles 10, 25 and 42 cover remedies for detention, academic autonomy and public comment before a vote. The current public alignment comparison, the January 2026 baseline and the per-article question selection are documented in `research/reviews/public-alignment-2026-11-24.md`. Follow `site/README.md` when the public text or coding changes.
- **November 27 European map:** `research/reviews/europe-map-2026-11-27.md` and `scripts/europe_map.py` compare 48 scored countries across UN M49 Europe and boundary comparators using the same 357 items, generating web and publication SVGs/PNGs under `site/public/maps/`.
- **November 30 discussion questions:** `research/reviews/evaluation-and-social-capital-2026-11-30.md` grounds public debate on safeguarded programme evaluation (Articles 12, 46, 83) and youth access to opportunity outside the family (Article 25).
- **Hungarian:** complete, with hu-vN statuses. Offices and "állam" are
  lower-case (owner decision 2026-11-10; STYLE-HU §4). Exact paired source/body
  versions are tracked in `research/bilingual-revisions.json`; draft labels are
  not version identities. Record a new review only after inspecting the changed
  pair. Native constitutional-law proofreading remains pending; no hu-final claim.
- **Website:** live on https://amialkotmanyunk.hu/ (Astro 7, Node 24), served
  since 16 November 2026 by the Worker `ami-alkotmanyunk-site` with static
  assets (`site/wrangler.jsonc`; use Wrangler in `site/`). One shell on every
  page, a quiet full text with one "Részletek" link per article, article pages
  with "Lásd még", the HU/EN text switch and suggestion buttons, article
  references linked at build time, auxiliary pages rendered from `tartalom/`.
  Workers Builds is connected to `main`. Verify its commit-specific GitHub check
  and the live site after a push (see `site/README.md`). Follow `site/ARCHITECTURE.md`,
  `site/DESIGN-SYSTEM.md` and `site/README.md`, and use modern-web-guidance
  before HTML/CSS/client-side changes. Stable Hungarian slugs live in
  `site/src/lib/slugs-hu.json`; never rewrite them. `www` redirects to the apex.
- **Suggestions:** GitHub is primary. The native, entirely Hungarian `/javaslat/`
  fallback and private Worker `ami-alkotmanyunk-feedback` (with restricted
  `send_email.destination_address`, Turnstile widget, Worker secrets, and
  `FEEDBACK` service binding on `ami-alkotmanyunk-site`, with Pages
  `a-mi-alkotmanyunk` retained as fallback) are provisioned via
  `workers/feedback/scripts/provision.mjs` and live in production while
  default local/PR config stays disabled. Its private recipient must never
  enter tracked files, browser code or PUBLIC variables. See
  `workers/feedback/README.md`.
- **Private media:** ignored `private/` contains three Qubit lengths and social
  variants. The “+1” is an available working contribution to the nine-step
  process, not a claim that the original proposal omitted public draft revision.
- **Git history:** stripped 2026-06-11; historical pre-strip hashes changed.
  Recreated as a public repository on 2026-12-03 with GitHub noreply author
  emails, so every hash changed again (cited hashes remapped). The old history
  and its pre-strip PR refs live in the private `a-mi-alkotmanyunk-archive`;
  never make it public. Commit here with the noreply address.
  Do not redistribute restricted data/PDFs, private drafts or local agent config.

## Repository structure

```
README.md                          Hungarian-language landing page (repo root)
SOURCES.md                         Attribution for all consulted constitutions
constitution.md                    Master document assembling all articles (English)
alkotmany.md                       Hungarian master document (assemble-constitution.py --hu)
tartalom/                          Auxiliary pages as Markdown, Hungarian file names (kozerthetoen,
                                   reszvetel, vitakerdesek, szerkesztes, modszertan, mintakeresek;
                                   en/ for English)

articles/                          Drafted articles (English), one file per article
translation/                       Hungarian translations mirroring articles/ (hu-v2/hu-v3)

research/
  PLAN.md                          Research plan (methodology, weighting, etc.)
  country-weights.md               Top-50 ranked sources with composite scores
  SKELETON.md                      Authoritative outline (Preamble + Articles 1–101)
  STYLE.md                         Drafting style guide
  GLOSSARY.md                      Defined terms
  DECISIONS.md                     Append-only log of non-obvious choices
  CROSS-REFS.md                    Article-to-article reference map
  HANDOFF.md                       Current state and next action (pin + status only)
  HANDOFF-archive.md               Dated session history moved out of HANDOFF
  STYLE-HU.md                      Hungarian translation style guide
  topics/                          Topic research (20 first-pass + 16 pass-2 files)
  reviews/                         Scaffolding reconciliation, future review files
  weighing/                        Distance/SCI datasets (gitignored, not redistributable)
  nature/                          April 2026 meta-science preprints (gitignored)

data/                              Local CCP datasets (use these, not the API, for prevalence/durability)
  characteristics/ccpcnc_v5.csv    All in-force constitutions × hundreds of variables
  characteristics/codebook_v5.pdf  Variable definitions (158 pages, hierarchical TOC)
  chronology/ccpcce_v6.csv         Constitutional-event timeline since 1789
  chronology/codebook_v6.pdf       Chronology variable definitions

prompts/
  research/
    pass-1/                        16 topic-research prompts (consumed; archived)
    pass-2/                        Second-pass prompts (consumed; historical)
  drafting/                        102 per-article prompts (generated from SKELETON.md)
  translation/                     Per-article translation prompts (generated)
  workflow/                        Cross-cutting prompts (adversarial-review,
                                   consistency-pass, cross-reference-audit,
                                   resume-after-interruption)

scripts/
  alignment_release.py             Publishes and guards site/public/data/alignment.json
  assemble-constitution.py         Regenerates constitution.md / alkotmany.md from articles/
  bilingual_revisions.py           Tracks and verifies exact paired EN/HU body hashes
  check-companion-refs.py          Checks that tartalom/ cites only provisions that exist
  check-cross-refs.py              Mechanical consistency checker (run after any edit)
  constitute_client.py             Constitute API and XML dumps (peers resolved by exact id)
  europe_map.py                    Generates responsive and editorial European alignment maps
  generate-article-prompts.py      Regenerates prompts/drafting/ from SKELETON.md
  generate-sources.py              Regenerates or checks (--check) SOURCES.md from frontmatter
  generate-translation-prompts.py  Regenerates prompts/translation/ from articles/
  historical_baseline.py           Codes the 2026-01-01 Fundamental Law baseline on CCP items
  hu_review.py                     Hungarian line-by-line reading and status helper
  peer_alignment.py                Computes weighted CCP alignment in both directions
  peer_corpus.py                   Offline peer corpus: sync, search, topic, resolve, gaps
  plot-peer-alignment.py           Exports editorial histogram SVG/PNG from alignment.json
  ranked_peers.py                  Crosswalk for the 50 published country weights
  verify-pass2-claims.py           Re-derives the load-bearing pass-2 statistics
  renumber-42a.py                  One-off 2026-06-11 consolidation (kept as the mapping record)
  strip-history.sh                 Pre-public git history strip (executed 2026-06-11)

workers/feedback/                  Private Cloudflare Worker for /api/javaslat delivery

site/                              Public website — Astro 7 / Node 24
  ARCHITECTURE.md                  Engineering design (stack, reader, participation)
  DESIGN-SYSTEM.md                 Visual authority (tokens, type, motion, voice)
  README.md                        How the scaffold works; deliberate deviations
  src/                             content.config.ts (glob over ../articles + ../translation),
                                   Kódex reader components, pages, token CSS

.github/ISSUE_TEMPLATE/            Hungarian issue forms (javaslat/eszrevetel/hiba)
private/                           Owner worksheets (gitignored; not for repo or site)
```

## Article file format

Every file in `articles/` begins with YAML frontmatter:

```yaml
---
article: 7                         # or "Preamble"
title: Human dignity
part: II — Fundamental Rights and Freedoms
primary_sources:
  - country: DE
    article: 1
    why: foundational, inviolable, binds all state authority
hungarian_baseline_used: True      # True | False | "partial"
references_articles: [24]
referenced_by_articles: []
status: draft-v1                   # draft-v1 → draft-v2 → final
---
```

The body that follows is the constitutional text only — no commentary, no
inline citations. Commentary belongs in `research/topics/*.md` or in the
DECISIONS log.

**Frontmatter YAML caveat:** any scalar value containing `": "`
(colon-space) — common in `why`/`durability` prose — **must be quoted**.
The repo's Python scripts parse frontmatter by regex and tolerate it, but
the site's stricter `js-yaml` (Astro) rejects unquoted `key: a: b` and the
build fails. Quote such values (e.g. `why: "short and clear: independent…"`).

Hungarian translations in `translation/` mirror filename and frontmatter,
with the Hungarian column of GLOSSARY.md driving terminology.

## Writing principles

- Plain prose over legalese; dignified-but-modern register. See
  `research/STYLE.md` for the full guide; read it before drafting.
- Companion and site copy (`tartalom/`, README, website, issue forms) additionally follow STYLE-HU §8 (plain-language
  minimums); the constitutional register itself follows STYLE-HU §2–4.
- Prefer provisions with long track records in stable democracies. Apply
  the four-bucket provision-durability classification from `PLAN.md` §3b.
- Avoid contentious flip-flop provisions (added and later repealed across
  multiple constitutions). Use local CCP chronology data to detect these.
- Frame articles so they do not contradict existing Hungarian ordinary
  law that should reasonably survive.
- EU membership compatibility is a hard constraint.
- No ethno-religious essentialism. The constituent subject is civic. See
  `PLAN.md` §4a.

## Research methodology — data sources

**Primary, local:**

1. **CCP Characteristics (`data/characteristics/ccpcnc_v5.csv`).** For any
   "how do other constitutions handle X" question, query this dataset
   first. Each row is a country-year × hundreds of variables organised by
   topic (Basic Principles, Judiciary, Rights, Federalism, etc. — see
   `data/characteristics/codebook_v5.pdf`). Use it to compute prevalence
   for an explicitly stated population and reference year, not just the top-50
   in `research/country-weights.md`. The pinned snapshot has 197 terminal
   in-force CCP polity records in 2023, not a current 193-country census;
   17/26 weighted EU-peer records use imputed coding. See September errata.
2. **CCP Chronology (`data/chronology/ccpcce_v6.csv`).** Adoption,
   amendment, suspension, and reinstatement events since 1789. Use it for
   provision-durability analysis (PLAN §3b) — how often a clause type has
   been added, amended, or dropped. The local CSV is currently absent; restore
   it privately before claiming a fresh reproduction of longitudinal results.
3. **First-pass topic files (`research/topics/*.md`).** Verbatim quotations
   from priority constitutions, already extracted. Read before re-fetching.

**Secondary, remote:**

4. **Constitute Project API** (`constituteproject.org/service/`). Use for
   exact-text retrieval *only*. The local CCP data already covers
   prevalence and durability — do not waste tokens re-deriving what is in
   the CSVs.
5. **Comparative Constitutions Project website**
   (`comparativeconstitutionsproject.org`). Source citations and codebook
   updates.

Empirical claims about social/economic effects of constitutional rules
must follow `PLAN.md` §5 (Credibility-Revolution sourcing + April 2026
Nature meta-science calibration). See `research/nature/` for the four
preprints that anchor that calibration.

## Weighting and source ranking

`research/country-weights.md` is the lookup sheet for which constitutions
get the most weight in any borrowing decision. Top-26 are all EU
members (the EU multiplier ensures this). The main benchmark and the search for ideas cover all 50 published weights.
Report the EU-26 comparison separately. Look for strong non-EU wording even
where EU precedents exist. The published weights already include membership
multipliers. Unranked comparators such as Singapore can be read and scored
individually. See the 22 November full-ranking review and its limits.

Hungarian baseline is the historical anchor, filtered for
abuse-resistance per `research/topics/hungarian-baseline.md`.

## Drafting protocol

**Primary mode (proven in Batches 1–6): interactive batch sessions.** One
session drafts a wave of 3–5 related articles, reading the scaffolding once.
The per-article prompts in `prompts/drafting/` remain the briefs for
**targeted redrafts** of single articles (draft-v2+ work). Every drafting or
revision session, without exception:

1. Reads STYLE.md, SKELETON.md, GLOSSARY.md, DECISIONS.md, CROSS-REFS.md,
   HANDOFF.md, and the relevant topic file(s) — first-pass AND `-pass2` —
   before writing any prose.
2. Stays within the SKELETON summary for that article. If drafting
   reveals the summary is wrong, flags it in HANDOFF and does not silently
   expand scope.
3. Updates GLOSSARY (new defined terms), DECISIONS (non-obvious choices),
   CROSS-REFS (if outbound refs shifted), and HANDOFF (status); keeps
   SKELETON summaries and edges in sync with any approved text change.
4. Runs `scripts/check-cross-refs.py`, `scripts/check-companion-refs.py` and
   `scripts/assemble-constitution.py` (also with `--hu`) before declaring
   completion.
5. Commits with `feat(article-NN): draft <title>` (first draft) or
   `fix(article-NN): <change>` (revision).

Batch history and the wave cadence live in `research/HANDOFF-archive.md`.

## Workflow prompts

After every batch of 3–5 articles:

- `prompts/workflow/consistency-pass.txt` — runs the terminological,
  stylistic, structural, substantive, source-diversity, and Hungarian-
  baseline checks against the new articles.
- `prompts/workflow/cross-reference-audit.txt` — regenerates
  `cross_refs_in` from the authoritative `cross_refs_out`.

After the full draft exists:

- `prompts/workflow/adversarial-review.txt` — seven adversarial personas
  (constitutional lawyer, authoritarian, opposition leader, citizen,
  Venice Commission, economist, historian) produce parallel critiques.

On resumption after any interruption:

- `prompts/workflow/resume-after-interruption.txt` — restores context from
  the scaffolding files and HANDOFF.

## Regenerating article prompts

If `research/SKELETON.md` changes (a new article, a renumbering, a
substantive summary edit), regenerate:

```
python scripts/generate-article-prompts.py
```

The script is idempotent. Manual edits to a generated prompt will be
overwritten on the next run; move customised prompts elsewhere first.

## Git workflow

- Commits in English. Conventional prefixes: `feat:`, `fix:`, `docs:`,
  `research:`, `chore:`, `review:`.
- One logical change per commit.
- Prefer creating new commits over amending; never force-push to `main`
  without explicit request.
- Don't skip pre-commit hooks unless the user asks.
- For article drafts: `feat(article-NN): draft <title>`.
- For research updates: `research: <one-line summary>`.

## Files that must not be redistributed

Already in `.gitignore`:

- `research/weighing/*.csv` — Facebook SCI, PSW Cultural Distance, PSW
  Religious Distance (research use only).
- `research/nature/*.pdf` — April 2026 Nature preprints (not for public
  hosting).
- `research/hungen/` — copyrighted Cell/Nature/Science/PNAS paleogenomics
  PDFs (2026-07-02). Cite bibliographically only; see
  `research/topics/preamble-archaeogenetics.md`.
- `data/characteristics/ccpcnc_v5.csv` and `data/chronology/ccpcce_v6.csv`
  — CCP files (gitignored/untracked; available from
  comparativeconstitutionsproject.org under CC BY-NC 3.0; the local
  `manifest` files record what to download).
- `.DS_Store`, `.codex/`, and `private/`.

**History strip executed 2026-06-11:** the restricted files are out of
all git history (every commit hash changed; the pre-strip bundle lives
outside the repo). `strip-history.sh` stays as the procedure record
should history surgery ever be needed again.

## When in doubt

- Source of truth for *structure*: `research/SKELETON.md`.
- Source of truth for *terminology*: `research/GLOSSARY.md`.
- Source of truth for *style*: `research/STYLE.md`.
- Source of truth for *past decisions*: `research/DECISIONS.md`.
- Source of truth for *project state*: `research/HANDOFF.md`.
- Source of truth for *what to consult per topic*:
  `research/topics/*.md` + (after second-pass research lands)
  `research/topics/*-pass2.md`.

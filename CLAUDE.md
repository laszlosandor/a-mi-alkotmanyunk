# CLAUDE.md

Guidance to Claude Code (claude.ai/code) when working in this repository.
Read this file at the start of every session before touching anything else.

---

## Project overview

A crowdsourced draft for a new Hungarian constitution. Working language is
English; the deliverable includes a Hungarian translation. Public-facing
materials are in Hungarian. Research and drafting artefacts are in English.

The project is **past the open-ended research phase** and now follows a
structured drafting protocol with shared scaffolding files. Read the
scaffolding first; do not improvise.

## Project status (as of 2026-06-11)

- **Research (both passes):** complete. 20 first-pass + 16 pass-2 topic
  files in `research/topics/`; two reconciliation rounds applied.
- **Scaffolding:** complete. SKELETON, STYLE, GLOSSARY, DECISIONS,
  CROSS-REFS, HANDOFF are the single source of truth; HANDOFF's history
  lives in `research/HANDOFF-archive.md`.
- **Drafting:** COMPLETE and CONSOLIDATED. 102 units = Preamble +
  Articles 1–101 (the 2026-06-11 pre-adoption consolidation renumbered
  42a → 43 and shifted old 43–100 to 44–101). Statuses run
  draft-v1…v4; every change is logged in DECISIONS.
- **Numbering watch:** live layers (articles/, translation/, scaffolding,
  master documents, kozertheto, prompts) use the consolidated 1–101
  numbering. Historical records (research/topics, DECISIONS,
  reviews/, HANDOFF-archive, PLAN, pass-2 prompts) keep the numbering
  of their time — pre-consolidation, 42a existed and 43–100 sat one
  lower. `scripts/renumber-42a.py` holds the mapping.
- **Hungarian translation:** complete at hu-v2, bilingual-reviewed; an
  hu-final native-proofreader pass is pending (owner schedules).
- **Public website: LIVE at https://amialkotmanyunk.hu/ (2026-07-10,
  110 pages, Cloudflare Pages).** Kódex reader, self-hosted fonts (HU
  glyphs verified), all pages incl. `/kereses` (Pagefind), `/en`
  mirror, **Hungarian slugs** (stable crosswalk
  `site/src/lib/slugs-hu.json`; regenerate via
  `scripts/generate-hu-slugs.py`, never overwrites), tricolor "mi"
  brand mark, OG card, CI sync guard, `_headers`, agent readiness
  (build-generated sitemap.xml + robots.txt, Link headers, real 404).
  Live CWV green (LCP ≤800 ms mobile-throttled, CLS 0). Repo renamed
  to `a-mi-alkotmanyunk`. `site/ARCHITECTURE.md` (engineering) and
  `site/DESIGN-SYSTEM.md` (visual authority) govern; read both plus
  `site/README.md` before site work, and run the `modern-web-guidance`
  skill before writing any HTML/CSS. Remaining: dashboard half of
  agent readiness (site/README §Deploying), Lighthouse on the deploy,
  native-speaker site-copy pass. Pipeline caveat: `site/.astro/`
  caches rendered Markdown — delete it after remark-plugin edits.
- **Git history:** stripped 2026-06-11 (`strip-history.sh` executed;
  all commit hashes changed). Old hashes in dated notes refer to
  pre-strip history.

## Repository structure

```
README.md                          Hungarian-language landing page (repo root)
CONTRIBUTING.md                    Hungarian contributor guide (GitHub web UI)
SOURCES.md                         Attribution for all consulted constitutions
constitution.md                    Master document assembling all articles (English)
alkotmany.md                       Hungarian master document (assemble-constitution.py --hu)
kozertheto-kiadas.md               Plain-language Hungarian companion (non-binding civic edition)

articles/                          Drafted articles (English), one file per article
translation/                       Hungarian translations mirroring articles/ (hu-v2)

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
    pass-2/                        Second-pass prompts (CCP-data-centric; to run)
  drafting/                        102 per-article prompts (generated from SKELETON.md)
  translation/                     Per-article translation prompts (generated)
  workflow/                        Cross-cutting prompts (adversarial-review,
                                   consistency-pass, cross-reference-audit,
                                   resume-after-interruption)

scripts/
  generate-article-prompts.py      Regenerates prompts/drafting/ from SKELETON.md
  generate-translation-prompts.py  Regenerates prompts/translation/ from articles/
  generate-sources.py              Regenerates SOURCES.md from article frontmatter
  assemble-constitution.py         Regenerates constitution.md from articles/
  check-cross-refs.py              Mechanical consistency checker (run after any edit)
  verify-pass2-claims.py           Re-derives the load-bearing pass-2 statistics
  renumber-42a.py                  One-off 2026-06-11 consolidation (kept as the mapping record)
  strip-history.sh                 Pre-public git history strip (executed 2026-06-11)

site/                              Public website — Astro 5 scaffold, builds green (103 pages)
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
- Companion and site copy (kozertheto-kiadas, README, CONTRIBUTING,
  website, issue forms) additionally follow STYLE-HU §8 (plain-language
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
   across all 193 in-force constitutions, not just the top-50 in
   `research/country-weights.md`.
2. **CCP Chronology (`data/chronology/ccpcce_v6.csv`).** Adoption,
   amendment, suspension, and reinstatement events since 1789. Use it for
   provision-durability analysis (PLAN §3b) — how often a clause type has
   been added, amended, or dropped.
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
members (the EU multiplier ensures this). Non-EU sources (Switzerland,
Norway, Iceland, etc.) carry a × 0.65 multiplier and are consulted where
EU sources are silent or weak on a specific topic.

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
4. Runs `scripts/check-cross-refs.py` and `scripts/assemble-constitution.py`
   before declaring completion.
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
- `.DS_Store`, `.claude/`.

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

# AGENTS.md

Shared guidance for coding agents (Codex, Claude Code) in this repository.
`CLAUDE.md` imports this file; edit project facts here only.
Read it at the start of every session, then `research/HANDOFF.md`.

## Project

A crowdsourced civil draft of a new Hungarian constitution: Preamble +
Articles 1–101 (102 units), English working text with a complete Hungarian
translation. Public-facing material is Hungarian; research and drafting
artefacts are English. László Sándor has final editorial authority.

The open-ended research phase is over. Work follows the drafting protocol
below and the scaffolding files; do not improvise.

## Current state (2026-12-23)

- **Milestone:** media discussion release, published on
  [Qubit](https://qubit.hu/2026/12/21/megirattam-az-uj-magyar-alkotmanyt-a-geppel-most-te-jossz)
  on 21 December 2026. Site live at https://amialkotmanyunk.hu/ since
  16 November 2026. Native constitutional-law
  proofreading of the Hungarian is pending: never claim `hu-final` or legal
  certification. Reviews so far are bounded scenario/adversarial checks.
- **Official process:** in December 2026 the Ministry of Justice published a
  procedural bill for preparing a new constitution (Government drafts; a
  40-member advisory Constitution-Making Body; confirmatory referendum).
  The companion pages position this draft as a ready civil benchmark for it.
- **Where history lives:** current actions in `research/HANDOFF.md`; dated
  session history in `research/HANDOFF-archive.md`; owner rulings and their
  reasons in `research/DECISIONS.md` (read the dated entry before reopening any
  choice); evidence and audits in `research/reviews/` (dated file names).
- **Key reviews:** `evidence-errata-2026-09-14.md` (evidence limits),
  `round-audit-2026-11-09.md`, `peer-alignment-2026-11.md`,
  `empirical-alignment-2026-11.md` (grades the evidence behind main choices;
  claim evidence only where it grades it), `public-alignment-2026-11-24.md`
  (current public comparison and 2026-01-01 baseline),
  `europe-map-2026-11-27.md`, `evaluation-and-social-capital-2026-11-30.md`.

## Hard rules

- **Three gates for any text change:** a peer anchor, the evidence standard
  (`PLAN.md` §5), and the likelihood of the failure addressed.
- **Never renumber articles** — public URLs are keyed to article numbers.
  Never rewrite stable Hungarian slugs in `site/src/lib/slugs-hu.json`.
- **Numbering:** current files use 1–101. Historical research/reviews/decisions
  keep original numbering (old 42a → 43, old 43–100 → 44–101; mapping in
  `scripts/renumber-42a.py`).
- **Paired texts:** an accepted change lands in both `articles/` and
  `translation/`. Exact paired versions are tracked in
  `research/bilingual-revisions.json` (`scripts/bilingual_revisions.py`);
  record a review only after inspecting the changed pair.
- **Hungarian style:** offices and "állam" are lower-case (STYLE-HU §4).
  Companion/site copy follows STYLE-HU §8 (plain language); the constitutional
  register follows STYLE-HU §2–4.
- **Evidence:** ranking weights are not evidence of institutional
  effectiveness; CCP feature counts cannot show that safeguards work (the 2011
  text scores like the draft). Empirical claims follow `PLAN.md` §5.
- **Privacy:** the feedback Worker's recipient address must never enter
  tracked files, browser code or PUBLIC variables. Never publish the private
  `a-mi-alkotmanyunk-archive` repo. Commit with the GitHub noreply address.
- **Do not redistribute:** `private/`, `research/weighing/*.csv`,
  `research/nature/*.pdf`, `research/hungen/` (cite bibliographically only),
  the CCP CSVs under `data/`, `.claude/`, `.codex/`.

## Drafting principles

- Plain prose over legalese; dignified-but-modern register (`research/STYLE.md`).
- Prefer provisions with long track records in stable democracies; apply the
  durability buckets of `PLAN.md` §3b; avoid flip-flop provisions.
- Do not contradict Hungarian ordinary law that should reasonably survive.
- EU-membership compatibility is a hard constraint.
- Civic constituent subject; no ethno-religious essentialism (`PLAN.md` §4a).
- Article bodies hold constitutional text only — commentary goes to
  `research/topics/` or DECISIONS.

## Sources and weighting

- `research/country-weights.md`: 50 published weights (EU multiplier already
  applied; top 26 are EU members). The main benchmark covers all 50; report
  EU-26 separately. Look for strong non-EU wording too.
- Hungarian baseline = historical anchor, filtered for abuse-resistance
  (`research/topics/hungarian-baseline.md`).
- **CCP Characteristics** `data/characteristics/ccpcnc_v5.csv` (local,
  untracked): query first for prevalence, with an explicit population and
  year. Snapshot = 197 in-force polity records in 2023; 17/26 EU peers imputed.
- **CCP Chronology** `data/chronology/ccpcce_v6.csv` is currently **absent**:
  restore it privately before claiming fresh durability results.
- Topic files `research/topics/*.md` and `*-pass2.md` hold extracted
  quotations — read before re-fetching. Offline peer corpus:
  `scripts/peer_corpus.py`. Constitute API only for exact-text retrieval.

## Drafting protocol (every drafting or revision session)

1. Read STYLE, SKELETON, GLOSSARY, DECISIONS, CROSS-REFS, HANDOFF and the
   relevant topic files (first pass and pass 2) before writing prose.
2. Stay within the SKELETON summary; if it is wrong, flag it in HANDOFF.
3. Update GLOSSARY, DECISIONS, CROSS-REFS and HANDOFF; keep SKELETON in sync
   with any approved text change. Regenerate prompts if SKELETON changes
   (`python scripts/generate-article-prompts.py`; overwrites manual edits).
4. Run the checks below.
5. Commit `feat(article-NN): draft <title>` or `fix(article-NN): <change>`.

Workflow prompts live in `prompts/workflow/` (consistency pass,
cross-reference audit, seven-persona adversarial review, resume).

## Commands

```bash
python scripts/check-cross-refs.py            # after any article edit
python scripts/check-companion-refs.py        # tartalom/ cites only real provisions
python scripts/assemble-constitution.py       # constitution.md
python scripts/assemble-constitution.py --hu  # alkotmany.md
python scripts/generate-sources.py --check    # SOURCES.md in sync with frontmatter
python -m unittest discover -s scripts/tests  # script tests (also run in CI)
cd site && npm run check && npm run build     # Astro check, build + Pagefind
```

When public text or coding changes, follow `site/README.md` for the
alignment release (`scripts/alignment_release.py`).

## Article file format

See any file in `articles/` for the frontmatter fields (`article`, `title`,
`part`, `primary_sources`, `hungarian_baseline_used`, `references_articles`,
`referenced_by_articles`, `status`: draft-v1 → draft-v2 → final).

**Gotcha:** quote any scalar containing `": "` (e.g.
`why: "short and clear: independent…"`). Python scripts tolerate it; Astro's
`js-yaml` rejects it and the site build fails. `translation/` mirrors file
names and frontmatter; GLOSSARY's Hungarian column drives terminology.

## Website and deployment

- Worker `ami-alkotmanyunk-site` serves static assets (`site/wrangler.jsonc`;
  use Wrangler inside `site/`). Workers Builds deploys `main`: after a push,
  verify the commit-specific GitHub check and the live site.
- Suggestions: GitHub issues are primary; the Hungarian `/javaslat/` form
  posts through the `FEEDBACK` service binding to the private Worker
  `ami-alkotmanyunk-feedback` (Turnstile, restricted `send_email`). Local/PR
  config keeps it disabled. Provisioning: `workers/feedback/scripts/provision.mjs`.
- `www` redirects to the apex.

## Git

- English commit messages, conventional prefixes (`feat:`, `fix:`, `docs:`,
  `research:`, `chore:`, `review:`); one logical change per commit.
- New commits over amending; never force-push `main` without an explicit
  request; never skip hooks unless asked.
- History was stripped (2026-06-11) and the public repo recreated
  (2026-12-03): old hashes in historical notes were remapped.

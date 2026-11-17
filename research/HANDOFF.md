# HANDOFF

Current state and next actions, updated **2026-11-17**. Historical records live
in [HANDOFF-archive.md](HANDOFF-archive.md); reasons in [DECISIONS.md](DECISIONS.md).

## Release state

The public discussion draft is live on `https://amialkotmanyunk.hu/` and pushed
to `main`. László Sándor has editorial authority. English is the initial
baseline; Hungarian-only contributions are welcome and accepted changes are
reconciled both ways. GitHub is primary. The fallback recipient exists only in
ignored private configuration; never publish it in code, documentation or build
output.

## Completed

- Targeted evidence reproduction and errata, with the historical dossiers
  preserved. Source corrections integrated; the dated baseline inventory remains
  distinguishable from the current 236-entry/24-identifier inventory.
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

## Session of 17 November 2026 — on branch `round-2026-11b`, not merged

Research and source metadata only. No article body changed.

- **Sources read.** Every cited foreign provision was read beside its article
  (`python3 scripts/peer_corpus.py read 0-101`). 6 entries removed, 16 ranges
  narrowed, 5 provisions corrected, 6 duplicates merged, 505 entries added
  after checking each against the corpus. All 26 EU peers are now cited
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

## Next actions

1. **Owner: review and publish the branch.** `git diff main..round-2026-11b`,
   then `git switch main && git merge --ff-only round-2026-11b && git push`.
   A push does not deploy yet: from a clean checkout outside any synced folder
   run `cd site && npm ci && npm run build && npx wrangler deploy` (the build
   needs the two public variables in `site/.env.production`).
2. **Owner, once, in the Cloudflare dashboard:** connect the repository to the
   Worker so that pushes deploy (steps in `site/README.md`).
3. **Owner rulings on seven candidate additions** (`peer-alignment-2026-11.md`,
   "Candidates for the owner's ruling"). Recommended: review of treaties before
   ratification (Article 68), rights of the nationalities (Article 5), loss of
   mandate and incompatibility (Article 39). To consider: an interpreter and
   the right to silence (20), limits on child employment (30). Also confirm
   that the Prime Minister, not the head of state, appoints ministers (55(3)).
   Draft only after the ruling, under the three gates, with a DECISIONS entry.
4. **Owner ruling on two lines for the debate page:** the evidence against a
   high immunity threshold (39(3)) and the cost of excluding budget questions
   from referendums (77(3)). Both are in `empirical-alignment-2026-11.md`.
5. **Hungarian full read of all 102 units.**
   - Reading aid: `python3 scripts/hu_review.py 0-24` prints each English
     paragraph beside the Hungarian one and flags long sentences and words
     STYLE-HU asks us to avoid; `--flags` lists only the flags, `--summary`
     gives one line per unit.
   - Batches: 0–24, 25–36, 37–59, 60–70, 71–86, 87–101. One commit per batch,
     `fix(article-NN,…): Hungarian read`.
   - For each batch: read the pairs; revise for STYLE-HU §2–4; where the 1989
     Constitution has a counterpart, compare the wording (it is the reference
     register; the pre-1989 register is only a negative filter). The 1989 text
     is not in the repository: save Act XX of 1949 as in force in 2011 from
     njt.hu under the ignored `research/raw/` first.
   - Keep paragraph markers mirrored, then record the changed pairs with
     `scripts/bilingual_revisions.py record --article … --reviewer … --note …`,
     keep `tartalom/kozerthetoen.md` in step, run the three checks and both
     assemblies.
   - Where to start, from `hu_review.py --flags`: 8(2) (a 32-word sentence);
     "amennyiben" in 24(1), 24(4) and 99(1); "illetve" in 42(7) and 51(d);
     "tekintetében" in 42(4); "állami szervek" in 68(1)(d); "hatályosulnak" in
     94(2). The flags are few because earlier passes fixed vocabulary. The read
     itself is about rhythm and idiom, which no script sees.
6. **Sources, later.** Add Luxembourg's 2023 text and Malta's post-2020 text to
   the corpus when Constitute carries them; order each article's entries by
   closeness (they are still in historical order, oldest first).
7. Raise HSTS to a month, then a year; tighten the report-only CSP; retire the
   Pages project after the Worker has run quietly.
8. Native constitutional-law review and Hungarian legal-prose proofreading
   remain scheduled by the owner; retain `hu-vN` statuses until completed.
9. When a text change alters an answer on the CCP questionnaire, update
   `draft-ccp-coding-2026-11.csv` and re-run `scripts/peer_alignment.py`.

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

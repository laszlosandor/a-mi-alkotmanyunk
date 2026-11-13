# HANDOFF

Current state and next actions, updated **2026-11-12**. Historical records live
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

## November 2026 round — on branch `round-2026-11`, awaiting owner review

Not merged, not pushed, not deployed. Live changes made on Cloudflare only:
`www` redirects to the apex (zone redirect rule; the `www` record is an
originless placeholder) and HSTS is at one week.

- Audit: `research/reviews/round-audit-2026-11-09.md`. Owner rulings of
  10 November and what was drafted: `research/DECISIONS.md`, entry 2026-11-11.
- Text: 43 paired article drafts (restorations, budget dissolution, devolution
  for stalled appointments in Article 86, shorter 42/47/48/54/57/91, Part III
  as rights and objectives of the State, immunity at two thirds). Hungarian
  offices and "állam" are lower-case. All eleven checker layers clean.
- Auxiliary pages are Markdown in `tartalom/` (Hungarian file names); the
  root `CONTRIBUTING.md`, `VITAKERDESEK.md`, `SZERKESZTES.md` and
  `kozertheto-kiadas.md` are gone. `scripts/check-companion-refs.py` guards
  the companion's citations.
- Site: one shell, quiet full text, article pages with "Lásd még", linked
  references with previews. See `site/ARCHITECTURE.md`.
- Hosting on Workers is prepared (`site/wrangler.jsonc`, `site/worker/`), not
  cut over; steps in `site/README.md`.
- Provenance, first tranche: `research/reviews/source-resolution-2026-11.md`.

## Next actions

1. Owner review of the branch (`git diff main..round-2026-11`), then merge.
2. Hosting cutover to the Worker after the merge (`site/README.md`).
3. Provenance, second tranche: read each "found" entry against its draft
   article and re-rank the sources; then the site label can return to sources.
4. Native constitutional-law review and Hungarian legal-prose proofreading
   remain scheduled by the owner; retain `hu-vN` statuses until completed.
5. Raise HSTS to a month, then a year; tighten the report-only CSP.
6. The Hungarian text was revised article by article where it changed; a full
   read of all 102 units against the 1989 wording is still to be done.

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

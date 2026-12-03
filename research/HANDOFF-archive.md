# HANDOFF archive

Dated session history moved out of `research/HANDOFF.md` on 2026-06-10
(CS-6 of the Fable 5 repo review) so the live HANDOFF stays a short
status-and-next-action file. Sections below are verbatim and in their
original order: the post-draft phases first, then the recommended drafting
order, discipline reminders, resolved open questions, the batch-by-batch
drafting log, the sixteen pass-2 research digests, and the final
next-action notes as they stood when each was written. Newer entries are
NOT added here automatically — HANDOFF carries the present; this file
carries the past.

---

## 2026-06-09 — Assembly, full audit, and adversarial review complete

**Assembly.** `constitution.md` is generated from `articles/` by the new
`scripts/assemble-constitution.py` (idempotent; re-run after any article
change). Preamble + Parts I–XVII, articles 1–42, 42a, 43–100 verified in
order.

**Full audit** (`research/reviews/cross-refs-2026-06-09-full.md`). Mechanical
layers clean via the new `scripts/check-cross-refs.py` (102 units; prose ↔
frontmatter ↔ regenerated inbound ↔ master document; 0 findings). Judgment
layers surfaced 7 findings (F1 88(1)↔24(1) basis chain; F2 87(4) confirmation
majority; F3 100(2)(a) cites 65 vs 66; F4 missing Article 42 promulgation
backstop — the STYLE-example Speaker rule; F5 missing amendment-promulgation
rule in 95; F6 53(3) "refined by law" wording; F7 72(3) transition for
pre-existing single-community laws → transitional-Act checklist). Lower-law
compatibility reviewed part-by-part; all intended supersessions trace to
logged decisions.

**Adversarial review** — seven personas, seven files
(`research/reviews/adversarial-{A–G}-2026-06-09.md`), top findings:

- **A (constitutional lawyer):** 96/95(3) "provisions concerning" hands the
  Court amendment-gatekeeping with no metric; 88(1) basis chain (=F1); 24(1)
  names no legitimate aims; 42a(3) boundary doctrine missing; 76(5) binding
  effect temporally/materially open.
- **B (authoritarian, 51%):** two-thirds-office vacancy veto game (no
  deadlock/holdover rule); the referendum as plebiscite engine (no rights
  exclusion, low quorum, unbounded binding effect); 53(3) formation clock
  "refined" by ordinary law; rules-of-procedure majority control + no
  minority convening right; local electoral rules left to bare majority.
- **C (opposition):** 42a list expandable by 2/3 amendment **without
  referendum** (add 42a to the 95(3) triggers); Article 66 nomination gate
  has no anchored gatekeeper; local elections unprotected; nationality
  participation vanished; no minority pre-promulgation referral.
- **D (citizen):** law-type opacity (cardinal vs ordinary); Article 24
  abstraction; Part III promise-then-"set out in law" pattern; 76(4)
  referendum math needs the one-quantity rewording; renumber 42a in the
  final consolidation.
- **E (Venice):** Article 63 — PG removal entirely unregulated + no
  functional-independence statement (top finding of the whole review);
  collective-expulsion ban and individual-assessment guarantee missing
  (P4-4 ECHR); 87(4) machinery under-specified; judicial-council detail one
  level too low; nationality-participation retrogression (FCNM Art 15).
- **F (economist):** Article 80 is an empty shell if the cardinal Act never
  passes (default rule or transitional instruction needed); 73
  unfunded-mandate litigation unpriced; Part III justiciability creep; 78(3)
  has no verifier; no monetary-financing bar in 81.
- **G (historian):** 1848/1956 absent from the Preamble; "regained" in the
  1989–90 clause asserts a false golden age ("established"); total
  beyond-the-borders silence is the most attackable gap (one
  cultural-solidarity sentence, no citizenship/territory content); the
  Article 99 continuity-over-renewal default must be chosen consciously;
  borrowings needing translation care (Boundary Commission, duties
  framing).

**Convergent clusters for the revision round (multiple personas + audit):**
(1) referendum hardening — 76(3) rights/96-core exclusion + bounded binding
effect [A5+B2+E]; (2) emergency machinery — 88(1) basis chain, 87(4)
certification/confirmation, priority CC review of declarations [F1+F2+A2+E3];
(3) two-thirds-office deadlock/holdover rule [B1+G4]; (4) 66 nominating-body
anchoring [C2+E4]; (5) 42a → 95(3) trigger [C1]; (6) local-election
protection [B5+C3]; (7) PG removal/independence [E1]; (8) nationality
participation [C4+E5]; (9) Preamble identity items [G1–G3]; (10) one-sentence
mechanical fixes — Speaker backstop (F4), amendment promulgation (F5), 53(3)
wording, 76(4)/95(4) rewording, 83(4) conditions floor, collective-expulsion
ban (E2).

## Recommended drafting order

Drafting can proceed in parallel within batches, but the recommended sequence
is:

**Batch 1 — Anchors that other articles reference**
Run before any other articles:
- Article 24 (general limitations) — referenced by all rights articles
- Article 65, 66, 67, 68, 69 (Constitutional Court) — referenced by rule-of-law
  and individual rights enforcement
- Article 1, 2, 3 (foundational provisions)

**Batch 2 — Core institutions**
- Articles 37–46 (the National Assembly)
- Articles 47–51 (the President)
- Articles 52–58 (the Government)

**Batch 3 — Rights**
- Articles 7–23 (fundamental rights)
- Articles 25–32 (social, economic, and cultural rights)
- Articles 33–36 (duties and citizenship)

**Batch 4 — Specialized institutions**
- Articles 59–64 (judiciary)
- Articles 70–73 (local government)
- Articles 74–77 (elections and direct democracy)
- Articles 78–82 (public finances)
- Articles 83–85 (oversight bodies)

**Batch 5 — System-level provisions**
- Articles 86–90 (defence and emergency)
- Articles 91–94 (international law and EU)
- Articles 4, 5, 6 (foundational provisions left for late drafting because
  they touch on identity questions best settled after rights are drafted)
- The Preamble (draft last — it can be set after all substantive articles
  exist)

**Batch 6 — Closing**
- Articles 95–96 (amendment)
- Articles 97–100 (transitional)

## Discipline reminders

1. Every drafting session reads STYLE.md, SKELETON.md, GLOSSARY.md, DECISIONS.md,
   and CROSS-REFS.md before writing.
2. Every drafting session updates GLOSSARY.md if it introduces a defined term,
   DECISIONS.md if it makes a non-obvious choice, and HANDOFF.md before ending.
3. After every batch of 3–5 articles: re-read STYLE.md and GLOSSARY.md, then
   reconcile the new articles' `cross_refs_out` / `cross_refs_in` pairs against
   their targets.
4. After each complete batch of articles, run a cross-reference audit (treat
   `cross_refs_out` as authoritative, regenerate `cross_refs_in` mechanically,
   update CROSS-REFS.md from the result).
5. Adversarial review — a deliberately sceptical pass that argues against each
   article from the standpoint of the PLAN §7 watchlist — only after the full
   draft exists.

## Open questions for human decision

The four standing questions below were **resolved in the 2026-06-08 round-2
reconciliation** (see `DECISIONS.md` 2026-06-08 and
`research/reviews/scaffolding-reconciliation2.md`):

- **Voting age:** RESOLVED — eighteen as a floor ("not higher than eighteen"),
  Article 22 (`VOTEMIN`=1, 73% EUw).
- **Christian heritage:** RESOLVED — omit (corroborated: `GOD` is the
  most-removed identity provision; the 2011 Avowal's named figures sit at 0% EU
  prevalence). If mentioned at all, Preamble only, abstractly.
- **Numeric debt rule:** RESOLVED — defer the number to the Article 80 cardinal
  Act (now on the Article 42a closed list); CCP is fiscally blind, so the number
  is a policy choice, not a prevalence one.
- **Right to housing:** RESOLVED — omit (`SHELTER` 19% EUw, below the bar;
  Hungary already codes a housing state-aim). If added later, the Portuguese
  Art 65 / Spanish Art 47 state-objective register.

Decisions made during the 2026-05-28 reconciliation pass — no longer open:

- Term length of the President: five years, single re-election. Universal in
  the EU-republic pool.
- Cardinal-Act scope: closed list in new Article 42a.
- Amendment procedure: layered (two-thirds + sixty-day interval + mandatory
  referendum for core changes + no amendment during a state of exception).
- Article 24 non-derogable rights: enumerated (dignity, life and integrity,
  conscience and religion, criminal-law legality).
- Article 1 neutrality clause: adopted.

Round-2 (2026-06-08) decisions are recorded in `DECISIONS.md`. Candidate
additions surfaced by pass-2 but not adopted are tracked in
`research/candidate-additions.md` for per-article resolution during drafting.

**Drafting-time safeguards that no prevalence check can validate** (write with
care; flag for adversarial review — Reconciliation2 §E):

- **Articles 89–90 + Article 24 non-derogable floor.** Judicial review during a
  state of exception, duration/renewal caps, the 15-day confirmation, and the
  non-derogable-rights list are CCP-invisible. Draft carefully; adversarial read.
- **Article 39 immunity waiver threshold** — five-sixths of those voting.
- **Articles 65–66 Constitutional Court election** — the 2/3 vote, the thirds
  staggering, and the judicial/expert nomination gate must all be written in.

## 2026-05-29 — Pass-2 quantitative findings for preamble-and-state-identity

Output: `research/topics/preamble-and-state-identity-pass2.md` (CCP v5 + v6,
N = 200 in-force constitutions). Scope: Preamble, Articles 1, 2, 4, 5.

- **Outliers flagged: none.** Every testable in-scope design choice is
  Mainstream or Defensible-minority in the weighted-EU pool and durable. The
  flip-flop-prone provisions (`GOD`, `SOCIALSM`, `MARKET`, `PREVCOND`,
  `FIGURES`) are the very ones SKELETON/DECISIONS already exclude — pass-2
  corroborates the exclusions.
- **Strongest positives:** religious neutrality (`OFFREL`=3/`SEPREL`=1) is 53%
  weighted-EU with **zero** reversals in the in-force pool; minority-language
  protection (`LANGPROT`) is the fastest-spreading provision (+40 since 1990);
  rule of law (58% EUw, +53) and human dignity (72% EUw, +41) both mainstream
  and rising.
- **Candidate additions: none.** Every ≥66%-EU provision is already placed.
- **Hostile-witness flags:** (1) any *historical-conditions narrative* in the
  Preamble is a 12%-EUw, high-churn choice (`PREVCOND` is the most-shed
  preamble element) — keep the history clause minimal; (2) `GOD` is the
  most-removed identity provision (Netherlands 2002, Luxembourg 1983, France
  1884 within still-in-force texts) — omission is trend-aligned, but 7 EU
  states still mention God; (3) the 2011 Avowal's named figures sit at 0% EU
  prevalence.
- **Coding gaps (untestable here):** popular sovereignty / source of authority
  (Article 2 core), coat of arms and national holidays (Article 4), "indivisibility"
  of the state (Article 1), Hungarian Sign Language (Article 5). CCP v5 does not
  code these; surfaced, not resolved.
- **Open questions for human decision:** (1) render Article 1 "indivisible" as
  the codeable "unitary" (37% EUw) or keep "indivisible"? (2) constitutionalise
  national holidays (Article 4) despite no comparative coding? (3) retain the
  "ideology" limb of the Article 1 neutrality clause (near-unique to Slovakia)
  or rely on religious neutrality alone (Mainstream)?

## 2026-05-30 — Pass-2 quantitative findings for social-and-economic-rights

Output: `research/topics/social-and-economic-rights-pass2.md` (CCP v5 + v6,
N = 200 in-force constitutions). Scope: Articles 18, 19, 25, 26, 27, 28, 29, 30,
31, 32.

- **Outliers flagged: none.** Every *testable* in-scope design choice is
  Mainstream or Defensible-minority in the weighted-EU pool and durable. No
  contentious flip-flop in the decision-relevant sense (the large all-time repeal
  counts are 19th-century and post-communist regime replacement / socialist-wording
  shedding, not peer within-system repeals).
- **Strongest positive:** the environment clause (Art 32) is the single
  fastest-spreading provision in the topic — `ENV` 88% EUw and **+63 countries
  since 1990**. Trade-union freedom (`JOINTRDE` 77% EUw) and education (`EDUCATE`
  96% EUw) are anchor-grade and near-immovable. Expropriation (`EXPROP`) and the
  forced-labour prohibition (`SLAVE`) have ~0 post-1990 repeals.
- **Candidate additions: none clear the ≥66%-EU bar.** Every ≥66%-EU provision is
  already placed (property, expropriation, education, environment, trade unions).
  Housing (`SHELTER` 19% EUw) and consumer protection (`CONRIGHT` 19% EUw) remain
  **below the bar** — the existing open questions stand; pass-2 adds only that
  neither is a prevalence-driven "must-add" (both are trajectory-and-first-pass
  calls). Hungary already codes a housing state-aim (`96`).
- **Dominant coding caveat:** CCP codes in the *subjective-right* register;
  content framed as a *state duty/objective* (the Nordic/German register, and much
  of Hungary's own text) is coded `96`, so rates systematically understate
  prevalence for health, social security, family, child protection, housing, and
  natural resources.
- **Hostile-witness flags:** (1) **Art 29** — the marriage/family **definition**
  choice (protect without defining; forms to ordinary law) is the abuse-resistance
  core (PLAN §7, first-pass §4e) but is **not measurable** in CCP: gendered
  definitions incl. Hungary's own are coded `96`, and only 2 EU states code a
  "man-and-woman" *right*. (2) **Art 27** — Hungary's 2011 text **dropped** the
  explicit just-remuneration right the 1949 text had; and the strongest welfare
  states (Finland's 1999 Constitution — the first-pass #1 model) code health,
  remuneration, and compulsory education as **state duties, not subjective
  rights**, in mild tension with the 2026-05-18 "individual rights + obligations"
  decision. (3) **Art 28** — `FINSUP_4` (parenthood support) is the churniest
  welfare clause (22 post-1990 repeals + 53 additions); argues for principle-level
  contingency list with details in ordinary law. (4) **Art 18** — "adequate"
  compensation is the least-used coded standard (8% EUw); EU mode is "fair/just"
  then "full".
- **Coding gaps (untestable here):** social-function-of-property qualifier
  (Art 18); right-to-work / full-employment duty (Art 27); solidarity & personal
  contribution (Art 28); marriage/family definition (Art 29); best-interests
  standard (Art 30); autonomy/inclusion framing for disability & elderly (Art 31);
  cultural heritage & future-generations (Art 32). All governed by the first-pass
  qualitative file.
- **Open questions for human decision:** (1) housing — add a state-objective
  clause (ES Art 47 / PT Art 65) or keep out? (2) consumer protection — add a short
  state objective (ES Art 51 / PT Art 60) or rely on EU law? (3) Art 27 register —
  subjective-right pitch vs a duty-pitched limb for full employment / fair pay,
  given the highest-quality welfare comparators use the duty register.

## 2026-05-30 — Pass-2 quantitative findings for structure-of-government-separation-of-powers

Output: `research/topics/structure-of-government-separation-of-powers-pass2.md`
(CCP v5 + v6, N = 200 in-force constitutions). Scope: Articles 1, 2, 3, 37, 42a,
45, 47, 49, 50, 52, 59.

- **Outliers flagged: none.** No in-scope choice is <20% EUw or a ≥3-peer
  flip-flop. Nine of eleven articles' testable choices are Mainstream + durable;
  two are Defensible-minority (Art 42a, Art 47).
- **Strongest positives:** the **constitutional court** (`JUDCRTS_2`/`INTERP_2`
  76% EUw) has **zero peer within-system removals ever** and is the
  fastest-spreading institution in the topic (+46 / +45 since 1990) — anchor-grade
  for Arts 3, 59. Parliamentary accountability is EU-concentrated and durable:
  government-dismissability 88% EUw, no-confidence 80% EUw, collective
  responsibility 89% EUw, interpellation 80% EUw (Art 45). Dual-executive
  parliamentary structure 92% EUw (Arts 1, 52); judicial independence 80% EUw,
  no peer removal (Art 59); 5-yr presidential term ~75% of EU presidencies and
  oath 93% EUw (Art 47).
- **Candidate additions: none.** Every ≥66%-EU structural provision is already
  placed. The one ≥50% omission — presidential **decree** power (`HOSDEC` 56% EUw)
  — is omitted **on purpose**; decree power is the most-stripped HoS power in the
  modern peer set (Latvia, Poland, Montenegro, Ukraine within-system; net-negative
  post-1990), so SKELETON Art 49's omission is a positive, evidence-backed restraint
  (Hungary's current text codes `HOSDEC=1`).
- **Hostile-witness flags:** (1) **Art 47** — indirect presidential election is a
  **35%-EUw minority** among the 20 EU republics (direct election is 65%) **and**
  runs against the post-1990 current: 27 constitutions switched to **direct**
  election vs 8 to indirect, with peers Bulgaria, Romania, Lithuania, Poland,
  Finland, Czechia, Slovakia all moving to direct; only Estonia went indirect. The
  CCP figure padding the "indirect" count (Czech Republic) is **stale** — Czechia
  switched to direct in 2013. Still Defensible (every ceremonial-president
  republic — DE, IT, GR, EE, LV, MT — keeps indirect, none reversed; DECISIONS
  rival-mandate rationale), but it is the deliberate counter-current choice. (2)
  **Art 42a** — `SPECLEG_1` (organic law, 29% EUw, durable) validates the cardinal-Act
  *category* but is **blind to breadth**; the closed-list abuse-resistance discipline
  is uncodeable and rests on first-pass §9c/§10c, hungarian-baseline §6f, PLAN §7.
- **Coding gaps (untestable here):** separation-of-powers clause (Arts 1, 3),
  popular sovereignty / source of authority (Art 2), constitutional-supremacy
  clause (Art 3), **countersignature** (Art 50 — zero codebook hits, entirely
  untestable), free legislative mandate (Art 37), the **constructive** variant of
  no-confidence (Art 45), dissolution free-vs-conditional limits (Art 49/46). CCP
  codes mechanics, not these principles; all governed by the first-pass file.
- **Open questions for human decision:** (1) Art 47 — retain indirect presidential
  election (minority + trend-bucking, but principled and durable in the
  ceremonial-president cluster) or reconsider given the strong peer move to direct
  election? (2) Art 42a — comparative case supports the cardinal-Act *category*;
  the *closed list* rests purely on the Hungarian abuse record, not on prevalence.

## 2026-05-31 — Pass-2 quantitative findings for the-legislature

Output: `research/topics/the-legislature-pass2.md` (CCP v5 + v6, N = 200 in-force
constitutions). Scope: Articles 37, 38, 39, 40, 41, 42, 42a, 43, 44, 45, 46.
Articles 37, 42a, 45 carry their canonical structural treatment in topic 04; this
file is the legislature-internal layer (immunity, term, electoral-system
specification, sessions/quorum/committees, initiative, promulgation/override,
budget and treaty special processes, dissolution).

- **Outliers flagged: none.** No in-scope SKELETON choice is <20% EUw or a ≥3-peer
  flip-flop. Nine of eleven articles' testable choices are Mainstream + durable;
  two are Defensible-minority (Art 42 citizen-initiative limb 34% EUw; Art 42a
  organic law 29% EUw per topic 04).
- **Strongest finding is POSITIVE and points at the existing text, not the
  SKELETON — Art 39 immunity.** All 26 EU members code `IMMUNITY`=2 (**Limited**,
  100% EUw); absolute immunity is 0% EUw and 1% of 200. **Hungary alone codes
  Absolute (`1`) — a broadening its own 2011 Fundamental Law introduced over the
  Limited 1949/1989 position** (CCP HU trajectory: 1949 limited → 2011 absolute).
  SKELETON Art 39's waivable/consent model rejoins the EU-universal Limited
  category, reverses the 2011 broadening, and runs with the only modern reform
  direction (Ukraine 1996 absolute→limited). *Caveat:* the **waiver threshold**
  (the real abuse lever, SE/FI 5/6) is **uncoded** — set it explicitly.
- **Other anchor-grade positives:** four-year term 69% EUw **and** the post-1990
  peer convergence point (EE, LV, LT, TW all reset to 4 — Art 38); special budget
  process 92% EUw (Art 43); promulgation `LEGAPP` 76% EUw and rock-stable (1 change
  ever, 0 modern — Art 42); member initiative 100% EUw (Art 42); legislature
  approves treaties 70% EUw (Art 44); committees 84% EUw, public sessions 84% EUw
  (Art 40/41); HoS dissolves 85% EUw (Art 46). **Zero modern within-system peer
  removals on every adopt/deny legislature variable** (§3b) — the whole Part V
  toolkit is durable where adopted.
- **Art 42 override mechanics support the no-absolute-veto design:** among EU
  states specifying an override threshold, simple/absolute majority dominates and a
  **supermajority override is essentially unique to Poland (3/5), 4% EUw** — no
  peer locks ordinary law behind a supermajority override.
- **Moves toward the EU norm that pass-2 corroborates:** adding committees of
  inquiry (Art 41 — `INVEXE` 62% EUw, `HU=98` lacks it); constitutionalising the
  electoral system (Art 38 — 63% EUw specify it, `HU LHELSYS=90` does not).
- **Candidate addition (one, marginal):** public/open sessions (`PUBMEET` 84% EUw)
  — SKELETON Art 40 does not explicitly state sittings are public; pro-accountability,
  no downside; **defer to human** (may be left to rules of procedure or covered
  elsewhere). No other ≥66%-EU legislature provision is missing.
- **Hostile-witness flags:** (1) **Art 38 PR floor** is the 63%-EUw majority
  static position but runs with the *Western* current, not the post-communist one
  — Bulgaria, Lithuania, Romania all moved their electoral systems *out* of the
  constitution into ordinary law (§3c); and `LHELSYS` does not code PR vs
  majoritarian. (2) **Art 42 citizen initiative** is a 34%-EUw minority (durable,
  +20 post-1990 — rising, not a flip-flop). (3) **Art 42a** breadth still uncoded
  (topic 04).
- **Coding gaps (untestable here):** free mandate (37); immunity **waiver
  threshold** (39 — the genuine abuse lever); self-adopted rules + "majority of
  votes cast" default (40); closed-list breadth of cardinal Acts (42a); budget
  rollover (43); conditional/cooling-off dissolution limits (46); constructive
  no-confidence (45→56). All governed by the first-pass file.
- **Open questions for human decision:** (1) Art 39 — set the immunity **waiver
  threshold** (uncoded; first-pass recommends SE/FI 5/6 against politicised
  prosecution). (2) Art 42 — keep the citizen-initiative limb (34% EUw, rising)?
  (3) Art 38 — keep constitutionalising "proportional or mixed" despite the split
  post-communist trend? (4) Art 40 — add an explicit public-sessions clause
  (`PUBMEET` 84% EUw) or confirm it is covered elsewhere?

## 2026-05-31 — Pass-2 quantitative findings for the-executive

Output: `research/topics/the-executive-pass2.md` (CCP v5 + v6, N = 200 in-force
constitutions). Scope: the 15 articles tagged `the-executive` — Articles 45, 46,
47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 86. (The session's "Article 11" is
the legacy Phase-4 "Government & PM" label; SKELETON id 11 is a privacy article and
is **not** in scope.) Articles 45, 47, 49, 50, 52 carry their canonical structural
treatment in topic 04; this file adds the executive-internal layer (HoS
term-limit/succession/removal, government formation, PM/ministers, no-confidence
machinery, government regulation, civil service, armed forces).

- **Outliers flagged: none.** No in-scope SKELETON choice is <20% EUw or a ≥3-peer
  flip-flop. Eleven of fifteen articles' testable choices are Mainstream + durable;
  four are Defensible-minority (Art 47, Art 51 court-trier, Art 57 coded
  regulation, Art 58 merit limb).
- **Strongest *new* finding is POSITIVE — Article 51 removal architecture.** Removal
  of the President **by the Constitutional Court** on a **2/3 parliamentary
  initiative** for **constitutional violation / serious offence** matches the durable
  EU-republic impeachment model cell-for-cell: removal provisions exist in **100% of
  EU republics** (`HOSDISS`), first-chamber initiative 60% EUw (EU-rep)
  (`HOSPDISS_2`), **Const.-Court-as-trier 34% EUw (EU-rep)** (`HOSADISS_8`) with
  **zero peer removals and +10 net post-1990**. Hungary already codes every limb;
  the court-tried adopters (BG, HR, CZ, DE, IT, SK, SI) are Art 51's DE Art 61 / IT
  Art 90 source family.
- **Article 48 two-term cap is doubly safe:** 81% of EU republics cap the presidency
  at two terms (`HOSTERML`∈2,4) and **no peer weakened a term limit post-1990** (the
  modern moves ran *toward* limits — Serbia, Lithuania, South Africa 5→capped);
  explicit no-limit is 0% of EU republics. (HU codes `=2` two-total; DE source codes
  `=4` two-successive — a drafting nuance inside the consensus.)
- **Other anchor-grade positives (zero modern within-system peer removals on every
  one):** promulgation `LEGAPP` 76% EUw (0 changes ever) and overridable veto
  `OVERRIDE` 56% EUw (Art 49); pardon `HOSPARD` 96% EUw (Art 49); government
  dismissable `HOGDISS` 88% EUw + no-confidence ground 80% EUw + first-chamber
  proposer 77% EUw (Arts 45/56); multi-body HoG investiture `HOGELECT`=4 88% EUw,
  with BG & RO having **moved into** it post-1990 (Art 53); cabinet 100% EUw + any
  collective-responsibility 89% EUw (Arts 52/55); armed forces 100% EUw (Art 86);
  lawful-administration `ILLADMIN` 56% EUw, +23 post-1990 (Art 58).
- **Decree restraint corroborated (cross-ref topic 04):** `HOSDEC` (Art 49) is the
  only **net-negative** executive power (−2 post-1990; peer-stripped Ukraine
  within-system, Latvia/Poland/Montenegro/Serbia by omission). SKELETON's omission
  is trend-aligned and drops a power Hungary's text carries (`HU HOSDEC=1`).
- **Candidate additions: none clear the ≥66%-EU bar** — every ≥66%-EU executive
  provision is already placed. Two *uncoded*, first-pass-recommended items surfaced
  for the human: an explicit **caretaker-government continuity clause** (Art 53) and
  a **numeric cabinet cap** (Ireland 7–15, Art 55).
- **Hostile-witness flags:** (1) **Art 47** indirect presidential election — 35% EUw
  among EU republics **and** trend-bucking (9 peer moves to direct vs 2 to indirect
  post-1990; Czech "indirect" code is stale), shared with topic 04 §6b. (2) **Art 51
  / Art 57 / Art 58** are Defensible minorities (court-trier 34% EUw; coded
  regulation 38% EUw; merit civil service 19% EUw) — each durable, each already
  Hungary's coding, none a flip-flop. (3) **Art 86** — `COMCHIEF` codes the *office*
  (HoS 76% EUw vs civilian-minister 16% EUw, the DE/DK/NL/SE cluster), not the
  "civilian command" *principle*; if the German Art 65a civilian-defence-minister
  model is intended specifically, it is the 16%-EUw `COMCHIEF`=96 path and should be
  stated in terms.
- **Coding gaps (untestable here):** countersignature (Art 50 — zero codebook hits);
  the **constructive** qualifier on no-confidence (Art 56); PM *Richtlinienkompetenz*
  (Art 54); numeric cabinet cap (Art 55); formation timing + caretaker rule (Art 53);
  conditional dissolution limits (Art 46); civil-service political neutrality (Art
  58). All governed by the first-pass file.
- **Open questions for human decision:** (1) Art 47 — retain indirect election
  (minority + trend-bucking but principled/durable) or reconsider? (2) Art 53 — add
  an explicit caretaker-government clause (uncoded; first-pass §15.2)? (3) Art 55 —
  adopt the Irish 7–15 cabinet cap (uncoded import)? (4) Art 48 — make the
  successive-vs-total two-term rule explicit (DE `=4` vs HU `=2`)?

## 2026-06-01 — Pass-2 quantitative findings for the-judiciary-and-constitutional-court

Output: `research/topics/the-judiciary-and-constitutional-court-pass2.md` (CCP v5 + v6,
N = 197 in-force constitutions; 18 defunct historical states dropped — 3 fewer than
prior sessions' 200, the GDR/Czechoslovakia/Yemen-PR, immaterial to rates). Scope:
Articles 3, 20, 51, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 89.

- **Outliers flagged: none.** No in-scope choice is <20 % EUw *and* the durability
  axis is clean across the whole topic. Most testable choices are Mainstream; four are
  Defensible-minority (Art 51 court-trier 41 % EUw; Art 66 term/election; Art 67
  party-constitutionality 34 % EUw; Art 68 individual complaint).
- **Durability is the strongest single result and it is entirely POSITIVE.** Across
  **every** in-scope variable, the count of **within-system amendment removals among
  the 26 EU peers is ZERO**. The only all-time amendment removals are authoritarian
  episodes (South Korea 1962/72, Belarus 1996, Ukraine 1994, Iran 1989, Bangladesh
  2014) — all non-EU. The constitutional court (`JUDCRTS_2`/`INTERP_2` 75.7 % EUw,
  +81 additions) and judicial independence (`JUDIND` 80.0 % EUw, +85, **no amendment
  removal ever**) are anchor-grade for Arts 59/65/67.
- **A positive that points at the existing text — Art 62.** `JC` (judicial council)
  is the topic's fastest riser (+91). **Hungary's own panel shows `JC` 1 → 2 at 2011**
  — the 2011 Fundamental Law abolished the constitutional judicial-council provision
  (the OBH single-president model). SKELETON Art 62 **reverses this** and rejoins the
  63.3 % EUw norm (council in ordinary-judge selection 52.6 % EUw). HU still codes `JC`=2.
- **Hostile-witness flags (all prevalence-, not durability-driven):**
  (1) **Art 66 — 12-year CC term is near-unique.** Among 20 EU CC-states only Slovakia
  codes 12 (`CONTERM`=12, 5.4 % EUw); the EU norm is **9 years** (9 states, 43.3 % EUw).
  The 12-year term is a **2011 HU innovation** (`CONTERM` 0→12 at 2011) kept as the
  shell. Defensible (German 12-yr lives in the BVerfGG so DE codes `CONTERM`=0;
  non-renewable + staggered) but counter-norm. (2) **Art 66 — pure NA-2/3 election:**
  legislature-in-CC-selection is the EU majority (56.3 % EUw) so mainstream by
  prevalence, but judiciary/council involvement is only 18.5 % EUw and first-pass §3c
  warns pure single-chamber 2/3 is the 2010–14 failure mode. **The 2/3 threshold and
  the staggering are both UNCODED** — CCP cannot verify the load-bearing safeguards.
  (3) **Art 63 — NA-elected Prosecutor General** is an 11.3 % EUw minority and runs
  *against hungarian-baseline §5b* (which says relocate the office); the 9-yr
  non-renewable term (7.2 % EUw-coded) is the insulation. (4) **Art 61 — retirement
  age "set by law"** is the EU plurality (58.2 % EUw) but is *looser* than Hungary's own
  `JUDRETIR`=3 coding and re-opens the 2012 (C-286/12) vector; constitutionalising the
  age is 37.8 % EUw and first-pass-preferred (§3i).
- **Candidate additions: none clear the ≥66 %-EU bar** — every ≥66 % EUw judiciary
  provision is already placed. Abuse-resistance items surfaced as *defer to human*:
  closed CC-removal-grounds list (`CONREM`=1, 27.6 % EUw, SI/HR/SK/LT/BG; lift from the
  Art 68 cardinal Act into Art 65/66?); constitutional retirement-age floor (Art 61);
  judicial salary protection (`JUDSAL` 11.4 % EUw — recommend *not* adding on prevalence).
- **Coding caveats (untestable here):** `AMPARO` codes only the Latin-American writ
  (1/26 EU), **not** the Verfassungsbeschwerde — Art 68 individual complaint is a coding
  gap (best proxy `CHALLEG_8` 26.8 % EUw); CCP codes the *decision* threshold
  (`UNCONPER`), never the **appointment** supermajority (Art 66); no variable for
  constitutional supremacy (Art 3), the legal profession (Art 64), term staggering
  (Art 66), the case-allocation/jurisdiction-floor anti-stripping clauses (first-pass
  §3g/§5b), or the "CC continues during emergency" principle (Art 89 — `CONPOW_5` 7.4 %
  EUw codes only an enumerated power, a measurement artefact not an outlier).
- **Open questions for human decision:** (1) Art 66 — 12-yr vs the 9-yr EU norm + 1/3
  rotation? (2) Art 66 — is pure NA-2/3 election enough, or add a judicial nomination
  gate (tri-thirds, 18.5 % EUw but first-pass-preferred)? (3) Art 63 — retain
  NA-2/3-elected prosecutor (against baseline §5b) or relocate? (4) Art 61 —
  constitutionalise the retirement age? (5) Arts 65/66/68 — lift a closed CC-removal
  list into the Constitution? (6) Art 67 — add ex-ante treaty review (`CONPOW_6` 30.4 %
  EUw, rising, zero removals) and/or dissent-opinion publication?

## 2026-06-01 — Pass-2 quantitative findings for local-government

Output: `research/topics/local-government-pass2.md` (CCP v5 + v6, N = 200 in-force
constitutions; same denominator as topics 01/03/04/05/06). Scope: Articles 70, 71,
72, 73 (Part X). **Dominant caveat: CCP v5 has no local-government module.** The whole
topic lives in one short *Federalism → General Structure* block (codebook pp. 97–98)
built to describe federal architecture, so only **two** decision-relevant facts are
coded — whether the constitution recognises a **local/municipal** tier (`federal_1`)
and an **intermediate/regional** tier (`federal_2`). Everything that makes Part X
load-bearing (elected councils, local competences, local taxes, own revenues, the
funded-mandate/connectivity rule, legality-only supervision, court protection,
ordinance power, boundary-change consent) is **uncoded**; the first-pass file remains
the governing evidence for Articles 71–73.

- **Outliers flagged: none.** No in-scope choice is <20 % EUw, and there is no
  contentious flip-flop (nothing adopted-then-repealed in ≥3 peer systems) anywhere on
  the topic's coded surface.
- **Article 70 (local self-government) is the most strongly supported provision in the
  topic — Mainstream.** Local-tier recognition (`federal_1`=1) is **100 % EUw** (all 26
  EU members; the 41 raw non-recognising systems are all outside the peer pool), net
  **+25** post-1990, with **zero peer within-system removals ever** (the sole
  within-current-system 1→0 is non-peer Rwanda@2005). Hungary already codes `1` (since
  1949).
- **Article 71's two-tier naming is a Defensible majority that *strengthens* the
  baseline.** True two-tier (`federal_1` & `federal_2`) is **53 % EUw** (14/26: AT, BE,
  BG, CZ, FI, FR, DE, GR, IT, NL, PT, SK, SI, ES), durable where adopted — zero peer
  within-system removals; the 3 all-time within-current-system 1→0 are non-peer
  Armenia@2005, Rwanda@2005, North Korea@1998. **Hungary codes `federal_2`=0**
  (unbroken since 1949; the county tier has never been a constitutionally-named unit),
  so Art 71 ("divided into municipalities and counties") moves HU 0→1, joining the
  majority. Preferred comparators Slovakia (Arts 64–65) and Slovenia code it explicitly.
- **The one genuine design question for the human reader (Art 71):** name the counties
  (Slovak model, `federal_2`=1, Art 71 as written) **vs.** constitutionalise only the
  municipality and leave the upper tier to a cardinal Act (Polish/Irish model,
  `federal_2`=0 — the "Belgian flexibility" of first-pass §6b). CCP's `federal_2`
  *undercounts* two-tier practice — de-facto two-tier Ireland (rank 1), Poland (14),
  Romania, Croatia all code 0 — which cuts in Art 71's favour, but the Polish path
  stays well-precedented.
- **Articles 72 and 73 are almost entirely uncoded.** The right to set local taxes, the
  open-competence clause, the **financial connectivity rule** (funded mandates;
  first-pass's *highest-yield* clause — FR 72-2, PL 167(4), EE 154(2)), and
  **legality-only supervision** (Greece Art 102) sit outside CCP's lens. The closest
  proxy — central review of subnational legislation (`fedrev`=1, 38 % EUw, HU=1) — does
  **not** capture the load-bearing legality-only limit. Both clauses remain
  first-pass-governed and are the topic's top abuse-resistance items.
- **Negative check confirms a correct silence.** Autonomous-indigenous-groups
  recognition (`federal_3`=1) is a 15 % EUw minority (BE, FI-Sámi, PT, SI); SKELETON has
  none and HU codes 0. An accession-of-territory clause (`access`=1) is a 6 % EUw rarity
  *contracting* among peers (France dropped its clause, within-system 1958→2000);
  SKELETON correctly contains none — a quiet positive given the irredentism flag in
  `hungarian-baseline.md` §1/§4.
- **Candidate additions: none clear the ≥66 %-EU coded bar** — the only ≥66 % EUw
  pattern is local-tier recognition (100 %), already in Art 70. Surfaced as
  *defer-to-human* (all CCP-invisible; several counter named post-2010 abuse patterns
  per first-pass §6d): (1) **boundary-change consent / local referendum** (EE 158,
  BG 136(3)), absent from Arts 70–73; (2) **anti-targeting** — single-municipality laws
  require local consent (Japan Art 95); (3) **subsidiarity** as the competence-assignment
  principle (Italy Art 118); (4) **Budapest special-status** clause (Budapest is named
  only in Art 6 symbols, with no Part X substance); (5) court protection + legal
  personality, local-ordinance power, and an explicit EU-citizen local franchise.
- **Open questions for human decision:** (1) Art 71 — name the county tier (Slovak) or
  leave it to a cardinal Act (Polish)? (2) Add the boundary-consent and Japan-Art-95
  anti-targeting clauses (no prevalence cell — the call rests on the qualitative
  record)? (3) Add subsidiarity (Art 70/72) and a Budapest special-status clause to
  Part X?

## 2026-06-01 — Pass-2 quantitative findings for elections-and-referenda

Source `research/topics/elections-and-referenda-pass2.md`. Universe N=200 in-force
(identical to topics 01/03/04/05/06/08). Scope: Articles **22, 38, 74, 75, 76, 77**.
CCP's **Elections** module (codebook pp. 99–110) + **First Chamber** electoral
variables (pp. 54–57) cover the *principles* well, but the abuse-resistance machinery
of Arts 75–77 (boundary-commission independence, electoral-law cycle lock, referendum
exclusions, turnout quorum, signature thresholds) is **uncoded** — first-pass file
governs there. Two coding nuances: `OVERSGHT` counts only a *dedicated* body (so PT
codes "Neither", GR codes "other"; only ES of the first-pass trio registers a
commission), and `REFEREN`/`INITIAT` split the referendum question — the popular
(voter-triggered) referendum is coded under `INITIAT`, not `REFEREN`.

- **Outliers flagged: none.** No in-scope choice is <20% EUw; no ≥3-system
  within-system flip-flop anywhere on the coded surface.
- **Mainstream (4 articles).** Universal suffrage (`VOTEUN` 76% EUw), secret ballot
  (`FREEELEC` 87%), direct election (`LHSELECT_3` 100%), four-year term (`LHTERM`=4
  69%), and the referendum mechanism (`REFEREN` 85%) are all ≥50% EUw, durable with
  **zero modern within-system peer removals**, and already Hungary's coding (`HU`=1 on
  each principle). Covers Arts 22, 38 (term/principles), 74, 76 (mechanism).
- **Article 75's constitutional electoral commission is the topic's closest-to-Outlier
  choice — a Defensible minority, flagged for the human reader.** `OVERSGHT`=1 is only
  **20% EUw** (AT, LT, MT, ES, SE); a **72%-EUw majority codes "Neither"**, and
  **Hungary itself codes `OVERSGHT`=4**, so Art 75 moves HU 4→1. It clears the
  Outlier bar only because it is **durable where adopted (zero within-system repeals
  ever, net +29 post-1990)** and is the explicit PLAN §7 / DECISIONS 2026-05-28 /
  first-pass §5a abuse-resistance fix. The EU precedent is thinner than the first-pass
  file implies (only Spain of PT/GR/ES registers).
- **Two further Defensible minorities.** (i) Art 38's electoral-formula delegation
  (`LHELSYS`=90, Hungary's code, the German "leave it to the cardinal Act" model; 63%
  EUw name a formula in the text, but **"mixed" in the text = 0% EUw**, so authorising
  mixed only in the cardinal Act is the right altitude). (ii) Art 77's citizens'
  initiative (`INITIAT` 46% EUw, spreading +21, agenda-setting AT/FI model) — **one
  modern within-system peer removal to note: Ukraine 1996→2004** (below the flip-flop
  threshold).
- **Correct omission confirmed by a live data signal:** compulsory voting (`COMPVOTE`
  15% EUw and **net −3 post-1990**, with a Chile 1980→2009 within-system repeal) is the
  only contracting provision in the topic; SKELETON does not adopt it (`HU`=2).
- **Candidate additions: one clears the ≥66%-EUw bar.** **Constitutional voting age of
  eighteen** (`VOTEMIN`=1, 73% EUw): Art 22 leaves age to "voting age … set by law" and
  Hungary's baseline codes `VOTEMIN`=4 (adult/majority). Pinning 18 passes the
  abuse-resistance test (removes franchise-age from simple-majority reach; first-pass
  §2b / Denmark Art 29(2)). *Defer to human.* Campaign-finance (`CAMPPUBF` 8%,
  `ELECTFIN` 12% EUw) stays below the bar — a principle clause is optional, not
  prevalence-driven.
- **Open questions for human decision:** (1) Art 75 — log the deliberate departure from
  the 72%-EUw "leave it to organic law" majority for the constitutional electoral
  commission? (2) Art 22 — constitutionalise "eighteen" (73% EUw) or keep "voting age"
  open? (3) Art 77 — record the Ukraine-2004 removal in the durability note? (4) optional
  campaign-finance principle clause?

## 2026-06-02 — Pass-2 quantitative findings for emergency-powers

Source `research/topics/emergency-powers-pass2.md`. Universe N=200 in-force
(identical to topics 01/03/04/05/06/08/09). Scope: Articles **87, 88, 89, 90**.
CCP's **Executive → Emergency** module (codebook pp. 49–52) + **War and Foreign
Policy** (pp. 114–115) + **Military** (pp. 152–153) cover the emergency *frame*
well, but the abuse-resistance *machinery* of Arts 89–90 (judicial review during
emergency, maximum duration, renewal caps, the supermajority and 15-day
confirmation thresholds, the non-derogable floor) is **uncoded** — first-pass file
governs there. Four coding caveats drive every reading: (1) `EMDECL` codes a
**single primary declarer**, flattening multi-tier systems — ES/GR/PT/PL/SI pair an
executive declarer with First-Chamber approval, so "legislature declares" is 7% EUw
but "legislature declares OR approves" is **60% EUw / 76% of regimes**; (2) Arts
89–90 safeguards are uncoded (EM-module v185/v188 absent in v5); (3) `EMOTHER_2`
(amendment-freeze) is an emergency-module checkbox that misses freezes placed in the
amendment article (so 15% EUw is a floor); (4) `EMCOND_*` counts trigger conditions,
not tiers — the 6→3 tier consolidation is not testable.

- **Outliers flagged: none.** No in-scope choice is an Outlier on the evidence; no
  ≥3-system within-system flip-flop anywhere on the coded surface.
- **Mainstream.** A coded emergency regime (`EM` 81% EUw — only IE/AT/SE/IT/BE lack
  one), rights-limitation (`EMRIGHTS` 69% EUw), the war trigger (`EMCOND_1` 57%),
  armed forces named (`MILITARY` 100%), and — **once the single-declarer flattening
  is corrected** — the National-Assembly-declares choice (legislative involvement
  **60% EUw / 76% of EU regimes**). All durable with **zero genuine within-system
  peer repeals** (`EM`, `EMRIGHTS`); Hungary already codes `HU`=1 on each.
- **Defensible minority bordering Mainstream: Article 88's no-dissolution rule**
  (`EMOTHER_1` 42% EUw / 52% among the 21 EU regimes; 11 adopters incl. DE/ES/PT/PL;
  net +15; `HU`=1). **Hostile-witness correction:** the raw counter flagged 5 modern
  peer removals, but **three reverted** (FR, MK, SI code 1 again today) → **one
  genuine peer repeal (Lithuania)**, well below the flip-flop bar.
- **SKELETON improves on the Hungarian baseline (Article 88).** Hungary still codes
  the open-ended `EMOTHER_3` ("all necessary measures", **0% EU**, 2 genuine peer
  repeals) and `EMOTHER_4` (HoS emergency decrees, **4% EU, net −2 contracting**, 2
  genuine peer repeals — the 2020 *veszélyhelyzet* decree power). Article 88's
  "necessary … as permitted by Article 24" formulation **removes both**; the EU pool
  has shed exactly these two powers. The baseline, not SKELETON, is the outlier here.
- **CCP-invisible but high-value (Articles 89, 90).** Constitutional Court review of
  emergency measures (Art 89) and duration/renewal/termination (Art 90) have **no
  CCP variable**; first-pass §1c/§1f governs (judicial review is *rare* in peer texts
  — a Hungarian draft writing it in is slightly ahead of the pool, per DECISIONS
  2026-05-18). Amendment-freeze (`EMOTHER_2`, Art 95) is 15% EUw but durable/spreading
  (net +15, one genuine peer repeal France); SKELETON already adds it, moving HU 0→1.
- **Candidate additions: none clear the ≥66%-EUw coded bar that SKELETON omits.** One
  marginal item: explicit **commander-in-chief designation** (`COMCHIEF` 76% EUw,
  `HU`=1) — Art 86 says "civilian command" but does not name the C-in-C. *Defer to
  human.*
- **Open questions for human decision:** (1) Article 87's **flat two-thirds
  declaration threshold** is *stricter* than any coded peer bar (Greece/Slovakia
  three-fifths, Spain absolute majority) and is uncoded — log the deliberate upward
  departure? (2) Name the **commander-in-chief** in Art 86/President-powers (76% EUw)
  or leave "civilian command" to the executive articles? (3) Record that the entire
  Article 89–90 abuse-resistance layer rests on the first-pass file, not prevalence,
  since CCP cannot see it?

## 2026-06-03 — Pass-2 quantitative findings for amendment-procedures

Source `research/topics/amendment-procedures-pass2.md`. Universe N=200 in-force
(identical to topics 01/03/04/05/06/08/09/10). Scope: Articles **95, 96** (Part
XVI). CCP's **Amending** module (codebook pp. 21–23) is short — six base variables
(`AMEND`, `UNAMEND`, `AMNDPROP_*`, `AMNDAPPR_*`, `AMNDAMAJ`, `AMNDAPCT`) — but the
coded surface covers the *frame* well and the durability axis is unusually clean.
Four coding caveats drive the reading: (1) `AMNDAPCT` is **double-gated**, so
Germany and Austria (both 2/3) code `=99` NA — the 2/3 rule is 50% EUw literal,
**~58% adjusted**; (2) `AMNDAPPR_8` (referendum) **undercounts conditional
referenda** — Spain codes 0 despite its Art 168 mandatory core-revision referendum,
so 51% EUw is a floor (≥55% with Spain); (3) the **temporal buffer (two
readings/60 days), turnout floor (1/3 electorate), and self-entrenchment are
uncoded**; (4) `UNAMEND` codes eternity-clause **existence only, not content**, and
excludes circumstantial/procedural entrenchment (hence 37% EUw vs the first-pass
"18/26 entrench something").

- **Outliers flagged: none.** No in-scope choice is <20% EUw or a ≥3-system
  flip-flop. Durability is the headline and it is **entirely positive: zero EU
  within-system repeals on every relied-upon variable.**
- **Mainstream (Article 95 spine).** A procedure (`AMEND` 100% EUw); the
  **two-thirds threshold** (`AMNDAPCT`=3 50% literal / ~58% adjusted — modal, stable
  where kept); member/First-Chamber **initiative** (`AMNDPROP_4` 70% EUw, +President
  28% / Government 26%); and a **referendum route** (`AMNDAPPR_8` 51%/≥55% EUw).
  Hungary already codes the 2/3 (stable since 1949) and the institutional initiative
  (`HU`=1); SKELETON keeps both.
- **The referendum is the fastest-spreading provision in the topic (`AMNDAPPR_8`
  net +33 post-1990, zero EU repeals) and Hungary is the outlier for lacking it
  entirely (`HU`=0).** SKELETON Art 95's *selective* referendum (mandatory only for
  Art 96 / Art 95 / Art 38 changes) is the Austria/Poland/Spain-Art-168 conditional
  model and moves HU `0 → 1`.
- **Article 96 eternity clause is a Defensible minority that is strongly durable.**
  `UNAMEND`=1 is **37% EUw** (10 EU: DE, LU, GR, PT, CZ, CY, RO, FR, IT, BE) but the
  **single most-added entrenchment device** (net +18 post-1990, **zero EU
  within-system repeals**; the one genuine peer repeal anywhere is non-EU South
  Korea). HU has **never** had one (`UNAMEND`=2 in both 1949 and 2011); Art 96 takes
  HU `2 → 1`. *Hostile-witness:* it IS a minority — 16/26 EU (incl. top-ranked IE,
  FI, SE, DK, NL, ES, PL) rely on procedural entrenchment alone — so the warrant is
  durability + abuse-resistance, not majority prevalence.
- **The load-bearing Article 95 layers are CCP-invisible.** The **temporal buffer**,
  the **one-third turnout floor**, and **self-entrenchment** have no CCP variable;
  the **content** of Art 96's core (dignity, rule of law, democratic/parliamentary
  character, CC jurisdiction) is uncoded (`UNAMEND` is existence-only). All rest on
  the first-pass file and PLAN §7 — exactly the "single most important fix" of
  hungarian-baseline §7.
- **Hostile-witness on the threshold:** `AMNDAPCT`=3 is the **only net-contracting
  cell** (−8 post-1990) — but **zero within-system peer repeals**; the decline is
  across-system threshold recoding (mirrors topic 10's `WAR_4` net −10), not any
  peer amending out of a 2/3 rule. No flip-flop.
- **Candidate additions: none clear the ≥66%-EUw coded bar that SKELETON omits.**
  Two below-bar items surfaced for the human: (1) **popular initiative**
  (`AMNDPROP_8` 18% EUw, spreading +18, `HU`=0) — first-pass Layer 6 recommended a
  Romanian/Swiss geographically-distributed route, abuse-resistance ambivalent;
  *defer to human*; (2) **EU-membership entrenchment** in Art 96 (0 peers; first-pass
  §5g recommended; "untested" bucket) — SKELETON omits it, matching the comparative
  default; *defer to human*.
- **Open questions for human decision:** (1) Art 95 — add a high-threshold
  popular-initiative limb (18% EUw, rising, first-pass-recommended) or keep
  institutional-only (82%-EUw majority + HU baseline)? (2) Art 96 — add EU membership
  to the eternity core (0 peers, untested, but the central rule-of-law anchor)?
  (3) Log that the 2/3 threshold's coded net −8 is recoding, not repeal, so it is not
  read as a declining provision? (4) Record that the temporal buffer, turnout floor,
  self-entrenchment, and eternity-core content are uncoded and rest on the first-pass
  file, not prevalence?

## 2026-06-03 — Pass-2 quantitative findings for eu-integration-and-international-law

Scope: Articles **44** (treaty ratification, Part V) and **91, 92, 93, 94** (Part XV).
Coded module: the CCP **International** block (codebook pp. 113–116) — `INTLAW`,
`CUSTLAW`, `CUSTLAW2`, `INTORGS`, `HEADFORN`, `TREAT`, `TREATINI_*`, `TREATAP_*`,
`TREATRVW`, `TREATST`. Same N = 200 in-force denominator as topics 01, 03–11.

- **Headline caveat: CCP v5 has NO EU variable and no transfer-of-powers-threshold
  variable.** The whole supranational question is coded by one generic binary
  `INTORGS` ("provisions concerning international organizations", 96% EUw). **Article
  93 — the only `length: long` article in scope and the substantive heart of the
  topic — is therefore CCP-invisible beyond "a supranational clause exists":** the
  two-thirds transfer, EU-law primacy/direct-effect, the cardinal-Act participation,
  and the (deliberately omitted) identity reservation all have no variable and rest on
  the first-pass file + DECISIONS 2026-05-18.

- **Outliers flagged: none.** No in-scope choice is <20% EUw in substance or a
  ≥3-system flip-flop. Durability is unusually clean: **zero EU within-system genuine
  repeals on every relied-upon variable except one** (see Netherlands below).

- **Mainstream (coded surface).** Art 44's three limbs: President *represents*
  (`HEADFORN`=1 **83% EUw**), President *concludes* (`TREATINI_1` **64% EUw**),
  Assembly *ratifies* (`TREATAP_4` **70% EUw**, any-legislative **88% EUw**) — Hungary
  already codes all three. Art 92 treaties *part of legal order* (`TREAT` **100%
  EUw**). Art 93/94 supranational clause (`INTORGS` **96% EUw**, sole EU non-adopter
  **Malta** — exactly first-pass §5's flag; the topic's most durable/fastest-spreading
  cell, net +22 post-1990, zero peer repeals).

- **Defensible minorities, durable + undercounted.** (1) Art 92 treaty *primacy over
  statute* (`TREATST`=1 **37% EUw literal**) — but **44% EUw code 98 (Not Specified)**
  incl. the strongest monist systems (NL Art 94, DE), so treaty-over-statute precedence
  is the modal *specified* rank and functionally far commoner than 37%; durable (net
  +2, zero EU repeals); HU already codes it. (2) Art 91 customary law *part of legal
  order* — existence `CUSTLAW`=1 **58% EUw** (Mainstream), but the directly-binding
  *rank* (`CUSTLAW2`∈{1,2}) is **31% EUw** and the "superior to statute" variant
  (=2) only **16% EUw** (DE, GR, SK, SI).

- **Hostile-witness items surfaced.** (a) The **only genuine EU within-system repeal
  in the topic**: the **Netherlands** moved treaty *initiation* off the head of state
  in 2002 (`TREATINI_1`, net −2 post-1990) — one system, « the 3-system bar, against
  Art 44's "President concludes". (b) **Hungary's 2011 text *downgraded* customary-law
  rank `CUSTLAW2` 2 → 1** (1989 had "superior to statute"; first-pass §4.4 calls the
  1989 wording "preferable"); SKELETON Art 91's "form part of the legal order" follows
  the milder 2011 line, **not** the first-pass §4.3.E recommendation to restore primacy.
  (c) `TREATAP_4` net −4 post-1990 is **bicameral checkbox recoding** (all 9 peers
  retain any-legislative approval), not abandonment — same artefact as topic 11's
  `AMNDAPCT`.

- **Candidate additions: none clear the ≥66%-EUw bar that SKELETON omits.** Two
  below-bar items for the human: (1) **pre-ratification treaty constitutionality
  review** (`TREATRVW`=1 **49% EUw**, near-even split; HU codes 98 on the treaty
  article though its CC holds the power under FL 24(2)(f); first-pass §4.3.F
  recommended the France-54/Spain-95/Romania-11(3) model) — *defer to human*, keep
  **prior** review distinct from the **posterior** identity review DECISIONS
  2026-05-18 rejected; (2) **restore customary-law primacy** in Art 91 (`CUSTLAW2`=2,
  16% EUw, first-pass §4.3.E recommended, HU's own 1989 rank) — *defer to human*.

- **Open questions for human decision:** (1) Add pre-ratification treaty review to
  Art 44/92, or record it as falling under the Constitutional Court's Art 68
  jurisdiction? (2) Should Art 91 restore the 1989 "superior to statute" rank for
  customary law (`CUSTLAW2`=2), or keep the milder 2011-style "part of the legal
  order" (`CUSTLAW2`=1)? (3) Log that Article 93's entire substance is CCP-invisible
  (no EU variable, no transfer threshold) so a future reader does not read CCP silence
  as weak support? (4) Record that treaty primacy (`TREATST`=1, 37% EUw) is
  undercounted — 44% EUw code 98 incl. NL/DE monist-by-other-route — so it is not read
  as a rare provision?

## 2026-06-03 — Pass-2 quantitative findings for public-finances-and-fiscal-rules

Scope: Articles **43** (Part V), **73** (Part X), **78, 79, 80, 81, 82** (Part XII).
Snapshot N=200 (same denominator as topics 01, 03–12 pass-2). Output:
`research/topics/public-finances-and-fiscal-rules-pass2.md`.

- **This is the most CCP-blind topic of the sixteen.** CCP v5 codes **no fiscal rule of
  any kind** — full-text search for *balanced budget / debt brake / debt ceiling / deficit
  / borrowing / fiscal rule* returns **zero** hits. There is also **no supreme-audit-office
  variable** and **no fiscal-council variable**. The codebook's "Debt" section (`DEBTORS`,
  v536) is a debtors'-prison rights provision, not fiscal — the "Criminal Procedures → Debt"
  entry-point hint is a red herring. So **Article 80 (Public debt) in full, the design of
  Article 82 (audit office), and the legality/sustainability principles of Article 78 are
  untestable on prevalence**; first-pass §3.3/§3.5 and DECISIONS govern.

- **Outliers flagged: none.** No in-scope coded choice is <20% EUw in substance or a
  ≥3-system flip-flop. The only genuine current peer repeals in the topic are two
  single-system Netherlands checkbox recodings (`SPECLEG_3` tax-bill process, `INVEXE`),
  neither touching a fiscal SKELETON choice.

- **Mainstream (coded).** Special **budget process** `SPECLEG_2`=1 **92% EUw** (any-fiscal
  **97% EUw**; only HR, IE diverge) — the topic's strongest result, backbone of Art 43/79,
  HU=1. **Central-bank clause** `BANK`=1 **50% EUw** (13/26) and the topic's **most durable
  provision** (net +52 post-1990, **zero peer removals ever**), HU=1, backed by DE 88.
  Parliamentary oversight/reporting `INTEXEC` **80% EUw** (Art 81/82 reporting limbs).

- **Defensible minorities, durable.** Organic-law/cardinal-Act device `SPECLEG_1`=1 **29%
  EUw** (Art 79/80 "cardinal Act" referrals), HU=1, net +26 zero removals. Ability-to-pay
  tax principle proxied by `TAXES`=1 **25% EUw** but **understated** — the variable codes
  only the *duty* form, not Art 78's legality/ability principle; **HU's `TAXES`=96 *is* the
  ability-to-pay framing, not an absence.**

- **SKELETON omission positively vindicated (hostile-witness, confirmatory).** `ECONPLAN`
  (national economic plans) is the **only net-negative cell** (−8 post-1990) — a fading
  planned-economy relic (only GR, PT, ES, 12% EUw). SKELETON has **no economic-plan clause**
  and HU=2; the data agrees with the omission. The **2011 Budget-Council binding veto**
  (first-pass §5 EU-wide outlier) is also **dropped** from SKELETON — sound, though CCP is
  blind to fiscal councils so it cannot corroborate.

- **Candidate additions: none clear the ≥66%-EUw bar that SKELETON omits.** No
  prevalence-driven must-add.

- **Open questions for human decision (none prevalence-driven; all from §5):** (1) Add a
  **funding-identification rule** (Italy 81 "any law with new expenditure shall identify its
  cover", first-pass §7(G)) to Art 78/79? — uncoded, low-risk, first-pass-endorsed. (2)
  Art 81 **explicit price-stability mandate** (CZ/PL, 8% EUw, first-pass §7(D)) vs the modal
  **mandate-in-law** (HU `BANKGOAL`=90; even DE codes 98)? (3) Art 82 **State Audit Office
  term: 12 years** (Austria Art 122, current draft) vs **9 years + judicial-independence
  analogue** (Romania 140 / Germany 114, first-pass §7(E) calls 12 "disproportionate")? (4)
  Add a short **advisory** fiscal-council clause (first-pass §7(C), explicitly not the
  rejected veto), or leave it to the Art 80 cardinal Act? (5) **Drafting reconciliation:**
  Articles 79–80 refer detail to "a cardinal Act", but the DECISIONS 2026-05-28 Art 42a
  **closed list of cardinal Acts does not include public finance** — reconcile whether this
  means a true two-thirds cardinal Act (needs an Art 42a entry) or an ordinary detailed Act.
  (6) Log that Art 80's entire substance, Art 82's design, and Art 78's principles are
  CCP-invisible so a future reader does not read CCP silence as weak support.

## 2026-06-04 — Pass-2 quantitative findings for ombudsman-and-oversight-bodies

Scope: Articles **12** (Part II), **23** (Part II), **41** (Part V), **75** (Part XI),
**81, 82** (Part XII), **83, 84, 85** (Part XIII), **89** (Part XIV). Snapshot N=200 (same
denominator as topics 01, 03–13 pass-2). Output:
`research/topics/ombudsman-and-oversight-bodies-pass2.md`. Numbers reproduced by re-running
`logs/pass2_14_prevalence.py` and `logs/pass2_14_durability.py`.

- **Well coded on existence, structurally blind on design.** CCP v5 has a dedicated
  Regulatory & Oversight Bodies module, so "is this body in the text?" is answerable; but it
  codes **no** appointment majority, term length, non-renewability, or removal rule. So the
  **12-year/two-thirds audit presidency (Art 82)**, the **six-year/two-thirds ombudsman
  (Art 83)**, and the **specialised-commissioner / media-authority composition (Arts 84–85)**
  are testable only at "a body of this kind exists." First-pass + DECISIONS govern those.

- **Outliers flagged: Article 85 (media-body limb) only.** `MEDCOM`=1 is **16% EUw** (GR, MT,
  PL, PT) — below the 20% bar — but durable where adopted (net +25, zero peer repeals).
  *Hostile-witness:* Hungary's `MEDCOM`=1 is the captured 2010 Media Council, and CCP cannot
  tell a captured body from a pluralism-protecting one. Flagged for human review, **not**
  recommended for removal. **No contentious flip-flop anywhere** in scope: the only genuine
  current peer repeal is one Netherlands `INVEXE` checkbox recoding (Art 41), below the ≥3 bar.

- **Mainstream + durable (coded backbones).** **Ombudsman** (Art 83) `OMBUDS`=1 **55% EUw**
  (a floor — FR/EE/DK run functional ombudsmen coded 2), net **+38** post-1990, **zero genuine
  peer repeals**, on the post-authoritarian-renewal adoption pattern Hungary's draft invokes.
  **Right of petition** (Art 23) `PETITION`=1 **79% EUw** (only FI/IE/MT/SE omit). **Central
  bank** (Art 81) `BANK`=1 **50% EUw**, durable (shared with topic 13). **Parliamentary
  investigation** (Art 41) `INVEXE`=1 **62% EUw**.

- **Two SKELETON omissions positively vindicated.** `HR`=1 (separate human-rights commission)
  at **0% EUw** — every EU peer folds the HR function into the ombudsman, so SKELETON's unified
  Commissioner (Art 83) + specialised commissioners (Art 84) is the EU-correct architecture; a
  free-standing HR commission would be the outlier. `CC`=1 (counter-corruption commission) at
  **0% EUw** — confirms omitting one and supports discarding the Sovereignty Protection Office
  (hungarian-baseline §6f).

- **Correction to topic 13 (public-finances pass-2 caveat 3).** That file reported an audit
  body in **0 of 26 EU** `EXINST1` texts. A broader read finds an audit/control body named in
  **8 of 26 EU** (Cyprus, Czech Republic, Estonia, Ireland, Latvia, Lithuania, Poland,
  Slovakia) — topic 13's regex matched only *audit/accounts/comptroller/…* and missed the
  "chamber of control / state controller / control office" phrasings. Existence is in fact
  universal (first-pass §3.5); the 12-year/two-thirds design stays uncoded. Greece is the
  **one** EU system whose `EXINST1` names a **data-protection authority**.

- **Candidate additions: none clear the ≥66%-EUw bar that SKELETON omits.** The only in-scope
  pattern above the bar is the right of petition (79% EUw), already in Art 23. No
  prevalence-driven must-add.

- **Open questions for human decision (all from §5/§6, none prevalence-driven):** (1) **Art 85
  media authority** — keep the thin enabling clause, or write an explicit anti-capture design
  (Portugal Art 39 co-option + South Africa §192 substantive pluralism mandate + staggered
  terms + supermajority)? The single highest-stakes design gap in the topic; CCP codes only
  existence and cannot adjudicate. (2) **Arts 12/84 data-protection authority** — name the
  DPA's independence explicitly (Greece model, hardening against a repeat of **C-288/12**) or
  leave it to Art 84's cardinal-Act commissioners? (3) **Art 82 audit term** — 12 years
  (Austria 122, current draft) vs 9 years + judicial-independence analogue (Romania / Germany
  114)? — the same open question topic 13 §5 flagged. (4) Add a **shared independence clause**
  (South Africa §181 style) governing Arts 82–85 at once? (5) **Drafting reconciliation:**
  Articles **84 and 85** both provide bodies "established by **cardinal Act**," but the
  DECISIONS 2026-05-28 **Art 42a closed list** does **not** include specialised commissioners
  or independent regulatory authorities — reconcile whether "cardinal Act" here means a true
  two-thirds cardinal Act (needs an Art 42a entry) or an ordinary detailed Act. Same tension
  topic 13 flagged for Arts 79–80. (6) Record the design / data-protection / emergency-oversight
  (Art 89) CCP blind spots so a future reader does not read CCP silence as weak support.

## 2026-06-04 — Pass-2 quantitative findings for transitional-provisions

Scope: Articles **97, 98, 99, 100** (Part XVII — Final and Transitional Provisions). Snapshot
N=200 (same denominator as topics 01, 03–14 pass-2). Output:
`research/topics/transitional-provisions-pass2.md`. Numbers reproduced by re-running
`logs/pass2_15_prevalence.py` and `logs/pass2_15_durability.py`.

- **The most design-blind topic in the set.** CCP v5 codes transitional provisions with
  **exactly one** binary variable, `v17 [TRANPROV]` ("contains transitional provisions?"
  1/2). There is **no** variable for entry-into-force mechanism, repeal of the predecessor,
  continuity of laws (Art 98), continuity of institutions (Art 99), staggered first
  appointments, an implementing deadline, a cardinal-law conformity review, or a sunset clause.
  **Every operative choice in Articles 97–100 is CCP-invisible;** first-pass §2/§5 governs all of
  it. *Caveat:* `TRANPROV` keys on a *dedicated bridging section*, not a bare entry+repeal core
  — Finland (§§130–131, entry into force + repeal only) codes `TRANPROV`=2, so the existence
  support attaches to SKELETON's whole Part XVII, secured by Arts 99–100.

- **Mainstream + function never abolished (the testable backbone).** `TRANPROV`=1 at **73% EUw**
  (19/26); Hungary's full post-1989 Central European peer group (Poland, Czech, Slovakia,
  Slovenia, Lithuania) all code 1 with an in-text chapter (Poland Arts 236–243, Art 100's
  primary source). The 7 EU `TRANPROV`=2 systems (Croatia, Estonia, Finland, France, Latvia,
  Malta, Netherlands) are the first-pass file's Type-D (separate implementation act) / Type-E
  (pruned) / Type-F (minimal) systems — they relocated or minimised the function, did not abolish
  it. Net **+11** post-1990; **no peer has ever dropped from "has a transitional regime" to
  "needs and has none."** Chronology base rate: the *situation* Arts 97–99 manage — replacing a
  predecessor — is near-universal (**24/26 EU**, 180/200 systems have a "New" event; 157 such
  events since 1990).

- **Outliers flagged: the `TRANPROV` flip-flop trigger (Art 100 / topic), resolved by
  interpretation.** `TRANPROV` is adopted-then-repealed in **4 EU living systems** (Netherlands,
  France, Croatia, Estonia) — which mechanically crosses STYLE.md's ≥3-system contentious-
  flip-flop bar (the `_TEMPLATE.md` §5 Outlier limb). **But every one is a pruning or a migration
  to a separate implementation act — the designed end-of-life of a transitional chapter, not a
  repudiation — and the migration target is exactly SKELETON Article 100's own separate-cardinal-
  Act vehicle.** So the trigger is partial precedent *for* the design, not against it. Surfaced
  per hostile-witness rule; **not** a recommendation to remove. No other in-scope Outlier.

- **Accretion quantified (supports a sunset clause).** Austria — the first-pass file's named
  cautionary tale — is empirically the most-amended EU constitution (**58 amendment events** on
  the current text; Germany 41, Sweden 38, Belgium 36), exactly where transitional chapters
  bloat. This is the affirmative empirical case for first-pass §5 roster item 9.

- **Candidate additions: none clear the ≥66%-EUw bar (the only coded pattern, `TRANPROV` 73%, is
  already covered by Part XVII).** No prevalence-driven must-add. Two **uncoded, first-pass-driven**
  adds surfaced: (a) a **cardinal-law conformity review** (first-pass §5.4 — the peer-set gap; the
  highest-value abuse-resistance add, no peer has Hungary's cardinal-law problem) and (b) a
  **sunset / anti-accretion review clause** (first-pass §5.9 — the one candidate with quantitative
  backing, Austria's 58 amendments).

- **Open questions for human decision (none prevalence-driven):** (1) **Flip-flop interpretation
  (Art 100)** — accept that the 4 EU `TRANPROV` repeals are designed obsolescence / migration to
  the separate-statute vehicle SKELETON itself uses, not a disqualifying flip-flop? (2) Add a
  **cardinal-law conformity-review** principle to the text, or leave it inside Art 100's cardinal
  Act? (3) Add a **sunset/anti-accretion clause** (Austria-58 evidence)? (4) **Judicial-retirement
  phase-in** (Greece Art 111; C-286/12) — add to Part VIII or the transitional chapter, or omit?
  (5) **Drafting reconciliation:** Article 100's "cardinal Act adopted with the **same majority
  required for the adoption of this Constitution**" is the **Art 95 amendment majority**, *not* the
  ordinary two-thirds **Art 42a** cardinal Act, and transitional measures are **not on Art 42a's
  closed list** — reconcile the terminology (sui generis constitution-level enactment vs Art 42a
  cardinal Act). **Same "cardinal Act" naming tension topics 13 (Arts 79–80) and 14 (Arts 84–85)
  flagged.** (6) Record that CCP silence on Arts 97–100 is the absence of a *variable*, not weak
  support — the first-pass §2 building blocks are near-universal.

## 2026-06-05 — Pass-2 quantitative findings for fundamental-rights-and-freedoms

Output: `research/topics/fundamental-rights-and-freedoms-pass2.md` (CCP v5 + v6,
N = 200 in-force constitutions). Scope: Articles **5, 6, 7, 8, 9, 10, 11, 12, 13,
14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 30, 31, 33, 34, 35, 84** (Part II).
Articles 18/19/30/31 defer to `social-and-economic-rights-pass2.md`, 22 to
`elections-and-referenda-pass2.md`, 84 to `ombudsman-and-oversight-bodies-pass2.md`.
(Session was interrupted several times by session limits; the output file landed in
commit `de9b9e2` but this HANDOFF entry and the per-topic commit were the unfinished
Steps 8–9, completed now. Raw rates and all Hungary codes re-verified against the CSV.)

- **The single most important finding is negative and structural.** CCP v5 codes
  **no variable** for the chapter's most load-bearing choices: **human dignity**
  (Art 7, the anchor), the **proportionality + essential-content limitation clause**
  (Art 24, first-pass's "single most durable rights-protection mechanism in the
  corpus"), **data protection** (Art 12), **journalistic-source protection and
  public-broadcasting independence** (Art 14), and **good administration** (Art 23).
  Their verdicts rest entirely on the first-pass qualitative record — which for
  dignity and proportionality is maximally strong, but is *not* a number.
- **Outliers flagged (prevalence only, all deliberate): three.** Art 8 grounds
  **sexual orientation (`EQUALGR_7` 8% EUw; only PT, SE)** and **age (`EQUALGR_8`
  8% EUw)** are <20%-EUw outliers, and **gender identity is not a CCP category at
  all**; Art 14's **"pluralism"/media-pluralism (`MEDMARK_3` 0% EUw)** wording is
  ahead of the coded field. Each is a first-pass-justified forward-signalling /
  abuse-resistance choice, not an error. **No in-scope choice is a durability
  outlier.**
- **Strongest positives.** The civil/political/religious/criminal-procedure rights
  are the **most within-system-durable provisions in the whole project**: across
  ~45 variables the within-current-system flip count is ~0 and **zero** EU
  within-system repeals were detected (§3a). Equality (`EQUAL` 100% EUw) is the most
  universal provision in the topic; habeas (`HABCORP` 92%), religion/assembly
  (`FREEREL`/`ASSEM` 92%), expression/association (`EXPRESS`/`ASSOC` 88%), privacy
  (`PRIVACY` 84%) are anchor-grade. **Death-penalty abolition (70% EUw vs 25% nEU),
  asylum (53% vs 20%), and the no-extradition-of-nationals limit (`EXCRIM` 61% vs
  20%) are distinctively EU.** `INFOACC` (access to government information) is the
  fastest-spreading provision in the topic (**+63 since 1990**).
- **Improves on Hungary's own 2011 baseline on four points.** HU codes `CAPPUN=96`
  (no clean death-penalty bar), `CENSOR=3` (no censorship prohibition), `WOLAW=2`
  (no nulla poena), `MIRANDA=2` (no right to silence); SKELETON Arts 9, 14, 20, 21
  supply all four at the EU-modal value. (All four HU codes re-verified.)
- **Candidate additions: none.** Every provision clearing the ≥66%-EUw bar is
  already placed in Part II. Two below-bar register notes: (a) **conscientious
  objection** (`NOMIL` 43% EUw, HU=1) is not named in Art 13's text; (b) **access
  to government information** (`INFOACC` 41% EUw, fastest-spreading) is implied by
  Arts 23+14 but never stated as a stand-alone right.
- **Hostile-witness flip-flop trigger:** `NATCIT` (naturalization, Arts 6/33) is the
  one in-scope variable mechanically crossing the ≥3-peer-system bar — but all three
  cases (**Netherlands 2002, Luxembourg 2008, Malta 2000**, within-system) are
  *reclassifications of how naturalization is referenced*, not removals of the route.
  Precedent about drafting register, not substance. Surfaced, not a recommendation.
- **Art 13 neutrality is a plurality, not a majority:** secular/no-establishment
  (`OFFREL`=3) 32% EUw and explicit separation (`SEPREL`) only 37% EUw; 5 EU states
  still code an official or specially-treated religion. Abuse-resistant and HU
  already codes secular, but not a supermajority EU position.
- **Coding gaps (untestable in CCP v5):** human dignity (7), proportionality +
  essential-content (24), data protection (12), source-protection &
  public-broadcasting independence (14), good administration (23), gender identity
  (8), sign-language recognition (5). First-pass file governs all of these.
- **Open questions for human decision:** (1) **Art 8 grounds** — keep sexual
  orientation and gender identity *explicit* despite 8%-EUw / uncoded prevalence, or
  move gender identity to a residual "other status"? (values + drafting call, not a
  prevalence one). (2) **Art 13** — name conscientious objection in the text
  (`NOMIL` 43% EUw, HU=1) or leave it to the limitation/cardinal-law layer? (3)
  **Art 14/23** — make access to government information an explicit stand-alone right
  (`INFOACC`, fastest-spreading) rather than an implication of petition + media? (4)
  **Arts 6/33** — record that the `NATCIT` flip-trigger is a reclassification and
  does not bear on the substantive choice.

## 2026-06-05 — Pass-2 quantitative findings for misc-provisions

*Full analysis: `research/topics/misc-provisions-pass2.md`. N = 200 in-force
snapshot; EUw = score-weighted EU-26 rate. Scope: the 10 SKELETON articles tagged
`misc-provisions` — 4, 6, 33, 34, 35, 36, 58, 64, 85, 86. Note: the first-pass file's
language / church–state / property / environment / parties / oaths clusters are
SKELETON-tagged to **other** topics (01, 02, 03) and are not re-checked here.*

- **The residual topic, with the most uneven CCP coverage in the set.** The 10
  articles draw on five different codebook modules (State Symbols p.20, Citizenship
  p.127, Military p.152, Media-regulator p.111, Duties p.118). Four articles are
  well-coded, three thinly (with *narrow* variables that under-measure them), one
  (legal profession, Art 64) **not coded at all**.
- **Eight of ten articles Mainstream or durable Defensible-minority, and Hungary
  already codes the protective value on every well-covered one.** Mainstream: flag
  (`FLAG` 69% EUw), capital (`CAPITAL` 57%), asylum (`ASYLUM` 53%), defence duty
  (`MILSERV` 69%), armed forces (`MILITARY` 100%), civilian command (`COMCHIEF`=1
  76%). Defensible-minority/durable: anthem (`ANTHEM` 41%), citizenship
  irrevocability (`CITREV_4` 22%), non-expulsion (`CITDEP`=2 23%), tax duty (`TAXES`
  25%). **State symbols are the most within-system-durable pattern in the topic —
  never repealed within a living system (§3a).**
- **Two articles flagged for human eyes (prevalence misleads):** (1) **Art 58 civil
  service** reads as a 19%-EUw "Outlier" *only* because the coded variable `CIVIL`
  captures the narrow merit-recruitment limb; the equal-access principle behind the
  article lives in the equality module, adopters are heavyweight (DE/ES/PT/SI/IT),
  and the trend is rising (+15 post-1990) — treated as Defensible-minority with the
  sub-20% surfaced. (2) **Art 85 independent regulators** — a constitutional **media
  regulator** is 16% EUw *and* is exactly Hungary's PLAN §7 capture vector (HU codes
  `MEDCOM`=1, the Media Council/NMHH, Art IX.3). SKELETON keeps the category but
  reframes it as permissive + independence-guaranteed. The decisive axis is
  abuse-resistance, not prevalence. **Escalated, not decided.**
- **Hostile-witness flip-flop trigger:** `NATCIT` (naturalization, Art 33) is the one
  in-scope variable crossing the ≥3-system bar — Netherlands (1814→2002), Luxembourg
  (1868→2008), Malta (1964→2000) — but all three are constitution→statute migrations
  matching SKELETON Art 33's own statute-reservation. Surfaced as interpretation, not
  a disqualifier. (Same trigger the topic-02 pass-2 noted.)
- **Two residues Hungary carries and SKELETON changes — both vindicated by the data:**
  `MEDCOM`=1 (media regulator, 16% EUw; reframed by Art 85) and **`BUILDSOC`=1**
  (build-society duty, Art O/XII.1 — a 7%-EUw post-socialist residue Hungary added in
  2011, which **SKELETON Art 36 correctly drops**). Convergence checks confirm two
  more correct omissions: right to bear arms (`ARMS` 0% EUw) and census (`CENSUS` 24%,
  statute-appropriate).
- **Candidate additions: no prevalence-driven must-add** (every ≥66%-EUw pattern —
  `MILITARY`, `COMCHIEF`, `FLAG`, `MILSERV` — is already covered). One small, safe
  affirmative gap: the **non-expulsion-of-citizens / right-of-return** limb
  (`CITDEP`=2, 23% EUw) that Hungary's current Art XIV.1 already states but SKELETON
  Art 33's summary omits — propose adding. One placement question: **conscientious
  objection** (`NOMIL` 43% EUw, HU=1, rising) — make explicit, likely in Part II
  rights rather than Art 86.
- **Coding gaps (untestable in CCP v5):** legal profession (Art 64 — *no variable at
  all*), foreigners' general rights (Art 34), loyalty/fidelity duty (Art 36), coat of
  arms and national holidays (Art 4), and the competition / e-comms / financial-
  supervision regulators (Art 85). First-pass file governs all of these.
- **Outliers flagged:** Art 85 (media-regulator limb, 16% EUw + abuse vector — for
  human review); Art 58 (19% EUw on the narrow variable — reclassified Defensible-
  minority). **No durability outlier.**
- **Drafting-reconciliation flag (same as topics 13/14/15):** Art 4 ("heraldic detail
  → cardinal Act") and Art 85 ("regulators by cardinal Act") invoke the cardinal-Act
  vehicle, but neither *state symbols* nor *independent regulators* is on Art 42a's
  closed list — reconcile via the consistency-pass / cross-reference-audit workflow.
- **Open questions for human decision:** (1) **Art 85** — should a media regulator be
  in the constitution at all given 16% EUw + the NMHH capture history, or only the
  generic independence guarantee? (2) **Art 33** — add the non-expulsion + right-of-
  return limb Hungary already codes (`CITDEP`=2)? (3) **Art 86/Part II** — name
  conscientious objection (`NOMIL` 43% EUw, HU=1), and where? (4) **Art 58** — record
  that the `CIVIL` 19%-EUw reading under-measures the equal-access principle.

## Next concrete action

Round-2 reconciliation (2026-06-08) has been applied to SKELETON, DECISIONS,
GLOSSARY, and CROSS-REFS, and the drafting prompts in `prompts/drafting/` have
been regenerated from the revised SKELETON.

The cross-reference audit ran on 2026-06-08
(`research/reviews/cross-refs-2026-06-08.md`) and is **clean** — 0 dangling, 0
inbound/outbound mismatches across 102 articles. It fixed 5 missing out-edges
(35→9, 42→77, 57→86/87, 74→22, 79→43) and regenerated every `cross_refs_in`;
`CROSS-REFS.md` and the drafting prompts were regenerated to match.

**The post-draft phase of RUNNER §§3–4 is complete** (2026-06-09): the master
document is assembled and script-generated; the full audit is clean on every
mechanical layer with 7 judgment findings surfaced; the seven-persona
adversarial review is done, with its findings consolidated into ten
convergent clusters (see the section above). Next actions, in order:

1. **Human triage of the adversarial findings** — walk the ten clusters (and
   the per-persona open-question lists) the way the 2026-06-09
   flag-resolution round walked the batch flags: accept / reject / defer
   each. Note the two items the human already deferred TO this review now
   return with persona verdicts: the Art 93 shielding clause (persona E:
   **not required** — primacy via 93(2) suffices; record the omission as
   deliberate) and the remaining Part XIV gaps (persona E presses the 87(4)
   machinery; the Joint Committee and criminal-liability clause drew no
   independent persona support beyond the first-pass file).
2. **Revision round** — apply accepted fixes (draft-v3 where text changes),
   SKELETON edits + prompt regeneration, re-run
   `scripts/check-cross-refs.py` and `scripts/assemble-constitution.py`,
   consistency log.
3. **Brief the transitional-Act checklist** (now: F7 single-community-law
   bridge; first NCJ composition; office-clock staggering; G4
   continuity-over-renewal record; F1-econ Stability-Act confirm-or-replace).
4. Then the **Hungarian translation phase** (PLAN §6) and the public website
   (`site/ARCHITECTURE.md`).

If revising the structure further: edit `research/SKELETON.md`, then re-run
`python scripts/generate-article-prompts.py` to regenerate the per-article
prompts.

---

## 2026-06-11 — Consolidation, register verification, public-layer refresh, history strip

**Owner session (regroup + execute).** The pre-adoption consolidation was
executed: 42a → 43, old 43–100 → 44–101 (`scripts/renumber-42a.py`; two
sequential-regex overlap defects — HU "42/A. cikk" and dash-range second
endpoints double-shifting — caught and corrected in-session); "cardinal
Act" received definitional pointers at its three pre-definition uses
(38, 40, 41 → 43, EN+HU, edges synced). Checker clean on all nine layers;
a one-off Hungarian prose↔frontmatter sweep returned zero mismatches.

**Register question settled and verified** (the owner corrected an
ambiguous session memory): pre-1989 socialist constitutional language is
a negative filter only — never a source. Marker sweeps clean in both
languages; the sovereignty formula's lineage (1789 Declaration Art. 3,
"la Nation" → "a nemzeté") recorded in DECISIONS with the Élysée
translation as witness.

**Public-facing layer:** README rewritten in a literary register under
the "a mi alkotmányunk" branding (MI/mi double reading); Hungarian Issue
Forms added (javaslat/eszrevetel/hiba + config, blank issues off);
CONTRIBUTING's stale `inspired_by` → `primary_sources`; STYLE-HU §8
added (kozerthetofogalmazas.hu sentence/word minimums — binding for
companion and site copy).

**Website phase opened:** `site/ARCHITECTURE.md` revised end to end
(Tekercs scroll-focus reader chosen over accordion/carousel — find-in-page
is sovereign; metadata rail from frontmatter; bilingual-drift CI guard;
normie-first participation; content-layer glob loaders instead of
symlinks) and `site/DESIGN-SYSTEM.md` established (paper/ink/deep-green
tokens with the political-colour rationale, Literata+Inter, motion
tokens with mandatory reduced-motion, component table, voice rules).
Modern-web-guidance plugin consulted for scroll-driven animations,
intrinsic-size transitions, and until-found hiding.

**Owner worksheets delivered outside the repo** (`private/`, gitignored):
ten domain candidates around `amialkotmanyunk.hu`, and a full Qubit
launch-post draft (hook: the method's novelty; Shirky's TED "git for
laws" lineage; "nézd meg, mit írt nekünk a gép — írd meg jobban").

**History strip executed** at session end (`strip-history.sh` after a
`git bundle` backup): restricted CSVs/PDFs out of all history, origin
re-added, force-pushed; merged `translation` branch deleted locally and
on the remote. All commit hashes changed; dated notes that quote old
hashes describe pre-strip history.


## Archived on 2026-09-15: July handoff

# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Website: LIVE at https://amialkotmanyunk.hu/ (Cloudflare Pages,
   deployed by owner; verified 2026-07-10, 110 pages).** Everything
   from the 2026-07-04 feature-complete list shipped, plus the
   2026-07-10 rounds: **agent readiness** (build-generated
   `/sitemap.xml` + `robots.txt`, RFC 8288 `Link` headers on `/`, real
   404 page — Pages had been soft-200ing every missing URL) and the
   **owner-feedback UX/copy round** (landing "Olvass tovább: 1. cikk →"
   continuation, header language control navigates to the mirror on
   non-unit pages, "Mi ez?" hairline, plain-words footer + licence
   line, /kereses trimmed, EN↔HU sync guidance, "műhely" removed).
   Live CWV (mobile, Slow-4G, 4× CPU): landing LCP 768 ms, reader
   800 ms, CLS 0. **REMAINING:** dashboard half of agent readiness
   (Markdown for Agents needs Pro/Business; DNS-AID records + DNSSEC —
   both documented in site/README §Deploying), Lighthouse re-run on
   the deployed site, native-speaker pass over site copy. A JS-driven
   **"Tekercs II"** scroll prototype is kept on the side for possible
   later use.
2. **hu-final pass with a native legal proofreader** — unblocked (the
   consolidation it waited for is done); the owner schedules it. After
   it: re-run adversarial T-10 if translation-driven changes
   accumulated.
3. **Qubit launch post** — a full Hungarian draft sits in the owner's
   private worksheet (numbers to refresh at publication). Publication
   order: site live → repo public → post.

## Status (2026-07-10)

**Site is LIVE at https://amialkotmanyunk.hu/** (owner bound the domain
and created the Pages project; Cloudflare Web Analytics beacon active,
zone-level bot-challenge JS injected, robots.txt fronted by Cloudflare's
managed Content Signals block). Two commits this session:

1. **Agent readiness (`d09a4ae`)** — Cloudflare's four asks triaged: two
   were repo work, shipped: `/sitemap.xml` generated at build time from
   the built routes (`site/src/lib/sitemap.mjs` — drift impossible),
   referenced from a new `public/robots.txt`; RFC 8288 `Link` headers on
   `/` (`describedby` → /modszertan/, `search` → /kereses/; deliberately
   no api-catalog — there is no API). Discovered en route: with no 404
   page, Pages SPA-fallback served the homepage HTTP 200 for every
   missing URL (why the checker said "sitemap.xml not found" despite a
   200) — `404.astro` added. The other two asks are dashboard/DNS-side,
   documented in site/README §Deploying: Markdown for Agents (AI Crawl
   Control toggle, Pro/Business plan) and DNS-AID (HTTPS/SVCB record +
   DNSSEC).
2. **Owner feedback round (`6d8f3a5`)** — live QA in Chrome + Safari
   (desktop and 390 px mobile) showed the shipped JS working everywhere
   ("Mind angolul" toggles, TOC drawer opens, all 102 units in DOM);
   the reported dead spots were landing design gaps, fixed at the
   design level: header language control now a real link to the mirror
   on non-unit pages (new `langUnits` Base prop; also works no-JS);
   Preamble hero ends in a continue link; "Mi ez?" opens with a
   hairline (DESIGN-SYSTEM §6 amended); footer rewritten (honesty line:
   first public draft by Claude Code, text evolves with proposals,
   changes public on GitHub; licence line as a plain sentence);
   /kereses trimmed to the box; "Két nyelv, egy szöveg" sync guidance
   on /reszvetel + CONTRIBUTING (needs-sync CI label named); "műhely"
   phrasing removed site-wide; display line no longer hyphenates
   "Magyaror-szág". Live CWV traces (mobile Slow-4G, 4× CPU): landing
   LCP 768 ms, full reader 800 ms, CLS 0.00, third-party cost 12 ms —
   no optimization needed.

**Later same day (owner remote round, `d27ad60`):** three design notes
acted on. (1) "Keresés" sized differently from its sibling buttons —
reproduced in Chrome and root-caused as TWO stacked `<a>`-vs-`<button>`
inheritance asymmetries: `font-size-adjust: from-font` inherits into
links but never into form buttons (sans UI chrome now opts out), and
`.btn` had no `line-height` (links inherited the body's 1.6, buttons
kept UA `normal`); both controls now measure identically. (2) Spine
column widens fluidly (clamp 15→19rem with viewport) and spine links
wrap `text-wrap: pretty` — long Hungarian titles stay unhyphenated
without one-word lines. (3) The landing continue control restyled to
pager grammar (muted sans, inline-end, no box) and **←/→ keyboard
paging** added: full reader steps between units (scrollIntoView +
replaceState), single pages follow the pager (`rel=prev/next`); typing,
modifiers, and inputs never intercepted. DESIGN-SYSTEM §3/§5/§6
amended. Verified in Chrome preview (keys step preambulum→1→2→back;
slug page → next page).

## Status (2026-07-03)

**Site page work completed** (resumed after a session crash; nothing was
lost — the scaffold commit had landed). In-Safari QA via the newly added
Safari MCP (Safari Technology Preview) found and fixed: `:global()`
selectors dead in a plain stylesheet (hero sizes + hanging clause
indents never applied), a ~4300 px first-paint layout shift from the
JS-hidden mobile spine (now CSS-first via an inline `html.js` class),
and a wrong GitHub URL on the landing CTA (repo coordinates centralised
in `src/lib/site.ts`). Then: self-hosted variable fonts (latin +
latin-ext slices; ő ű Ő Ű presence verified with fontTools per
ARCHITECTURE §8; ~400 KB total — §9 budget deviation logged in
site/README), `/kozerthetoen` (renders `kozertheto-kiadas.md` in place),
`/modszertan` (weights, CCP/Constitute attribution, adversarial process,
archaeogenetics note, AI honesty; 22/234 numbers re-verified against
SOURCES.md), `/reszvetel` (three issue forms deep-linked, web-edit
second, house rules), `/en/` + `/en/constitution` (EN-primary reader,
localized chrome, hreflang both ways). Apparatus upgrades: colophon
country codes link to HTTP-verified Constitute pages (HU deliberately
unlinked — the cited baseline is 1949/1989, not the 2011 law), ref chips
on single pages go to sibling pages, single pages carry the pre-filled
"Javaslat ehhez a cikkhez" button. Cutting-edge layer, all verified in
STP: cross-document view transitions (600 ms fade, reduced-motion
gated), `content-visibility: auto` on below-fold reader units (anchor
jumps verified), Hungarian hyphenation, `remark-hu-typography` NBSP
joins ("37. cikk" never breaks), `aria-current="location"` scroll-spy,
theme-color pair, canonical + og:url/locale, apple-touch-icon.
**Gotcha recorded:** the content layer caches rendered entries in
`site/.astro/` by content digest — remark-plugin edits need that
directory deleted. Dark mode verified by token injection (AppleScript
appearance control was blocked). Build green: 108 pages.

## Status (2026-07-02)

**Resumed after the June 12 outage.** Confirmed the 2026-06-11
consolidation + history strip are complete (not re-run). This session:
(1) two reader prototypes shipped as Artifacts for the A/B pick above;
(2) **archaeogenetics decision** — the nine `research/hungen/` papers
stay in the apparatus (`/modszertan`, Qubit), add no origin claim to the
binding text; catalogue in `research/topics/preamble-archaeogenetics.md`,
logged in DECISIONS 2026-07-02, fulfilling PLAN §4a; (3) `research/hungen/`
added to `.gitignore` (copyrighted PDFs — **commit before going public**);
(4) README lightly lifted (owner chose plain-over-literary); (5) the
"socialist echo" memory was already correct (negative filter only) — no
change. Owner steer captured via interview: reading model = compare both;
README = keep plain; origins = methodology note only.

**Later same day (after owner picked Kódex):** built the Astro scaffold
(above); refreshed the private Qubit draft (accurate numbers 22
sources / 234 citations / 50 weighted, plus the archaeogenetics beat);
committed the changeset. **Frontmatter YAML fix:** 6 lines across
`articles/` + `translation/` (01, 24, 66) had unquoted scalars with an
embedded `": "` that the repo's regex tolerated but Astro's `js-yaml`
rejects — now quoted; `check-cross-refs.py` still clean. **Tooling
found but not active here:** the Safari MCP is configured in
`~/.claude.json` only for the `scicongress` project and `$HOME`, not
this repo (hence absent this session — add it to this project to use
in-Safari QA). The `/design-system` `/design-critique` `/design-handoff`
plugin is **not** installed in any registered marketplace; only
`frontend-design` exists (used).

## Status (2026-06-11)

**Pre-adoption consolidation EXECUTED.** 42a → 43; old 43–100 → 44–101;
102 units = Preamble + Articles 1–101, contiguous; "cardinal Act" now
carries definitional pointers at its three pre-definition uses
(38, 40, 41 → 43). Both language layers, all scaffolding, prompts,
SOURCES, and both master documents migrated/regenerated;
`check-cross-refs.py` clean (9 layers); a one-off HU prose↔frontmatter
sweep returned 0 mismatches. Mapping recorded in
`scripts/renumber-42a.py` + DECISIONS 2026-06-11. Historical research
files keep their period numbering by design.

**Git history STRIPPED 2026-06-11** (`strip-history.sh` — restricted
CSVs/PDFs removed from all history; every commit hash changed; the
pre-strip bundle lives outside the repo). Old hashes quoted in dated
notes refer to pre-strip history. Remote `translation` branch deleted
(merged in PR #21). The repo is ready to go public once the site is up;
for absolute certainty about cached objects on GitHub, recreating the
repository fresh (or a GitHub Support GC request) remains an option.

**Register verification (owner round):** pre-1989 socialist
constitutional language confirmed absent from both layers (marker
sweep; DECISIONS 2026-06-11); it is a negative filter only. The
sovereignty formula's 1789-Declaration lineage ("la Nation" →
"a nemzeté") is recorded in DECISIONS.

**Public-facing layer refreshed (2026-06-11):** README rewritten
(literary register, "a mi alkotmányunk" branding, MI/mi wordmark
concept); Hungarian GitHub Issue Forms added
(`.github/ISSUE_TEMPLATE/` — javaslat/eszrevetel/hiba, blank issues
off); STYLE-HU gained §8 (plain-language minimums from
kozerthetofogalmazas.hu — binding for all companion/site copy);
CONTRIBUTING field-name fix (`primary_sources`).

**The English draft and the Hungarian layer remain complete and
stable** (draft-v1…v4 / hu-v2; the consolidation was mechanical plus
the three logged pointer insertions). Verification state as of
2026-06-10 otherwise unchanged.

## Standing briefs

- **Transitional constitutional Act checklist (six items)** — DECISIONS
  2026-06-10 (single-community bridge; first NCJ composition;
  office-clock staggering; continuity-over-renewal record; fiscal-rule
  and states-of-exception cardinal Acts in force at entry).
- **Adversarial round 2 queue** — T-10 (Speaker dual-hat in 88(4) when
  acting as President); re-test after the hu-final pass if it changes
  text.
- **Known deliberate minorities** — indirect presidential election
  (48), constitutional electoral commission (76), eternity clause
  (97), cardinal closed list (43): logged in DECISIONS 2026-06-08
  under the period numbering; do not re-litigate without new evidence.

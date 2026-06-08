# Scaffolding Reconciliation Review — Round 2 (post pass-2)

*Reviewer pass over the scaffolding files (STYLE, SKELETON, GLOSSARY, DECISIONS,
CROSS-REFS, HANDOFF) against the **second-pass quantitative research** — the 16
`research/topics/*-pass2.md` files that test every SKELETON design choice against
all ~200 in-force constitutions in CCP v5/v6 — and against PLAN.md,
country-weights.md, hungarian-baseline.md, and the first-pass topic files.*

*This file proposes edits; it does not apply them. Each finding is tagged
**[CRITICAL]**, **[SUBSTANTIVE]**, **[LOG-ONLY]**, **[SPECIFY-AT-DRAFTING]**,
**[TERMINOLOGY]**, or **[HOUSEKEEPING]**. Awaiting drafter sign-off before any
scaffolding file is touched.*

*Companion to the first review, `research/reviews/scaffolding-reconciliation.md`
(2026-05-28). That round fixed internal inconsistencies in freshly-built
scaffolding. This round asks a different question: **does the scaffolding survive
the universe-wide quantitative test?** Mostly it does — see §0.*

---

## 0. Summary of findings

### Headline: the SKELETON passes the universe-wide test.

Across all 16 pass-2 sessions, **zero in-scope SKELETON design choices were flagged
as durability outliers** (no provision the draft adopts has been adopted-then-repealed
in ≥3 peer systems), and **almost every choice is Mainstream or Defensible-minority
in the weighted-EU pool**. Pass-2 repeatedly *vindicated* the draft's deliberate
omissions (presidential decree power, national economic plans, the 2011
build-society duty, right to bear arms, a counter-corruption commission, a separate
human-rights commission, compulsory voting, an accession-of-territory clause) and
*corroborated* its anti-abuse moves (limited parliamentary immunity, the
constructive no-confidence vote, the judicial council, removal of open-ended
emergency powers). The reconciliation work below is therefore mostly **logging
deliberate minority choices** and **resolving one genuine internal contradiction**,
not repairing design errors.

| Category | Count |
|---|---|
| **[CRITICAL]** structural contradiction (cardinal-Act closed list) | 1 |
| **[SUBSTANTIVE]** decision/skeleton vs comparative research or baseline | 4 |
| **[LOG-ONLY]** deliberate minority/trend-bucking choices to record in DECISIONS | 6 |
| **[SPECIFY-AT-DRAFTING]** uncoded load-bearing safeguards to pin down | 3 |
| **[TERMINOLOGY]** glossary / naming | 3 |
| **[HOUSEKEEPING]** stale references, drift | 4 |
| Items checked and found consistent (for the record) | §I |

The single most consequential finding is **A1** (the cardinal-Act / Article 42a
closed-list contradiction), independently surfaced by four separate pass-2 sessions
(topics 13, 14, 15, 16). The most decision-relevant substantive finding is **B1**
(Article 63 prosecutor election contradicts hungarian-baseline §5b). The single
strongest "consider adding" is **D1** (constitutional voting age of eighteen, the
only candidate addition clearing the ≥66%-EU-weighted bar in the entire pass-2
corpus).

---

## A. The one structural contradiction

### A1. **[CRITICAL]** The Article 42a "closed list" of cardinal Acts is contradicted by seven other articles that designate their own subjects as cardinal — surfaced independently by pass-2 topics 13, 14, 15, and 16.

**The problem.** Article 42a states that cardinal Acts "shall govern **only** the
matters expressly reserved to them by this Constitution," then enumerates six:
electoral system (38), committees of inquiry (41), Constitutional Court procedure
(68), National Election Commission (75), states of exception (87–90), EU
participation (93). It closes with the catch-all "**and such other matters as this
Constitution expressly designates**" and the lock "No subject may be made the object
of a cardinal Act by ordinary law."

But a `grep` of SKELETON for "cardinal Act" finds **seven further articles** that
designate their own subject as cardinal, none of them on the enumerated list:

| Article | Cardinal-Act referral | On the 42a list? |
|---|---|:--:|
| **4** | "Heraldic and technical detail is set out in a cardinal Act." | ✗ |
| **47** | "the text of the oath is set out in a cardinal Act." | ✗ |
| **53** | the 60-day government-formation window "may be refined in a cardinal Act." | ✗ |
| **79** | "Detailed [budget] rules are set out in a cardinal Act." | ✗ |
| **80** | public-debt "exceptions … are set out in a cardinal Act and require a qualified majority." | ✗ |
| **84** | "Specialized commissioners may be established by cardinal Act." | ✗ |
| **85** | "Independent regulatory authorities may be established by cardinal Act." | ✗ |

(Articles 38, 41, 68, 75, 87–90, 93 also say "cardinal Act" and *are* on the list —
those are consistent. Article 100 is a separate case; see F2.)

**Why it matters.** The catch-all "such other matters as this Constitution expressly
designates" technically absorbs all seven — so there is no strict *logical*
contradiction. But it means the "closed list" **is not closed**: any article can
enlarge the cardinal-Act domain simply by saying "cardinal Act." That defeats the
entire abuse-resistance purpose for which Article 42a exists — the closed list was
the 2026-05-28 reconciliation's answer to the 2010–2024 pattern of entrenching
ordinary policy behind a two-thirds lock (hungarian-baseline §6f, PLAN §7, DECISIONS
2026-05-28). The GLOSSARY reinforces the closed reading ("cardinal Act … governing
matters reserved by this Constitution"), so the glossary is implicated too (see F1).

**This is a genuine design choice for the human, not a mechanical fix.** Three coherent
resolutions:

- **Option (a) — Truly closed list (tightest; best abuse-resistance).** Delete the
  catch-all "and such other matters …". Then audit the seven stray articles and for
  each, decide: *promote* to the enumerated list (if the subject genuinely warrants a
  two-thirds lock — plausibly states-of-exception-adjacent items, the electoral
  commission family) or *downgrade* "cardinal Act" → "Act" (ordinary law) in the
  article text. On the merits, several of the seven look like ordinary-law material:
  heraldic detail (Art 4), the oath text (Art 47), the formation-window refinement
  (Art 53), budget mechanics (Art 79). The specialised commissioners (Art 84),
  regulators (Art 85), and the public-debt brake (Art 80) are more plausibly
  two-thirds matters and would be *added* to the list.

- **Option (b) — Explicitly open list (honest about the catch-all).** Keep the
  catch-all but rename the device: it is not a "closed list," it is a "list plus
  express-designation rule." Update Article 42a's framing, the GLOSSARY definition,
  and the DECISIONS 2026-05-28 entry to stop calling it closed. Weaker
  abuse-resistance; contradicts the stated rationale; **not recommended**, but
  internally consistent.

- **Option (c) — Hybrid.** Enumerate every cardinal subject (promote the genuine
  two-thirds matters from the seven), keep a *narrow* catch-all limited to
  states-of-exception-adjacent measures, and downgrade the rest to ordinary law.

**Recommended:** Option (a) or (c). Either way, the deliverable is a single
authoritative cardinal-Act inventory that the article texts and Article 42a agree on.
**This should be settled before any of Articles 4, 42a, 47, 53, 79, 80, 84, 85, 100
is drafted**, because the drafting prompts for those articles will otherwise bake in
the contradiction.

*Evidence:* HANDOFF 2026-06-03 (public-finances, "Drafting reconciliation" item 5),
2026-06-04 (ombudsman, item 5), 2026-06-04 (transitional, item 5), 2026-06-05 (misc,
"Drafting-reconciliation flag"); SKELETON lines 151, 1236, 1386, 2033, 2056, 2156,
2180 vs the Art 42a list at 1100–1106.

---

## B. Decisions / SKELETON choices in tension with comparative research or the Hungarian baseline

### B1. **[SUBSTANTIVE]** Article 63 retains the two-thirds-NA-elected, fourth-branch prosecutor that hungarian-baseline §5b expressly says to *rewrite* — and pass-2 confirms it is an 11% EU-weighted minority.

- `hungarian-baseline.md` §5b (line 178): the *Legfőbb Ügyészség* "was designed as an
  independent fourth branch reporting to parliament — distinctive in Europe, and
  **vulnerable to political capture through 2/3 appointment.**" The remedy table
  (line 196): "Independent prosecution | **rewrite** | Move to a European norm:
  judicial or executive-branch accountability with a hard independence guarantee,
  rather than a fourth branch susceptible to 2/3 capture."
- `the-judiciary-and-constitutional-court-pass2.md` §4 (Art 63 row): "**Mainstream on
  existence; minority + against-baseline on NA-election** (flag)"; §2e:
  legislature-involved prosecutor selection is **11.3% EUw** (3 of 26 EU).
- But `DECISIONS.md` (2026-05-18, "Two-thirds qualified majorities for key offices")
  *endorses* the 2/3 election of the Prosecutor General, and `SKELETON.md` Art 63
  keeps it: "The Prosecutor General is elected by the National Assembly by a
  two-thirds majority for a non-renewable term of nine years."

**The tension is real and three-way:** DECISIONS endorses, the baseline says rewrite,
the universe-wide data says minority. SKELETON did move the office *into* Part VIII
(The Judiciary), which is a partial follow of the baseline's "judicial … accountability"
steer; but it kept the 2/3 parliamentary election the baseline names as the capture
vector. The 2/3 + non-renewable-9-year design *is* an independence guarantee, and the
DECISIONS rationale (forcing cross-party consensus) is coherent — but it is exactly
the design the baseline flagged, and only Bulgaria/Slovakia/(one other) in the EU
elect the prosecutor via the legislature.

**Proposed:** put this to an explicit human decision and record the resolution in
DECISIONS, whichever way it goes. Options: (i) keep 2/3-NA election but add a
judicial-council nomination gate (so parliament chooses from a judicially-vetted
slate); (ii) relocate appointment to the National Council of the Judiciary (Art 62)
with parliamentary confirmation; (iii) keep as drafted and record an explicit
rebuttal of baseline §5b in DECISIONS. The current state — DECISIONS endorsing what
the baseline says to rewrite, with no note acknowledging the conflict — should not
persist.

### B2. **[SUBSTANTIVE]** Article 91 adopts the milder 2011 customary-law rank ("part of the legal order") instead of the 1989 "superior to statute" rank that the first-pass file recommends restoring.

- `eu-integration-and-international-law-pass2.md` / HANDOFF 2026-06-03: "Hungary's 2011
  text *downgraded* customary-law rank `CUSTLAW2` 2 → 1 (1989 had 'superior to
  statute'; first-pass §4.4 calls the 1989 wording 'preferable'); SKELETON Art 91's
  'form part of the legal order' follows the milder 2011 line, **not** the first-pass
  §4.3.E recommendation to restore primacy." The "superior to statute" rank is 16%
  EUw (DE, GR, SK, SI) — a minority, but the first-pass-preferred and Hungary's own
  pre-2011 position.

**Proposed:** human decision — restore the 1989 "superior to statute" rank in Art 91
(`CUSTLAW2`=2, aligning with DE/GR/SK/SI and Hungary's own better tradition), or keep
the milder 2011-style rank and record in DECISIONS that the milder formulation was a
deliberate choice over the first-pass recommendation. Either is defensible; the
current silent divergence from the first-pass recommendation is the thing to fix.

### B3. **[SUBSTANTIVE]** The "individual rights + obligations" register decision (2026-05-18) is in mild tension with the highest-quality welfare comparators, which use the *state-duty* register for several social rights — pass-2 topic 03.

- HANDOFF 2026-05-30 (social-and-economic-rights): "the strongest welfare states
  (Finland's 1999 Constitution — the first-pass #1 model) code health, remuneration,
  and compulsory education as **state duties, not subjective rights**, in mild tension
  with the 2026-05-18 'individual rights + obligations' decision." Also: Hungary's
  2011 text **dropped** the explicit just-remuneration right the 1949 text had (Art
  27); CCP's subjective-right coding systematically *understates* prevalence for
  duty-framed provisions.

**Proposed:** this is a register/drafting-philosophy question best resolved per-article
during Part III drafting, not a blocking scaffolding fix. Add a one-line note to
DECISIONS acknowledging that for specific social rights (health, fair remuneration,
compulsory education) the drafter may pitch a *state-duty* limb rather than a purely
subjective right where the Finnish/German model is stronger, without reopening the
general 2026-05-18 decision. Flag Art 27's lost just-remuneration right for explicit
attention when Art 27 is drafted.

### B4. **[SUBSTANTIVE]** Article 66's 12-year Constitutional Court term is near-unique (5% EUw); the EU norm is 9 years — and the load-bearing 2/3 election + staggering are uncoded, with pure single-chamber 2/3 election flagged as the 2010–14 failure mode.

- `the-judiciary…-pass2.md` §2c / HANDOFF 2026-06-01: among 20 EU CC-states only
  Slovakia codes a 12-year term (`CONTERM`=12, **5.4% EUw**); the EU norm is **9
  years** (9 states, 43.3% EUw). The 12-year term is a 2011 HU innovation kept as the
  "shell." Defensible (non-renewable + staggered, and Germany's 12-year term lives in
  the BVerfGG so DE codes `CONTERM`=0) but counter-norm. Separately: legislature-only
  selection is the EU majority (56.3% EUw) so the *mechanism* is mainstream, **but
  first-pass §3c warns a pure single-chamber 2/3 election is the 2010–14 capture
  failure mode**, and the 2/3 threshold + staggering are *uncoded* (CCP cannot verify
  the safeguards).

This straddles B (the 12-year term is a substantive minority choice worth a human
decision) and E (the election gate is an uncoded safeguard to pin down). **Proposed:**
(i) human decision on 12-year vs the 9-year EU norm with 1/3 rotation; (ii) regardless,
when drafting Arts 65/66, add a judicial/expert nomination gate or tri-thirds element
rather than a bare single-chamber 2/3 vote (first-pass §3c preferred, 18.5% EUw) — see
E2.

---

## C. Deliberate minority / trend-bucking choices to LOG in DECISIONS

These are **defensible and pass-2 did not recommend changing them** — but each is a
minority or trend-bucking choice that a future reader (or adversarial reviewer) will
otherwise mistake for an oversight. Recording each in DECISIONS, with the pass-2
prevalence cell and the rationale, pre-empts that. **No SKELETON edit proposed for
any C-item;** these are DECISIONS additions only.

### C1. **[LOG-ONLY]** Article 47 — indirect presidential election (35% EUw among EU republics; the post-1990 current runs to *direct* election). Flagged by **two** sessions (topics 04 and 06).

Indirect election is the minority among the 20 EU republics (direct is 65%), and 9
peers moved *to* direct election post-1990 versus 2 to indirect. **The CCP figure
padding the "indirect" count (Czech Republic) is stale — Czechia switched to direct in
2013.** Still defensible: every *ceremonial-president* EU republic (DE, IT, GR, EE, LV,
MT) keeps indirect election and none reversed, and DECISIONS 2026-05-18 gives the
rival-democratic-mandate rationale. **Proposed DECISIONS entry:** record that indirect
election is a deliberate counter-current choice, justified by the ceremonial-president
cluster and the rival-mandate concern, not an oversight; note the Czech datum is stale.

### C2. **[LOG-ONLY]** Article 66 — 12-year CC term (see B4 for the substantive side). If retained, log that it is a deliberate retention of the 2011 shell, justified by non-renewability + staggering + the German BVerfGG precedent, against the 9-year EU norm.

### C3. **[LOG-ONLY]** Article 75 — constitutional electoral/boundary commission (`OVERSGHT`=1 is **20% EUw**; a 72%-EUw majority leaves electoral administration to organic law).

It clears the outlier bar only because it is durable where adopted (zero within-system
repeals ever, net +29 post-1990) and is the explicit PLAN §7 / DECISIONS 2026-05-28 /
first-pass §5a abuse-resistance fix. Pass-2 topic 09 notes the EU precedent is *thinner*
than the first-pass file implies (only Spain of the PT/GR/ES trio actually registers a
dedicated commission). **Proposed DECISIONS entry:** record the deliberate departure
from the 72%-EUw "leave it to organic law" majority, justified by the Hungarian
gerrymandering/capture record, not prevalence.

### C4. **[LOG-ONLY]** Article 87 — the flat two-thirds emergency-declaration threshold is *stricter* than any coded peer (Greece/Slovakia three-fifths; Spain absolute majority) and is uncoded.

Pass-2 topic 10 flags this as a deliberate *upward* departure. **Proposed DECISIONS
entry:** record that the 2/3 declaration threshold is intentionally stricter than the
peer norm, as an anti-abuse choice, and that it is uncoded (rests on the first-pass
file).

### C5. **[LOG-ONLY]** Article 96 — the eternity clause is a 37%-EUw minority (10 EU states); 16/26 EU members (incl. top-ranked IE, FI, SE, DK, NL, ES, PL) rely on procedural entrenchment alone.

Pass-2 topic 11: `UNAMEND`=1 is nonetheless the single most-added entrenchment device
(net +18 post-1990, zero EU within-system repeals). The warrant is durability +
abuse-resistance, not majority prevalence. DECISIONS 2026-05-18 already records the
narrow-eternity-clause rationale; **proposed:** append the pass-2 prevalence datum
(37% EUw, minority but fastest-rising and never repealed) so the minority status is on
the record.

### C6. **[LOG-ONLY]** Vindicated omissions — record them as deliberate, evidence-backed positives so they are not "discovered" and re-added later.

Pass-2 confirmed each of these omissions is correct and trend-aligned:
- **Presidential decree power** (Art 49) — `HOSDEC` is the most-stripped HoS power in
  the modern peer set; net-negative post-1990; Hungary's current text carries it
  (`HU=1`). Omission is evidence-backed restraint (topics 04, 06).
- **National economic plans** (Part XII) — `ECONPLAN` is the only net-negative fiscal
  cell, a fading planned-economy relic (12% EUw) (topic 13).
- **The 2011 build-society duty** (`BUILDSOC`, Art 36) — a 7%-EUw post-socialist residue
  SKELETON correctly drops (topic 16).
- **Right to bear arms** (`ARMS` 0% EUw), **counter-corruption commission** (`CC` 0%
  EUw), **separate human-rights commission** (`HR` 0% EUw — every EU peer folds it into
  the ombudsman), **compulsory voting** (net −3 post-1990), **accession-of-territory
  clause** (`access` 6% EUw, contracting — France dropped its; note the irredentism flag
  in baseline §1/§4) (topics 09, 14, 16).

**Proposed DECISIONS entry:** a single consolidated "omissions vindicated by pass-2"
note listing these with their prevalence cells.

---

## D. Substantive additions pass-2 surfaced (for human decision)

### D1. **[SUBSTANTIVE]** Article 22 — constitutionalise the voting age of eighteen. **This is the only candidate addition in the entire pass-2 corpus that clears the ≥66%-EU-weighted bar.**

- `elections-and-referenda-pass2.md` / HANDOFF 2026-06-01: constitutional voting age of
  18 (`VOTEMIN`=1) is **73% EUw**. SKELETON Art 22 leaves age to "voting age … set by
  law," and Hungary's baseline codes `VOTEMIN`=4 (adult/majority). Pinning 18 passes
  the abuse-resistance test (removes franchise-age from simple-majority reach;
  first-pass §2b; Denmark Art 29(2) constitutionalises its age).

This also resolves the standing HANDOFF open question "Voting age: default 18 … or
split for European elections?" with comparative evidence: 18 is the EU-weighted norm
*and* the abuse-resistant choice. **Proposed:** add "eighteen" to Art 22 (and record
in DECISIONS), unless the drafter wants to preserve flexibility for a future 16
European-Parliament franchise — in which case constitutionalise 18 as a *floor* ("no
older than eighteen") rather than a fixed age.

### D2. **[SUBSTANTIVE]** Article 33 — add the non-expulsion-of-citizens / right-of-return limb that Hungary already codes (`CITDEP`=2, 23% EUw) but the SKELETON summary omits.

Pass-2 topic 16 (HANDOFF 2026-06-05): "the non-expulsion-of-citizens / right-of-return
limb (`CITDEP`=2, 23% EUw) that Hungary's current Art XIV.1 already states but SKELETON
Art 33's summary omits — propose adding." Small, safe, already in Hungarian law,
protective. Note Art 17 (freedom of movement) already gives citizens the right to leave
and return; check for overlap and place the *non-expulsion* limb where it best sits
(Art 33 citizenship vs Art 17 movement). **Proposed:** add, after a quick
overlap-check with Art 17.

### D3. **[LOG-ONLY / defer]** Uncoded, first-pass-recommended additions surfaced by pass-2 — none clears a prevalence bar (CCP can't see them); all are "defer to human" judgment calls. Listed here so they are not lost.

| Item | Article | Source | Pass-2 note |
|---|---|---|---|
| Caretaker-government continuity clause | 53 | first-pass §15.2 | uncoded import (topic 06) |
| Numeric cabinet cap (Ireland 7–15) | 55 | first-pass | uncoded import (topic 06) |
| Funding-identification rule (Italy 81) | 78/79 | first-pass §7(G) | low-risk, endorsed (topic 13) |
| Advisory fiscal-council clause (not the rejected veto) | 80 | first-pass §7(C) | uncoded (topic 13) |
| Cardinal-law conformity review | 100 | first-pass §5.4 | highest-value abuse add; no peer has HU's cardinal-law problem (topic 15) |
| Sunset / anti-accretion review clause | 100 | first-pass §5.9 | Austria's 58 amendments = the quantitative case (topic 15) |
| Pre-ratification treaty review | 44/92 | first-pass §4.3.F | 49% EUw, near-even; keep distinct from the rejected posterior identity review (topic 12) |
| Boundary-change consent / anti-targeting (Japan Art 95) | 70–73 | first-pass §6d | counters post-2010 abuse; CCP-invisible (topic 08) |
| Subsidiarity as competence principle (Italy 118) | 70/72 | first-pass | uncoded (topic 08) |
| Budapest special-status clause | Part X | first-pass | Budapest named only in Art 4/6 symbols (topic 08) |
| Access-to-government-information as stand-alone right | 14/23 | first-pass | `INFOACC` fastest-spreading in its topic, +63 since 1990 (topic 02) |
| Conscientious objection named in text | 13 (or Part II) | first-pass | `NOMIL` 43% EUw, HU=1, rising (topics 02, 16) |

**Proposed:** none of D3 blocks drafting. Capture them as a checklist in HANDOFF (or a
new `research/candidate-additions.md`) so each is consciously accepted or rejected when
its article is drafted, rather than silently dropped.

---

## E. Uncoded load-bearing safeguards to SPECIFY at drafting time

Pass-2's recurring structural lesson: CCP codes *mechanisms*, not *thresholds*. Several
of the draft's most important anti-abuse safeguards are exactly the parts CCP cannot
see, which means **they must be written explicitly and correctly at drafting time —
the comparative data cannot validate them for us.**

### E1. **[SPECIFY-AT-DRAFTING]** Article 39 — set the parliamentary-immunity waiver threshold explicitly.

Pass-2 topic 05's strongest finding: all 26 EU members code *limited* immunity (100%
EUw); **Hungary alone codes absolute immunity**, a broadening its 2011 text introduced
over the 1949/1989 limited position. SKELETON Art 39's waivable/consent model correctly
rejoins the EU-universal category — **but the waiver threshold is the real abuse lever
and is uncoded.** First-pass recommends the Swedish/Finnish 5/6 supermajority to lift
immunity, so a hostile majority cannot strip a member's protection. **Proposed:** when
drafting Art 39, state the waiver threshold (first-pass recommends 5/6).

### E2. **[SPECIFY-AT-DRAFTING]** Articles 65/66 — the CC appointment supermajority and staggering must be written in, and a pure single-chamber 2/3 election should be gated.

CCP codes the *decision* threshold, never the *appointment* supermajority; the 2/3
election and the staggering are uncoded. First-pass §3c warns that a bare
single-chamber 2/3 election is the 2010–14 capture failure mode. **Proposed:** when
drafting Arts 65/66, write the 2/3 election, the staggered renewal, *and* a
nomination/eligibility gate (judicial or expert pre-selection, or a tri-thirds
nominating split) so a single two-thirds bloc cannot pack the court. See B4.

### E3. **[SPECIFY-AT-DRAFTING]** Articles 89/90 — the emergency abuse-resistance machinery is entirely CCP-invisible and must be written carefully.

Pass-2 topic 10: judicial review during emergency (Art 89), maximum duration, renewal
caps, the 15-day confirmation, and the non-derogable-rights floor all have no CCP
variable. The draft is *slightly ahead* of the pool here (peer texts rarely write in
emergency judicial review), which is good — but it means these clauses rest entirely on
the first-pass file and PLAN §7. **Proposed:** flag Arts 89/90 (and the Art 24
non-derogable floor they invoke) for especially careful drafting and an adversarial
read, since no prevalence check can catch an error.

---

## F. Glossary and terminology

### F1. **[TERMINOLOGY]** The GLOSSARY definition of "cardinal Act" presumes the closed list and must move in lockstep with whatever A1 resolves.

Current: "cardinal Act | A law adopted by a two-thirds majority of all members of the
National Assembly, governing matters reserved by this Constitution." If A1 is resolved
as Option (a)/(c) (truly closed), this is fine. If Option (b) (open list), "governing
matters reserved by this Constitution" is misleading and should become "governing
matters designated as cardinal by this Constitution." **Proposed:** defer until A1 is
decided, then align.

### F2. **[TERMINOLOGY]** Article 100's "a cardinal Act adopted with the same majority required for the adoption of this Constitution" conflates two different instruments — flagged by pass-2 topic 15.

Article 100's implementing act requires "the same majority required for the adoption of
this Constitution" — i.e. the **Article 95 amendment majority** (now a layered
procedure: 2/3 in two readings 60 days apart, plus referendum for core changes), **not**
the ordinary two-thirds Article 42a cardinal Act. Calling both a "cardinal Act" is
ambiguous, and transitional measures are not on the Art 42a list. **Proposed:** give the
Art 100 instrument a distinct label (e.g. "implementing Act of constitutional rank" or
"transitional constitutional Act") and define it in the GLOSSARY, separately from
"cardinal Act." Resolve together with A1.

### F3. **[TERMINOLOGY]** New glossary terms will be needed *only if* the corresponding D-items are adopted — do not pre-add.

If adopted: "caretaker Government" (D3/Art 53), "commander-in-chief" (if Art 86 names
the office), "subsidiarity" (D3/Art 70). **Proposed:** add each to GLOSSARY only when
its article is drafted with the term, per the standard drafting discipline — listed here
so the dependency is visible.

---

## G. DECISIONS.md updates the human may wish to make

Consolidated from the above (most are LOG-ONLY records, two are genuine new decisions):

1. **Cardinal-Act scope (A1)** — record the resolution of the closed-list question and
   the authoritative cardinal-Act inventory. *New decision.*
2. **Prosecutor appointment (B1)** — record the resolution of the baseline-vs-DECISIONS
   conflict. *New decision.*
3. **Customary-law rank (B2)** — record whether Art 91 restores 1989 primacy or keeps
   the 2011 rank. *New decision.*
4. **Social-rights register (B3)** — note the per-article duty-vs-subjective-right
   latitude for health / remuneration / compulsory education.
5. **Voting age (D1)** — record constitutionalising 18 (or 18-as-floor).
6. **Indirect presidential election (C1)**, **12-year CC term (C2/B4)**, **electoral
   commission (C3)**, **2/3 emergency threshold (C4)**, **eternity-clause minority status
   (C5)**, **vindicated omissions (C6)** — LOG-ONLY records with pass-2 prevalence cells.

The four standing "Open questions for human decision" in HANDOFF (voting age, Christian
heritage, numeric debt rule, right to housing) are now all informed by pass-2:
- **Voting age** → D1 (constitutionalise 18, 73% EUw).
- **Christian heritage** → omission corroborated (`GOD` is the most-removed identity
  provision; the 2011 Avowal's named figures sit at 0% EU prevalence — topic 01).
- **Numeric debt rule** → CCP is fiscally blind (topic 13); deferring the number to a
  cardinal Act is fine *but* depends on resolving A1 (public finance is not on the Art
  42a list).
- **Right to housing** → below the bar (`SHELTER` 19% EUw); Hungary already codes a
  housing state-aim; if added, the Portuguese Art 65 / Spanish Art 47 state-objective
  register (topic 03).

**Proposed:** move all four from "open" to "resolved-by-pass-2-evidence" (with the
decision the human picks) once reviewed.

---

## H. Housekeeping

### H1. **[HOUSEKEEPING]** HANDOFF "Next concrete action" still points at the old `articles-prompts/` path.

Lines 1056–1061: "launch the Batch 1 anchor articles … using the generated prompts in
`articles-prompts/`." That folder was consolidated into `prompts/drafting/` in commit
3151446. **Proposed:** update to `prompts/drafting/`.

### H2. **[HOUSEKEEPING]** The pass-2 prompt scope for topic 06 (the-executive) included a spurious "Article 11."

The session correctly caught it ("SKELETON id 11 is a privacy article and is not in
scope"). The error is in the pass-2 generator's hardcoded scope (`scripts/generate-pass2-prompts.py`,
topic 06 list) and the README scope table — a legacy of the old 16-article Phase
numbering. Harmless now (pass-2 is done) but **proposed:** correct the README/generator
so a re-run does not reintroduce it. SKELETON's own topic tags are correct (Art 11 is
tagged `fundamental-rights-and-freedoms`).

### H3. **[HOUSEKEEPING]** `research/raw/` now contains pass-2 working scripts (`exec_*.py`, `codebook_v5.txt`) that are gitignored but referenced by HANDOFF entries (e.g. "reproduced by re-running `logs/pass2_14_*.py`").

The reproduction scripts live partly in `research/raw/` and partly in `logs/`
(referenced but `logs/` is not in the tree). **Proposed:** decide whether the
prevalence/durability scripts should be version-controlled (they document how every
pass-2 number was produced — valuable for reproducibility and for the meta-science
discipline in PLAN §5) or remain gitignored. Recommend **committing the scripts** to a
`research/pass2-scripts/` directory, since PLAN §5e's "robustness status" discipline
wants computations reproducible.

### H4. **[HOUSEKEEPING]** CROSS-REFS.md predates pass-2 and should get a mechanical audit before drafting.

Pass-2 did not change cross-references (it does not edit SKELETON), so CROSS-REFS is
still consistent with SKELETON as of the first reconciliation. But if any A1/B/D edit
is applied to SKELETON (e.g. adding the non-expulsion limb to Art 33, or moving a
subject on/off the Art 42a list), the `cross_refs_out`/`cross_refs_in` pairs for the
touched articles must be regenerated. **Proposed:** run `prompts/workflow/cross-reference-audit.txt`
after the A1/B/D edits land, not before.

---

## I. Items checked and found consistent (for the record)

So the reviewer is not later second-guessed:

- **Topic mappings are sound.** Every SKELETON `topics:` tag points to a topic whose
  first-pass and pass-2 files actually cover it. The one anomaly (topic 06's scope
  listing "11") is a pass-2 *prompt* artefact, not a SKELETON tag error (H2). No
  article is miscategorised.
- **No durability outliers anywhere.** Across all 16 sessions, no provision the draft
  adopts has been adopted-then-repealed in ≥3 peer systems. The handful of mechanical
  flip-flop *triggers* (`TRANPROV`, `NATCIT`) are pruning/migration/reclassification
  events, not repudiations, and each migration target is a vehicle the SKELETON itself
  uses.
- **The anti-abuse architecture is corroborated, not contradicted:** limited immunity
  (Art 39), constructive no-confidence (Art 56), the judicial council (Art 62, which
  *reverses* Hungary's 2011 abolition), removal of open-ended emergency powers and HoS
  emergency decrees (Art 88), the impeachment-via-CC model (Art 51), the constitutional
  court itself (zero peer removals ever).
- **Hungary-improving moves are confirmed:** SKELETON supplies death-penalty abolition,
  censorship prohibition, *nulla poena*, and the right to silence — all absent or
  weaker in Hungary's 2011 codings (topic 02); rejoins limited immunity (topic 05);
  restores the judicial council (topic 07); drops the build-society duty (topic 16).
- **The four standing open questions** (voting age, Christian heritage, debt rule,
  housing) are all now answerable on the evidence (§G).
- **GLOSSARY is complete for every term the current SKELETON uses;** the only term
  needing rework is "cardinal Act," contingent on A1 (F1), and Art 100's instrument
  needs disambiguation (F2). No *missing* term for current text.
- **STYLE.md** needs no change from pass-2 — the quantitative work surfaced no style
  violations (it does not touch article prose).

---

## J. Proposed sequencing of fixes

If the drafter accepts these proposals, apply in this order:

1. **A1 (cardinal-Act closed list)** — the gating decision. Resolve the closed/open
   question and produce the authoritative cardinal-Act inventory. Touches Art 42a, the
   seven stray articles (4, 47, 53, 79, 80, 84, 85), the GLOSSARY (F1), and Art 100's
   terminology (F2). **Do this first** — it changes the drafting prompts for ~9 articles.
2. **B1–B4 (substantive tensions)** — prosecutor, customary-law rank, social-rights
   register, CC term. Each is a discrete human decision; record in DECISIONS.
3. **D1, D2 (substantive additions)** — voting age 18; non-expulsion limb. Update
   SKELETON summaries + DECISIONS.
4. **C1–C6 (log deliberate minorities)** — DECISIONS-only; no SKELETON change. Cheap,
   do in one pass.
5. **D3 (candidate-additions checklist)** — capture in HANDOFF or a new file; resolve
   per-article at drafting.
6. **E1–E3 (specify-at-drafting)** — no scaffolding edit now; these are notes that ride
   into the relevant drafting prompts. Consider adding a one-line "uncoded safeguard to
   specify" field to the affected articles' drafting prompts.
7. **F (terminology)** — apply after A1; align GLOSSARY.
8. **H (housekeeping)** — HANDOFF path, pass-2 generator scope, raw-scripts decision,
   CROSS-REFS audit timing. Do H1/H2 now; H3/H4 when convenient.
9. After all edits land: **re-run `scripts/generate-article-prompts.py`** (so the
   drafting prompts reflect the revised SKELETON) and **run
   `prompts/workflow/cross-reference-audit.txt`** (H4).

The drafter should settle **A1 and D1 before any drafting begins**, since they change
the SKELETON summaries that the per-article drafting prompts are generated from.

---

*End of round-2 review. No scaffolding file has been modified. Awaiting drafter
sign-off on each finding.*

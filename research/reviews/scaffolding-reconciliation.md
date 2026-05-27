# Scaffolding Reconciliation Review

*Reviewer pass over the post-2026-05-18 scaffolding files (STYLE, SKELETON, GLOSSARY, DECISIONS, CROSS-REFS, HANDOFF) against the comparative research (PLAN, country-weights, hungarian-baseline, and the topic notes under `research/topics/`).*

*This file proposes edits; it does not apply them. Each finding is tagged **[CRITICAL]**, **[SUBSTANTIVE]**, **[MAPPING]**, **[TERMINOLOGY]**, or **[HOUSEKEEPING]** to help triage.*

---

## 0. Summary of findings

| Category | Count |
|---|---|
| Design contradictions with the comparative research | 6 |
| Decisions inconsistent with the SKELETON they purport to describe | 3 |
| Topic-mapping / primary-source issues | 6 |
| Glossary terms missing or mis-claimed | 7 |
| STYLE violations or risks in SKELETON summaries | 3 |
| Cross-reference inconsistencies inside SKELETON | 10+ |
| CROSS-REFS.md disagrees with SKELETON | 3 |
| HANDOFF / PLAN drift | 3 |

The most consequential finding is item **A1** (amendment procedure). The most pervasive findings are items **D1–D2** (cross-reference asymmetries) and **E1** (PLAN/baseline use 16-article numbering while SKELETON uses 100-article numbering).

---

## A. Design contradictions with the comparative research

### A1. **[CRITICAL]** Article 95 amendment procedure lacks the popular layer that PLAN, hungarian-baseline, and the amendment-procedures topic file all designate as the single most important fix.

- `hungarian-baseline.md` §7 (heading: *"The amendment rule — the single most important fix"*) states: *"Parliament's unilateral 2/3 is no longer sufficient. … Art. 16 should combine at least two of [the German Ewigkeitsklausel, Irish referendum, Danish double-parliament, Spanish total revision]."*
- `PLAN.md` §7 abuse-resistance watchlist: *"Ireland: mandatory referendum for certain changes; German Ewigkeitsklausel (art. 79.3)."*
- `topics/amendment-procedures.md` §3, §4, §6 catalogue temporal, popular, substantive, circumstantial layers and concludes the new draft needs **at least two** non-supermajority layers stacked.
- `SKELETON.md` Art 95 has only a **temporal** layer (two readings 60 days apart) and Art 96 has the **substantive** layer (narrow eternity clause). No referendum, no double-parliament, no minimum-interval-between-revisions, no anti-amendment-during-emergency rule.

**Proposed edit to SKELETON Art 95 summary (replacement paragraph):**

> *"This Constitution may be amended on the initiative of the President, the Government, or one-fifth of the members of the National Assembly. An amendment requires adoption by a two-thirds majority of all members of the National Assembly in two successive readings separated by at least sixty days. Where an amendment affects the provisions enumerated in Article 96 (other than to extend their protection), or alters this Article 95, or alters Article 38 (electoral system), it shall in addition be submitted to a national referendum and is adopted only if approved by a majority of valid votes representing at least one-third of the electorate. No amendment may be initiated or adopted during a state of exception."*

Open for review: whether to follow Ireland (mandatory referendum for every amendment), Denmark (intervening election + referendum), or Spain (tiered procedure with referendum only for "total revision" / core chapters). The proposal above takes the Spanish-tiered route plus the circumstantial bar against emergency-period amendment — middle of the pool, defensible on §3b durability grounds, and a faithful reading of `hungarian-baseline.md` §7.

**Also update SKELETON Art 95 `primary_sources`:**

```yaml
primary_sources:
  - country: DE
    article: 79
    why: clear procedure with super-majority; coupling to eternity clause
  - country: ES
    article: 167-168
    why: tiered procedures (selective referendum for core/total revision)
  - country: IE
    article: 46-47
    why: mandatory referendum model — directly endorsed by PLAN §7 and the topic file
```

(Currently the IE source is missing entirely, even though both PLAN.md §7 and `amendment-procedures.md` §4a single it out.)

---

### A2. **[CRITICAL]** No closed list of cardinal-Act subjects exists in the SKELETON, despite hungarian-baseline.md and PLAN.md flagging this as load-bearing.

- `hungarian-baseline.md` §6f: *"Cardinal-law scope (family, pension, tax, media, electoral) — rewrite — closed, narrow list — only matters requiring supermajority protection (institutional design, minority rights, referendum law, emergency framework)."*
- `PLAN.md` §7 abuse-resistance watchlist: *"explicit narrow list of matters that may be cardinal."*
- `PLAN.md` §8 Phase 3 reserves a dedicated article: *"Art. 9 — Legislation and cardinal laws."* In `SKELETON.md` this becomes Art 42 ("Legislative process"), which says nothing about which subjects may or may not be cardinal.
- `GLOSSARY.md` defines "cardinal Act" as *"a law … governing matters reserved by this Constitution"* — i.e. it presumes a reserved list — but no SKELETON article enumerates that list.

**Proposed edit:** add a new article between current 42 and 43 (renumber downstream), or expand current 42 with a sub-paragraph. Draft summary:

> **Art 42a — Cardinal Acts.** *"A cardinal Act is a law adopted by a two-thirds majority of all members of the National Assembly. Cardinal Acts shall govern only the matters expressly reserved to them by this Constitution. The matters so reserved are: the electoral system (Article 38); the rules of the National Assembly's committees of inquiry (Article 41); the procedure of the Constitutional Court (Article 68); the rules of the National Election Commission (Article 75); the framework of states of exception (Articles 87 to 90); the rules of European Union participation (Article 93); and such other matters as this Constitution expressly designates. No subject may be made the object of a cardinal Act by ordinary law."*

If a new article is unacceptable, the bare minimum is to add the **closed-list** sentence to Art 42 — otherwise the principal abuse-pattern of 2010–2024 remains structurally available.

Also update `DECISIONS.md` to record this decision (no current entry on cardinal-Act scope).

---

### A3. **[CRITICAL]** Article 24 is described in DECISIONS as enumerating non-derogable rights, but the SKELETON Art 24 paragraph does no such thing — and Art 88 still cross-references it for that purpose.

- `DECISIONS.md` (2026-05-18, *Rights architecture*): *"Non-derogable rights enumerated. Article 24 lists rights that may not be limited even in a state of exception, following ECHR Article 15."*
- `SKELETON.md` Art 24 summary: *"Fundamental rights may be limited only by law … The essential content of a fundamental right may not be restricted."* (No enumeration of non-derogable rights.)
- `SKELETON.md` Art 88 summary: *"The non-derogable rights set out in Article 24 may not be suspended."* (Refers to a list that does not exist.)

Comparative research is consistent with **either** approach — `topics/emergency-powers.md` §1d documents that the "inviolable-rights floor" enumeration model (PT, PL, SI, HR, EE, post-1990 cluster) is "more modern and more abuse-resistant" than article-by-article. The choice is open; what cannot stand is the present state where DECISIONS and Art 88 assume an enumeration that the SKELETON does not contain.

**Proposed edit to SKELETON Art 24 summary (add a third sentence):**

> *"… The essential content of a fundamental right may not be restricted. Notwithstanding any state of exception declared under Article 87, the rights set out in Articles 7 (human dignity), 9 (life and integrity, including the prohibition of torture), 21 (legality in criminal matters), and 13 (freedom of conscience and religion) may not be suspended or limited."*

(The four-right floor mirrors ECHR Art 15(2) read with EU Charter Art 4. If the drafter prefers a broader floor — adding criminal-procedure rights from Art 20 — the comparative research at `emergency-powers.md` §1d documents that the PT/PL/SI cluster covers presumption of innocence and *nulla poena*, and that floor is also defensible.)

**Also update `DECISIONS.md`** to point to the now-existent enumeration: replace *"Article 24 lists rights …"* with *"Article 24 lists the non-derogable rights (currently: dignity, life and integrity, legality, conscience). Other rights remain subject to the general necessity/proportionality test in Article 24."*

---

### A4. **[SUBSTANTIVE]** No independent delimitation commission and no constitutional floor on the cycle of electoral-law change — both explicitly recommended by hungarian-baseline §9 and PLAN §7.

- `hungarian-baseline.md` §9 Art 14: *"independent delimitation commission; constitutional floor on electoral-law change cycle; residence-and-registration rule for voting rights; electoral system itself set in cardinal law … with closed-list restrictions on cardinal-law amendability."*
- `PLAN.md` §7: *"Independent delimitation commission (Ireland, Netherlands); constitutional floor on electoral law cycles."*
- `SKELETON.md` Art 75 says only that elections are *"administered by an independent National Election Commission."* No delimitation, no cycle floor, no residence-and-registration anchor.

**Proposed edit to SKELETON Art 75:**

Expand the summary to:

> *"Elections and referenda are administered by an independent National Election Commission. The Commission's composition guarantees its independence from political authorities, as set out in a cardinal Act. The drawing of constituency boundaries is conducted by an independent Boundary Commission established under the same Act, on the basis of population and territorial-coherence criteria fixed by this Constitution. Any cardinal Act regulating the electoral system, including constituency boundaries, takes effect no earlier than one year after its promulgation; it may not be amended within twelve months before a general election."*

Also add **`cross_refs_out: [38]`** because the cycle-floor implicates the electoral system reserved to Art 38.

---

### A5. **[SUBSTANTIVE]** Art 1 omits the ideology-and-religion-neutrality clause that the preamble topic file singles out as the cleanest abuse-resistance addition.

- `topics/preamble-and-state-identity.md` §6 *Recommended Hungarian core*: *"Add the Slovakia Art. 1 neutrality clause ('not linked to any ideology or religion') as a discrete sentence — it directly answers the PLAN.md §7 abuse-resistance watchlist."*
- `PLAN.md` §7 watchlist names "Church recognition" and "Christian heritage" rhetoric as risks.
- `hungarian-baseline.md` §6f explicitly discards the 2011 Fundamental Law's *"Christian-culture protection clause (Art. R(4), 7th Amendment)"*.
- `SKELETON.md` Art 1 has no neutrality sentence; Art 13 ("freedom of conscience and religion") says *"The State is neutral in matters of religion and belief and does not establish any of them,"* which covers religion but not ideology.

**Proposed edit to SKELETON Art 1 summary** (insert a sentence between sentences 1 and 2):

> *"Establishes Hungary as an independent, democratic, parliamentary republic founded on the rule of law and on the inviolable dignity of the human person. The State is not bound to any ideology or to any religion. Affirms the indivisibility of the State."*

Update Art 1's `primary_sources` to add Slovakia:

```yaml
  - country: SK
    article: 1
    why: "explicit ideological and religious neutrality clause (closest match to §7 watchlist)"
```

---

### A6. **[SUBSTANTIVE]** Housing rights: DECISIONS claims they are "addressed through Articles 26 and 28," but neither article's summary touches housing.

- `DECISIONS.md` *Reserved for later sessions*: *"Whether to include a right to housing (current draft: addressed through Articles 26 and 28, not as standalone right)."*
- `SKELETON.md` Art 26 (right to health protection) — no housing.
- `SKELETON.md` Art 28 (right to social security) — covers "old age, disability, sickness, parenthood, and unemployment." No housing.
- `topics/social-and-economic-rights.md` §2 matrix: housing is named-right only in SI, GR, ES, PT, PL, NL, BE (~7 of 28 peers); state-aim formulation in SE, CH. Omission is defensible; misdescription is not.

**Proposed edit to DECISIONS.md** (replace the bullet):

> *"Right to housing: currently omitted from the draft. The comparative pool is split (named right in ~7 EU peers, omitted in 19, state-aim in 2). Decision deferred; if added, the cleanest formulation is the Portuguese Art. 65 state-objective register."*

If the drafter chooses to keep the "addressed through 26/28" position, the SKELETON summaries for Arts 26 and 28 must explicitly mention housing (e.g. Art 28 could add *"…sickness, parenthood, unemployment, and conditions of decent housing for those unable to secure them"*). The current state — DECISIONS asserts coverage that the SKELETON does not provide — should not persist.

---

## B. DECISIONS-vs-SKELETON consistency

### B1. **[MAPPING]** DECISIONS records *"Parliamentary republic … drawing primarily on German, Italian, and Estonian models"* — but Estonia is absent from SKELETON's head-of-state articles (47–51).

`SKELETON.md` Art 47–51 cite DE + IT for every article. Estonia is cited once at Art 1 and not in the executive chapter. Either:

- **Option (a):** add Estonia (Art 78–82) as a tertiary source on Art 47 (status & election), noting the indirect-election + parliamentary-republic combination Estonia uses; or
- **Option (b):** strike Estonia from the DECISIONS bullet, since the topic file `topics/head-of-state-comparative.md` already gives Slovenia / Slovakia / Czech as the closer comparators for a weak-president republic.

I recommend (b); the head-of-state topic file does not treat Estonia in detail, and Estonia's Art 78–82 in fact run very close to the German design, so the listing is redundant.

---

### B2. **[MAPPING]** DECISIONS *"Three-tier state of exception (Article 87). Modeled on Spanish constitutional structure"* — SKELETON Art 87 cites Germany (which has four tiers) plus Spain (which has three).

- `topics/emergency-powers.md` §1a: Germany uses **four** tiers (*Verteidigungsfall*, *Spannungsfall*, inner emergency, disaster). Spain uses **three** (alarm / exception / siege). The Spanish three-tier model is the one SKELETON Art 87 actually mirrors.
- DECISIONS says the model is Spanish; SKELETON `primary_sources` give Germany first and Spain second.

**Proposed edit to SKELETON Art 87 `primary_sources`** (swap order and update justification):

```yaml
primary_sources:
  - country: ES
    article: 116
    why: "three-tier model (alarm / exception / siege) — directly adopted"
  - country: DE
    article: "80a, 115a, 115c-115k"
    why: "graduated parliamentary controls; Joint Committee design as fall-back; non-derogable rights floor"
```

(Germany still belongs in the citation — for the structural safeguards even though the tier count differs — but framing should not imply Germany is the primary model.)

---

### B3. **[MAPPING]** DECISIONS *"Constitutional Court … 15 justices, 12-year terms, staggered from 2013 (Hungarian 2011 shell — kept). Following German and Spanish models."* — SKELETON Art 65 cites Germany (16 justices) and Spain (12 justices), neither of which is 15.

The "15 justices, 12 years, staggered" combination is the Hungarian 2011 shell (`hungarian-baseline.md` §6e: *"Constitutional Court's institutional shell (15 judges, 12-year terms, staggered from 2013) — keep"*). The Spanish model is the design pattern for *staggered renewal* (3-year cohorts). The German model contributes the *12-year non-renewable term* and the *2/3 election majority*. The Hungarian 2011 shell supplies the **number 15**.

**Proposed edit to SKELETON Art 65 `primary_sources`**:

```yaml
primary_sources:
  - country: HU
    article: "24 (2011 Fundamental Law)"
    why: "15-justice composition retained as 'kept' shell per hungarian-baseline §6e"
  - country: DE
    article: 94
    why: "twelve-year non-renewable term; two-thirds election majority"
  - country: ES
    article: 159
    why: "staggered renewal pattern"
```

(Without a Hungarian baseline citation, an outside reader sees an unsupported number.)

---

## C. Topic-mapping issues

### C1. **[MAPPING]** Ireland (rank 1), Malta (rank 2), and Luxembourg (rank 5) are absent from SKELETON `primary_sources`, despite PLAN.md §2c saying *"Ranks 1–26: always consult. Weight provisions roughly in proportion to score."*

Per a sweep of the SKELETON's `country:` entries:

| Country | Rank | Appearances as primary_source |
|---|---:|---:|
| Ireland | 1 | 0 |
| Malta | 2 | 0 |
| Austria | 3 | 1 (Art 77) |
| Germany | 4 | 50+ |
| Luxembourg | 5 | 0 |

Ireland in particular is cited as a priority source in PLAN.md §7 (amendment), §8 Phase 4 (head of state), §8 Phase 5 (judiciary), §8 Phase 6 (elections). None of these articles names Ireland.

**Proposed edits (minimum):**

- Art 28A (local government) — add Ireland Art 28A (added 1999, parallel post-democratisation entrenchment).
- Art 47 (head of state) — add Ireland Art 12 (directly-elected ceremonial presidency; a deliberate counterpoint to Germany's indirect-elected ceremonial presidency).
- Art 76 (referendum) — add Ireland Arts 46–47 alongside or instead of CH.
- Art 95 (amendment) — see A1 above.

These are not maximalist: each is supported by an explicit recommendation in the relevant topic file.

---

### C2. **[MAPPING]** Art 47 cites Italy (rank 24) but not Ireland (rank 1) or Finland (rank 6), even though PLAN.md §8 Phase 4 explicitly names *"Germany (ceremonial), Ireland (semi-ceremonial), Finland (shared)"* as priority sources.

See proposed edit under C1.

---

### C3. **[MAPPING]** Art 56 (constructive vote of no confidence) cites Germany and Spain — correct, but `topics/structure-of-government-separation-of-powers.md` and `topics/the-executive.md` also document the Polish, Belgian, and Slovenian adoptions. Adding one of them would mark this as a widely-spreading-and-durable provision per PLAN §3b.

Minor; add PL Art 158 as a tertiary source if a third slot is acceptable.

---

### C4. **[MAPPING]** Art 76 (referendum) cites IT Art 75 (abrogative referendum with quorum) and CH (mature direct democracy). The actual SKELETON design — 200 000 voters can initiate, majority-of-valid-votes + 1/3-of-electorate quorum, exclusions for budget/taxes/treaties/personnel — is mainly modelled on the 2011 Hungarian Fundamental Law's referendum design (Art 8), not on either named source.

**Proposed edit:** add `HU (2011), Art 8` with note *"existing Hungarian quorum and exclusions retained as workable; see hungarian-baseline §6e"*. Or rework the substance to align more closely with one of the named comparators (CH's optional/mandatory two-track system would be a substantively different model).

---

### C5. **[MAPPING]** Art 82 (State Audit Office) cites Germany Art 114 and Poland Arts 202–207. The Austrian design (`topics/ombudsman-and-oversight-bodies.md` §2: 12-year non-renewable term, two-thirds election, five-year cooling-off) is *closer* to the SKELETON's *"two-thirds majority … non-renewable term of twelve years"* and is missing from the citation.

**Proposed edit:** add AT Art 122 (Rechnungshof: 12-year non-renewable presidential term, parliamentary election) as a primary or secondary source.

---

### C6. **[MAPPING]** Art 4 (state symbols) cites Germany Art 22 and Poland Arts 28–29. The actually-closest design is `topics/preamble-and-state-identity.md` §8 *"one consolidated article on the model of France Art. 2"*. France Art 2 is missing.

**Proposed edit:** add FR Art 2 as a primary source.

---

## D. GLOSSARY and STYLE

### D1. **[TERMINOLOGY]** GLOSSARY claims "the People" appears in Articles 2, 47, 76. Of these, only Art 2's summary explicitly uses "the People." Art 47 uses *"the unity of the nation"*; Art 76's summary uses no equivalent at all.

Either tighten the article texts or correct the index. **Proposed edit to GLOSSARY:**

> *the People | The Hungarian citizens collectively, in whom sovereignty is vested. | a Nép | 2, 37 (representative body of the People), 76 (referendum is the direct exercise of the People's sovereignty)*

(Art 37 — "the National Assembly is the supreme representative body of the People" — is the natural second locus and is *already* in the SKELETON. Art 47 is not.)

---

### D2. **[TERMINOLOGY]** GLOSSARY missing terms used substantively in the SKELETON:

| Term | Used in | Suggested definition |
|---|---|---|
| Speaker of the National Assembly | Art 42 (signs law when President fails to), Art 48 (acts for President during vacancy) | *"The presiding officer of the National Assembly, elected by it from among its members."* |
| nationalities living in Hungary | Art 5, Art 84 | *"Communities of Hungarian citizens identifying with a non-Hungarian national or ethnic community recognised under this Constitution and the law."* |
| county | Art 71 | *"The intermediate tier of local self-government in Hungary, between the municipality and the State."* |
| municipality | Art 71 | *"The basic unit of local self-government in Hungary."* |
| state honours | Art 49 | not load-bearing; could remain undefined |
| pardon (power of) | Art 49 | not load-bearing; could remain undefined |

The top four are load-bearing; the bottom two are not. Recommend adding the top four.

---

### D3. **[TERMINOLOGY]** Inconsistent terminology for "state of exception" vs "emergency."

- `GLOSSARY.md` defines *"state of exception"* and lists Articles 87, 88, 89, 90.
- `SKELETON.md` Art 87 ("Declaration of states of exception"): uses *"state of exception."* ✓
- `SKELETON.md` Art 88 ("Powers during a state of exception"): uses *"state of exception."* ✓
- `SKELETON.md` Art 89 ("Limitations and oversight during emergency"): title and summary use *"emergency."* ✗
- `SKELETON.md` Art 90 ("Termination of states of exception"): uses *"state of exception."* ✓

**Proposed edit:** retitle Art 89 to *"Limitations and oversight during a state of exception"* and replace "emergency" with "state of exception" throughout its summary.

---

### D4. **[STYLE]** Art 100's summary violates the STYLE rule against provisions whose entire content is a reference to ordinary law.

`STYLE.md` *Forbidden constructions*: *"Provisions whose entire content is a reference to ordinary law … Either say something substantive or omit the provision entirely."*

`SKELETON.md` Art 100: *"Specific transitional measures necessary for the orderly application of this Constitution are set out in a cardinal Act adopted with the same majority as required for the adoption of this Constitution."*

The substantive content is the majority requirement; everything else is a delegation. The Portuguese (`topics/transitional-provisions.md` §3) and Polish models name *which* transitional measures must be in the implementing act (institutional bridging, deadlines). **Proposed edit:**

> *"Detailed transitional measures bridging the institutions, offices, and laws existing on the day this Constitution enters into force are set out in a cardinal Act adopted with the same majority required for the adoption of this Constitution. The cardinal Act shall provide for the staggered first appointments to the Constitutional Court (Article 65), the first election of the President under this Constitution (Article 47), and the first general election of the National Assembly (Article 38)."*

This converts a pure-reference provision into a substantive one with an implicit list.

---

### D5. **[STYLE]** Art 4's currency clause is borderline-thin and should either be substantiated or removed.

`SKELETON.md` Art 4 summary: *"Mentions the official currency only by reference to ordinary law."* The summary itself acknowledges this is a bare reference. `topics/misc-provisions.md` §1 catalogues that most peer constitutions are silent on currency. The Hungarian 2011 Fundamental Law (Art K) names the forint by statute — i.e. constitutionalises the *delegation*, not the currency.

**Proposed edit:** drop the currency clause entirely from Art 4 — symbols, capital, holidays remain. If the drafter wants a currency anchor, name the forint and say it is in cardinal Act (not ordinary law) for added entrenchment.

---

## E. PLAN.md and HANDOFF.md drift

### E1. **[HOUSEKEEPING]** PLAN.md §8 and hungarian-baseline.md §9 use a 16-article numbering; SKELETON.md uses a 100-article numbering. The two are not reconciled anywhere.

Examples:
- PLAN §8 Phase 1 *"Art. 1 — State definition, basic principles, preamble"* corresponds to SKELETON's Preamble + Arts 1–3.
- PLAN §8 Phase 5 *"Art. 12 — Constitutional Court"* corresponds to SKELETON's Arts 65–69.
- hungarian-baseline §9 *"Art. 16 — German Ewigkeitsklausel + Irish referendum"* corresponds to SKELETON's Arts 95–96.

This is not an error per se (the SKELETON is the more granular working text), but the legacy 16-article references in PLAN and hungarian-baseline will mislead any reader who lands there first.

**Proposed edit:** add a short subsection to PLAN.md §8 (just before Phase 1) and to hungarian-baseline.md §9 (just before the article list):

> *"Article numbering note. This file uses the original 16-article phase outline used during research. The full draft skeleton (`research/SKELETON.md`) refines this into 100 articles across 17 parts. The mapping is: Phase 1 Arts 1–3 → SKELETON Preamble + Arts 1–6; Phase 2 Arts 4–7 → SKELETON Arts 7–36; Phase 3 Arts 8–9 → SKELETON Arts 37–46 (plus the new cardinal-Act article proposed at A2); Phase 4 Arts 10–11 → SKELETON Arts 47–58; Phase 5 Arts 12–13 → SKELETON Arts 59–69; Phase 6 Arts 14–15 → SKELETON Arts 70–85; Phase 7 Art 16 → SKELETON Arts 95–96."*

---

### E2. **[HOUSEKEEPING]** HANDOFF.md "Open questions" lists *"Term length of the President: five years (current draft) or seven years?"* — but the SKELETON has already committed to five years in Art 47.

Either: (a) move this to a "decisions made" entry in DECISIONS.md (and remove from HANDOFF open questions), or (b) flag SKELETON Art 47 as still tentative.

I recommend (a): five years is the universal pool standard (`topics/head-of-state-comparative.md` §3 table — all five EU republics in the second-tier sample use 5-year terms; the seven-year outlier was the pre-2000 French model, which French voters reduced to 5 in 2000). The decision is effectively made.

---

### E3. **[HOUSEKEEPING]** HANDOFF.md references a "Session 02 prompt" and a "Session 05" without defining them. The numbered-session conventions sit in someone's head but not in any file under `research/`.

**Proposed edit:** add to HANDOFF.md an inline note pointing to wherever the session prompts live, or convert the discipline-reminders to plain-English ("after every 3–5 articles, run a consistency pass that re-reads STYLE.md and GLOSSARY.md and reconciles cross-refs"). The current text presupposes context a future drafting agent will not have.

---

## F. Cross-reference inconsistencies inside SKELETON

These are mechanical — the `cross_refs_out` of article A should appear in the `cross_refs_in` of article B for every B in A's out-list, and vice versa.

### F1. **[HOUSEKEEPING]** Spot-check inventory of missing back-references in SKELETON (non-exhaustive):

| Missing entry | Where it should appear | Evidence of the missing direction |
|---|---|---|
| `1` missing from Art 2 cross_refs_in | Art 1 cross_refs_out: [2, 3] |
| `33` missing from Art 6 cross_refs_in | Art 33 cross_refs_out: [6] |
| `19` missing from Art 27 cross_refs_in | Art 19 cross_refs_out: [24, 27] |
| `49` missing from Art 44 cross_refs_in | Art 49 cross_refs_out: [42, 44, 46, 50, 87] |
| `49` missing from Art 46 cross_refs_in | Art 49 cross_refs_out includes 46 |
| `65` missing from Art 67 cross_refs_in | Art 65 cross_refs_out: [66, 67] |
| `88` missing from Art 24 cross_refs_in | Art 88 cross_refs_out: [24, 89] |

There are likely more; a full reconciliation should be done in one pass by a script that reads the YAML blocks. **Proposed edit:** treat `cross_refs_out` as authoritative (a drafter typing those is making an active claim about their article), regenerate `cross_refs_in` mechanically, and update CROSS-REFS.md from the result.

---

### F2. **[HOUSEKEEPING]** CROSS-REFS.md inbound table for Article 87 lists *"24, 49, 88, 89, 90"* — the 88/89/90 entries don't match SKELETON, which has `cross_refs_in: [24, 49, 86]`.

The CROSS-REFS table appears to have mis-copied: Art 87's relationship to 88/89/90 is **outbound** (87 references them), not inbound. **Proposed edit to CROSS-REFS.md** line:

> *| 87 | 24, 49, 86 |*

---

### F3. **[HOUSEKEEPING]** CROSS-REFS.md inbound for Article 24 lists *"87, 88"* among the referencers. SKELETON Art 87's cross_refs_out is `[88, 89, 90]` — it does not reference Art 24. Only Art 88 references Art 24 (as a non-derogable-rights anchor; cf. A3).

**Proposed edit to CROSS-REFS.md** line for Art 24: remove `87`, keep `88`. (Once A3 is implemented, Art 24 will also be referenced from Art 87 substantively — at that point reinstate.)

---

### F4. **[HOUSEKEEPING]** CROSS-REFS.md lists Article 47 *"Referenced by: 65 (impeachment)"*. SKELETON Art 65 (Constitutional Court status) does not reference Art 47. Impeachment is at Art 51, which does reference 65 and 67 — i.e. 51 → 65, not 47 → 65 or 65 → 47.

**Proposed edit to CROSS-REFS.md** line for Art 47: remove the `(impeachment)` annotation and the cite to 65. Art 47's only legitimate inbound reference in the current SKELETON is `48` (term & replacement) and `49` (powers) — but those are outbound from 47, not inbound. In fact Art 47 has no inbound references at all in the current SKELETON. The CROSS-REFS table line for Art 47 should be empty (or omitted).

---

## G. Smaller findings

### G1. **[MAPPING]** Art 53 "Formation of the Government" — three-attempts-then-dissolution rule cites Germany Art 63 (correct: three-stage) and Spain Art 99 (correct: investiture procedure). But the **60-day window** in the SKELETON ("Failing election on three attempts within sixty days") is closer to the Italian / Greek 30-day investiture envelope than to either named comparator. The German 14-day rule (Art 63(3)) and the Spanish 2-month rule (Art 99(5)) are both different. Either:

- Soften the SKELETON to *"within a period set out in this Constitution or a cardinal Act,"* and pin the 60 days in the cardinal Act; or
- Cite a third source (e.g. Greece Art 37) that uses ~60 days; or
- Acknowledge in the summary that the duration is a synthesis.

Minor; flagging for awareness.

### G2. **[STYLE]** Art 50 (counter-signature) summary uses the term *"counter-signature"* hyphenated; STYLE.md does not address the hyphenation, but the prevailing English-language constitutional-law usage is unhyphenated (*"countersignature"*). The `topics/head-of-state-comparative.md` file uses both forms inconsistently. Decide and standardise; my recommendation is the unhyphenated form.

### G3. **[MAPPING]** Constitutional oaths are not in the SKELETON.

`topics/misc-provisions.md` §10 documents that most peers constitutionalise oaths for the President (e.g. AT Art 62, DE Art 56, IT Art 91, PL Art 130, CZ Art 59). The SKELETON has no oath provision; Art 47 (status & election) is the natural home. Recommend a one-sentence addition to Art 47:

> *"… The President takes the oath of office before the National Assembly. The text of the oath is set out in a cardinal Act."*

Optional; the comparative pool is split, and a Hungarian baseline preference is not clearly established.

### G4. **[STYLE]** Several social-rights articles (25, 26, 27, 28, 31, 32) end on the third-person passive *"The State shall …"* without an actor — STYLE permits this for "universal" actors but a reader may want the actors named explicitly (Government, National Assembly). On balance, the current usage is fine; flagged only because it represents the largest single use of passive voice in the draft and any tightening pass should examine it.

---

## H. Items I did NOT find inconsistent — for the record

So the reviewer is not later second-guessing themselves:

- Art 22 (political rights) defers voting age to ordinary law; HANDOFF correctly lists this as an open decision.
- Art 80 (public debt) defers to cardinal Act in EU-compatible terms; HANDOFF correctly lists the numeric-rule choice as open. The current text aligns with hungarian-baseline §6e ("Debt brake — rewrite (EU-aligned)").
- Art 62 (National Council of the Judiciary, mixed peer-elected + qualified-majority parliament-elected) faithfully implements DECISIONS' *"Italian/Portuguese model. Reduces opportunities for executive or legislative capture."*
- Art 56 (constructive vote of no confidence): consistent with DECISIONS and with hungarian-baseline's "keep" verdict.
- Art 67 (Constitutional Court jurisdiction): implements DECISIONS' *"strong individual complaint procedure"* — the *Verfassungsbeschwerde* model — without the over-broad *actio popularis* that hungarian-baseline §6f flags as worth restoring "or broadened to *Verfassungsbeschwerde*-style". The SKELETON's choice (individual complaint after exhaustion) is defensible.
- Art 93 (EU clause): no constitutional-identity reservation, per DECISIONS' explicit decision against one.
- Eternity clause scope (Art 96) matches DECISIONS narrow-scope choice and hungarian-baseline's recommended four-headed list.

---

## I. Proposed sequencing of fixes

If the drafter accepts these proposals, I recommend applying them in this order:

1. **A1 (amendment), A2 (cardinal-Act list), A3 (non-derogable enumeration), A4 (delimitation/cycle floor), A5 (neutrality clause).** These are the substantive design fixes; they should land before any article is drafted, since several Batch 1 anchors (Arts 1, 24, 65 family) depend on them.
2. **B1, B2, B3, C1–C6.** Source-citation updates; mechanical once decided.
3. **D1, D2, D3.** Glossary updates and terminology pass over Art 89.
4. **A6, D4, D5.** Smaller substantive cleanups.
5. **E1, E2, E3.** PLAN / HANDOFF housekeeping.
6. **F1–F4.** Mechanical cross-reference reconciliation (worth a small script).
7. **G1–G4.** Last-pass polish before the first article is drafted.

The drafter should also decide whether the **cardinal-Act list (A2)** lives as a new article (recommended) or as a sub-paragraph of Art 42, because that decision changes the numbering of every downstream article and therefore every cross-reference.

---

*End of review. Awaiting drafter sign-off on each finding before edits are applied to the scaffolding files.*

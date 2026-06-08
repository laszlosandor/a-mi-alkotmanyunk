# Topic 10 — Emergency Powers (pass 2)

*Quantitative complement to `research/topics/emergency-powers.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, the historical-Germany `cowcode` 255 row
of 1945, the pre-1871 German principalities, Great Colombia 1830, Republic of
Vietnam 1975, Orange Free State, Transvaal, etc.). Dropping those 15 leaves
**N = 200 in-force constitutions** — the identical denominator topics 01, 03,
04, 05, 06, 08 and 09 pass-2 use. Modern Germany is `cowcode` 260 (Basic Law,
in-force row 2023) and is correctly retained.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value CCP codes for Hungary's Fundamental Law
(the text this project replaces; CCP's latest Hungary row is the 2011 system as
amended through the 10th–11th Amendments, coded year 2023).

**Four coding caveats that shape every reading below — read first.**

1. **CCP codes a *single primary* declarer (`EMDECL`), which flattens multi-tier
   systems and badly understates parliamentary control.** Spain, Greece,
   Portugal, Poland and Slovenia all code `EMDECL` = an *executive* (because the
   lowest, fast-track tier is executive-declared) **yet also code `EMAPPR_5` = 1
   (First Chamber approves)** — the Congressional/Assembly authorisation that
   governs their severe tiers. So the literal "legislature is the declarer" cell
   is only **7% EUw**, while the honest metric — **legislature *declares or
   approves*** — is **60% EUw (76% of the EU regimes that exist)**. Every
   reading of Article 87's "National Assembly declares" choice must use the
   second number, not the first.
2. **The abuse-resistance machinery of Articles 89–90 is almost entirely
   uncoded.** CCP v5 has **no variable** for judicial review of emergency
   measures or for the Constitutional Court continuing to sit (Article 89), and
   **no variable** for a maximum duration, a renewal cap, automatic termination,
   or the lapse of measures on termination (Article 90 — the EM module's v185 and
   v188 slots are absent from v5). It also does not code the **supermajority
   threshold for a declaration** (Article 87's "two-thirds") or the
   **confirmation window** for an executive-declared emergency (Article 87's
   "fifteen days"). For all of these the first-pass qualitative file is the
   governing evidence.
3. **`EMOTHER_2` (constitution cannot be amended) is a floor, not the full
   count.** It is an *emergency-module* checkbox, so it captures the
   constitution-freeze only when the **emergency article itself** states it.
   Constitutions that place the freeze in their **amendment article** (the
   first-pass file names Estonia, France, Romania this way) code `EMOTHER_2` = 0.
   CCP therefore records 15% EUw where the first-pass text-reading found seven
   EU peers (§3b reconciles this).
4. **`EMCOND_*` counts trigger *conditions*, not formal *tiers*.** There is no
   tier-count variable, so the first-pass recommendation to consolidate
   Hungary's six named special-legal-order categories to three (first-pass §3d.1)
   is **not testable** in CCP; it rests on the qualitative file.

Binary variables code 1 = "Yes/in the constitution" and 2 = "No". Checkbox
families (`EMAPPR_*`, `EMCOND_*`, `EMOTHER_*`, `WAR_*`) code 1 = present,
0 = absent, **99 = Not Applicable** (assigned when the gate variable `EM`/`WAR`
is not 1). Residual codes 96/97/98 and blanks fall into the `raw` denominator
but never the numerator, as in topics 04–06, 08 and 09. The conditional
variables `EMDECL`, `EMAPPR_*`, `EMCOND_*`, `EMRIGHTS`, `EMOTHER_*` are asked
only where `EM` = 1, so their pool-wide rates run over a base that includes the
~16% of constitutions with no emergency regime; where it changes the reading,
the **among-regimes** (`EM`=1) figure is given in prose.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). The **Executive →
Emergency** block (pp. 49–52) is the core module; **International → War and
Foreign Policy** (pp. 114–115) supplies the state-of-war variables for Article
87's top tier; **Special Issue Domains → Military** (pp. 152–153) supplies the
armed-forces variables behind Article 86.

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[EM]` | v182 | Executive → Emergency (49) | provisions for **calling a state of emergency** (1 Yes / 2 No); siege, martial law, defense all count | **86, 87** |
| `[EMDECL]` | v183 | Emergency (50) | **who declares**: 1 HoS / 2 HoG / 3 either / 4 Govt-Cabinet / **5 First (or only) Chamber** / 6 Second Chamber / 7 Both Chambers / 90 law | **87** |
| `[EMAPPR_1..8]` | v184 | Emergency (50) | **who approves** (checkboxes): _1 no approval needed, _2 HoS, _4 Govt, **_5 First Chamber**, _6 Second Chamber, _7 Both Chambers, _8 Constitutional Council | **87** |
| `[EMCOND_1..6]` | v186 | Emergency (51) | **triggers** (checkboxes): _1 war/aggression, _2 internal security, _3 national disaster, _4 general danger, _5 economic emergency, _6 threat to constitutional system | **87** |
| `[EMRIGHTS]` | v187 | Emergency (51) | constitution provides for **suspension/restriction of rights** in emergency (1 / 2) | **88** |
| `[EMOTHER_1..5]` | v189 | Emergency (51–52) | other operations affected (checkboxes): **_1 Legislature cannot be dissolved/term extended**, **_2 Constitution cannot be amended**, _3 all necessary measures, _4 HoS can issue emergency decrees, _5 all operations as needed | **88** (and **95**) |
| `[WAR_1..8]` | v488 | War & Foreign Policy (114) | **who declares war** (checkboxes): _1 HoS … **_4 First (or only) Chamber** … _7 Both Chambers jointly … _8 security council | **87** (war tier) |
| `[WARAP]` | v489 | War & Foreign Policy (114) | **who approves** a war declaration (categorical; 8 = no approval needed) | **87** (war tier) |
| `[MILITARY]` | v639 | Special Issue Domains → Military (152) | armed forces **mentioned** in the constitution (1 / 2) | **86** |
| `[COMCHIEF]` | v640 | Military (152) | **commander-in-chief**: 1 Head of State / 2 Head of Government | **86** |
| `[TERROR]` | v646 | Military (153) | special mention of **terrorism / public-security** provisions (1 / 2) | 87 (neg. check) |
| `[UNAMEND]` | v72 | Amending → Limits (21) | any parts **unamendable** (1 / 2) — context for the §3b amendment-freeze reconciliation | (95/96) |

**Concepts in scope that CCP v5 does NOT code** (honest gaps, revisited in §4/§5;
the first-pass file is the governing evidence for each):

- **Judicial review of emergency measures; Constitutional Court continues to
  function** (Article 89). No variable. `EMAPPR_8` (Constitutional Council
  *approves* a declaration) is a different concept and codes **0 everywhere in N**.
- **Maximum duration, renewal cap, automatic termination, lapse of measures on
  termination** (Article 90). No variable (EM module's v185/v188 absent in v5).
- **Supermajority threshold for a declaration** (Article 87's "two-thirds") and
  the **confirmation window** for a President-declared emergency (Article 87's
  "fifteen days"). No variable.
- **The non-derogable rights floor** during emergency (Article 88, via Article
  24). `EMRIGHTS` records only *whether* rights may be limited, never the
  protected core; the floor is coded — if at all — under Rights, and was treated
  in the rights pass-2 / DECISIONS 2026-05-28.
- **Number of formal tiers** (Article 87's three-tier scheme). `EMCOND_*` counts
  trigger conditions, not tiers (caveat 4).

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the
26 EU members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU
democracies (`nEU`) and the 4 candidates (`cand`). `HU` = Hungary's coded value.

### 2a. Existence of an emergency regime and rights-limitation (Articles 86, 87, 88)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Has a **state-of-emergency regime** (`EM`=1) | 84% | 81% | **81%** | 65% | 100% | **1** |
| Rights **may be limited** in emergency (`EMRIGHTS`=1) | 63% | 69% | **69%** | 50% | 100% | **1** |
| Rights **expressly may NOT** be suspended (`EMRIGHTS`=2) | 20% | 12% | **12%** | 15% | 0% | — |
| Armed forces **mentioned** (`MILITARY`=1) | 86% | 100% | **100%** | 85% | 100% | **1** |
| Commander-in-chief = **Head of State** (`COMCHIEF`=1) | 66% | 77% | **76%** | 55% | 100% | **1** |

**A coded emergency regime is Mainstream — 81% EUw, `HU`=1.** The **five EU
states that code `EM` ≠ 1** are exactly the first-pass file's minimalist /
ordinary-war-powers group: **Ireland** (`EM`=96, only Art 28.3), **Austria**
(`EM`=2, only the Art 18 delegated-ordinance mechanism), **Sweden** (`EM`=2, war
only), **Italy** (`EM`=96, Art 77 decree-laws) and **Belgium** (`EM`=2). Among
the **21 EU regimes that exist**, rights-limitation is near-universal (**86%**,
18/21); the three EU regimes that bar suspension outright (`EMRIGHTS`=2) are
**Luxembourg, Denmark, France**. The armed-forces baseline (`MILITARY` 100% EUw)
and HoS-as-commander-in-chief (`COMCHIEF` 76% EUw) are both Mainstream and
Hungary already carries them.

### 2b. Who declares and who approves (Article 87)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Executive** is the coded declarer (`EMDECL`∈{1,2,3,4}) | 72% | 65% | **65%** | 45% | 25% | — |
| └ Head of State (`EMDECL`=1) | 59% | 27% | **27%** | 40% | 25% | — |
| └ Government/Cabinet (`EMDECL`=4) | 10% | 31% | **31%** | 5% | 0% | — |
| **Legislature** is the coded declarer (`EMDECL`∈{5,6,7}) | 4% | 8% | **7%** | 5% | 50% | **5** |
| First Chamber **approves** (`EMAPPR_5`=1) | 34% | 46% | **46%** | 25% | 100% | 0 |
| **Legislature declares OR approves** (`EMDECL`∈{5,6,7} ∨ `EMAPPR_5/6/7`) | 52% | 62% | **60%** | 55% | 100% | **1\*** |
| No approval needed (`EMAPPR_1`=1) | 18% | 8% | **8%** | 20% | 25% | **1** |

\* Hungary codes `EMDECL`=5 (the National Assembly is itself the declarer) with
`EMAPPR_1`=1 (no separate approval needed because the legislature declares) — so
it falls inside the 60%-EUw "legislative involvement" set via the declare limb.

**This is the decisive cell of the topic, and the single-declarer flattening
(caveat 1) is what makes it decisive.** Read literally, "the legislature
declares" is a **7%-EUw rarity** and Article 87's "the National Assembly may
declare" would look like an Outlier. But CCP codes one primary declarer:
**Spain, Greece, Portugal, Poland and Slovenia all code an executive declarer
*and* `EMAPPR_5`=1** (First-Chamber authorisation of the severe tier). Once
declaration **and** approval are counted, **legislative involvement is 60% EUw —
76% (16/21) among the EU regimes that exist** — i.e. **Mainstream**. The five EU
regimes with **no** legislative role in the declaration are **Luxembourg, Malta,
Denmark, the Slovak Republic and France**. SKELETON Article 87 (NA declares;
President may declare temporarily, confirmed within fifteen days) sits squarely
in the parliamentary-control majority; the literal `EMDECL`=5 minority is an
artefact of the coding, not of the design.

### 2c. Trigger conditions / the tiers (Article 87)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **War / aggression** (`EMCOND_1`=1) | 57% | 58% | **57%** | 55% | 0% | **1** |
| **Internal security** (`EMCOND_2`=1) | 39% | 27% | **26%** | 45% | 0% | **1** |
| **National disaster** (`EMCOND_3`=1) | 38% | 23% | **23%** | 30% | 75% | **1** |
| **General danger** (`EMCOND_4`=1) | 37% | 35% | **34%** | 40% | 75% | **1** |
| **Threat to constitutional system** (`EMCOND_6`=1) | 16% | 15% | **16%** | 10% | 25% | **1** |
| **Economic emergency** (`EMCOND_5`=1) | 9% | 0% | **0%** | 15% | 0% | **0** |

**War is the modal trigger (57% EUw, 15 EU adopters); the others are individually
minority but collectively standard.** SKELETON's three substantive tiers map
cleanly: **state of war → `EMCOND_1`** (57% EUw), **state of emergency → internal
security `EMCOND_2` (26%) + threat to constitutional system `EMCOND_6` (16%)**,
**state of natural disaster → `EMCOND_3`** (23%). Crucially, **the economic-
emergency trigger is coded by 0% of the EU pool and Hungary correctly omits it
(`HU`=0)** — SKELETON's silence on an economic tier is confirmed. The tier-*count*
itself is uncoded (caveat 4): CCP cannot test whether three tiers beats Hungary's
present six, but it confirms every *substantive* trigger SKELETON keeps is in the
EU pool and the one it drops (economic) is absent from it.

### 2d. Operations affected — the in-emergency safeguards (Articles 88, 95)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Legislature cannot be dissolved** / term extended (`EMOTHER_1`=1) | 32% | 42% | **42%** | 15% | 100% | **1** |
| **Constitution cannot be amended** (`EMOTHER_2`=1) | 14% | 15% | **15%** | 5% | 75% | **0** |
| "**All necessary measures**" may be taken (`EMOTHER_3`=1) | 12% | 0% | **0%** | 10% | 0% | **1** |
| Head of State may issue **emergency decrees** (`EMOTHER_4`=1) | 12% | 4% | **4%** | 15% | 0% | **1** |
| "**All operations as needed**" (`EMOTHER_5`=1) | 3% | 0% | **0%** | 5% | 0% | **0** |

**No-dissolution is the leading parliamentary-continuity safeguard — 42% EUw
(52%, 11/21, among the EU regimes that exist), `HU`=1.** The 11 EU adopters are
**Germany, Slovenia, Slovak Republic, Greece, Spain, Portugal, Poland, Estonia,
Romania, France, Bulgaria**. SKELETON Article 88 keeps it.

**Two hostile-witness findings sit in the Hungarian baseline, not in SKELETON.**
Hungary codes **`EMOTHER_3`=1 ("all necessary measures")** — a grant **0% of the
EU pool now carries** — and **`EMOTHER_4`=1 (executive emergency decrees)**, a
**4%-EUw rarity**. These are the open-ended 2011-text powers the first-pass file
(§3d.10, §4.3) and `hungarian-baseline.md` (§4, §6e) flag as the abuse vectors
(the 2020 *veszélyhelyzet* decree powers). **SKELETON Article 88 narrows both** —
measures must be "necessary to address the emergency … as permitted by Article 24,"
with the non-derogable floor and no-dissolution — moving Hungary off two patterns
the EU pool has effectively abandoned (§3c). The **amendment-freeze (`EMOTHER_2`)
is the mirror-image gap**: Hungary codes **0**, and SKELETON Article 95 (cross-
referenced into 87) **adds** it; at 15% EUw it is a minority cell, but durable
where adopted and standard among post-authoritarian peers (§3b, §4).

### 2e. War powers (Article 87, top tier)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Legislature declares war** (`WAR_4/5/6/7`) | 16% | 38% | **38%** | 10% | 75% | **1** |
| └ First (or only) Chamber declares war (`WAR_4`=1) | 11% | 27% | **26%** | 0% | 75% | **1** |
| Head of State declares war (`WAR_1`=1) | 40% | 50% | **50%** | 40% | 50% | 0 |
| Terrorism / public-security clause (`TERROR`=1) | 14% | 8% | **8%** | 20% | 25% | **2** |

**Hungary already vests the war declaration in the National Assembly (`WAR_4`=1,
`WARAP`=8 "no approval needed"), matching SKELETON Article 87's state-of-war
tier.** Legislature-declares-war is a **38%-EUw** pattern (26% via the First
Chamber alone); HoS-declares-war is more common (50% EUw) but is the executive-
heavy choice SKELETON deliberately avoids. The **terrorism clause is an 8%-EUw
rarity that Hungary does not carry (`TERROR`=2)** — consistent with SKELETON
having no separate terror tier and with the first-pass recommendation to absorb
the 2016 *terrorveszélyhelyzet* into the three-tier scheme (§3d).

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08, 09): for every `cowcode`, each variable's values
were walked in `year` order across all coded country-years (1789–2023); residual
codes (96/97/98) and blanks skipped; consecutive identical states collapsed; an
**adopt → explicit-deny transition counts as a repeal**. Two refinements proved
necessary here and are reported separately because a naïve transition count
**overstates** repeals for this topic:

- A **raw modern peer removal** is any within-current-`systid` adopt→deny
  transition at `year ≥ 1990` in an EU ∪ nEU ∪ cand system.
- A **genuine current repeal** keeps only those systems whose **current in-force
  value is the denied value** *and* which coded the provision earlier in the same
  system — excluding transient recodes that later reverted. This is the honest
  flip-flop test.

### 3a. The anchors — durable, spreading, zero genuine peer repeals

- **`EM` (existence of a regime): net +9 post-1990; zero genuine within-system
  peer repeals ever.** Netherlands and Luxembourg each *dipped* in coding and
  recovered (current value = 1); no EU/nEU/candidate has a current constitution
  that abandoned an emergency regime it once had. Anchor profile.
- **`EMRIGHTS` (rights may be limited): net +19 post-1990; zero genuine peer
  repeals** (Israel and South Korea dipped-and-recovered; the lone all-time
  within-system repeal, Moldova 1994→2003, is non-peer). Allowing calibrated
  rights-limitation in emergency — with a non-derogable floor — is durable and
  spreading.

### 3b. The continuity-and-freeze safeguards — spreading, below the flip-flop bar

- **`EMOTHER_1` (Legislature cannot be dissolved): net +15 post-1990. The raw
  count flags 5 modern within-system peer removals — France 1958, North Macedonia
  1991, Croatia 1991, Slovenia 1991, Lithuania 1992 — but three of them reverted:
  France (1→0→1), North Macedonia (1→0→1) and Slovenia (1→0→1) all code 1 again
  today.** On the genuine test only **Lithuania** (current value 0) actually
  dropped and kept it dropped; Croatia is the second non-reverting case but it
  never appears in the first-pass file's continuity list. **One genuine peer
  repeal is well below the ≥3-system flip-flop threshold; the safeguard is
  net-spreading and durable.** This is the topic's clearest example of why the
  genuine-repeal correction matters (caveat: a transition counter alone would
  have mislabelled a spreading safeguard as a contentious flip-flop).
- **`EMOTHER_2` (Constitution cannot be amended): net +15 post-1990; one genuine
  peer repeal (France, current value 0) plus non-peer Belize.** Durable where
  adopted and clearly spreading. CCP records the four current EU adopters as
  **Spain, Portugal, Poland, Lithuania** (15% EUw); the first-pass file's count
  of seven (adding Estonia, France, Romania) reflects amendment-article freezes
  CCP's emergency-module checkbox does not capture (caveat 3) — and France's
  genuine `EMOTHER_2` repeal shows it once *did* code it here. The honest reading:
  a durable, spreading, post-authoritarian-clustered minority, **not** a
  flip-flop.

### 3c. The executive-power provisions the peer pool has shed — Hungary still codes them

- **`EMOTHER_3` ("all necessary measures"): net +6 all-told but 0% of the EU pool
  carries it today, with two genuine peer repeals — France and Greece** both
  dropped the open-ended grant within their current systems. Hungary codes
  `EMOTHER_3`=1.
- **`EMOTHER_4` (Head-of-State emergency decrees): the one net-contracting safeguard
  in the topic — net −2 post-1990 — with two genuine peer repeals, France and
  Spain**, and only 4% EUw remaining. Hungary codes `EMOTHER_4`=1.
- Both are the open-ended 2011-text powers SKELETON Article 88 narrows (§2d).
  The data corroborate the first-pass "avoid the French-Art-16 / unconstrained-
  decree model" note (§3d.10) with live repeal signals: **the EU pool is moving
  away from exactly the two emergency powers the Hungarian baseline still holds.**

### 3d. War declaration and the terror clause

- **`WAR_4` (legislature declares war): net −10 post-1990, but zero genuine
  within-system peer repeals** — the contraction is entirely regime-replacement
  recoding (newer constitutions assigning war declaration elsewhere), not
  amendments-out of existing texts (Czech Republic dipped-and-recovered).
  Legislature-declares-war is **durable where kept**, which is the relevant fact
  for retaining Hungary's `WAR_4`=1.
- **`TERROR` (terrorism clause): net +20 post-1990 (spreading globally) but only
  8% EUw and one genuine peer repeal (Spain).** Spreading in the wider pool, rare
  among EU peers; SKELETON's omission of a terror tier is consistent with the EU
  rarity, not with the global trend — a point for the human reader to weigh, but
  the first-pass file's "absorb, don't add a tier" recommendation aligns with the
  EU evidence.

**Summary.** Every provision SKELETON *relies on* — the existence of a regime,
rights-limitation with a floor, no-dissolution, the amendment-freeze, and
legislature-declared war — is **durable where adopted with at most one genuine
peer repeal**, i.e. **no in-scope SKELETON choice is a ≥3-system contentious
flip-flop**. The genuine contractions in the topic (`EMOTHER_3`, `EMOTHER_4`) are
the open-ended executive powers SKELETON *removes* from the Hungarian baseline.

---

## 4. SKELETON design check

Scope: the four articles tagged `emergency-powers` — **87, 88, 89, 90**. Verdict
scale (per `_TEMPLATE.md` §5): **Mainstream** ≥ 50% EUw + stable; **Defensible
minority** 20–50% EUw + durable where adopted + a topic-file/DECISIONS argument;
**Outlier** < 20% EUw OR repealed in ≥ 3 systems. Every testable cell points to a
§2/§3 number; uncoded limbs are named explicitly. All four articles carry
`hungarian_baseline: partial`; the relevant prior decisions are the
2026-05-18 "Emergency powers" block and the 2026-05-28 entries on Articles 24, 42a
and 95 in `DECISIONS.md`.

### Article 87 — Declaration of states of exception

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A constitutional emergency regime exists at all | `EM`=1 **81% EUw**; `HU`=1 | net +9, zero genuine peer repeals (3a) | **Mainstream.** Only 5 EU states lack one (IE, AT, SE, IT, BE), and all rely on unusually strong institutional culture the first-pass file (§3c) says Hungary cannot assume. |
| **Three tiers**: war / emergency / natural disaster, each defined by law | tier *count* uncoded (caveat 4); triggers: war `EMCOND_1` **57% EUw**, internal security `EMCOND_2` 26%, disaster `EMCOND_3` 23%, threat-to-system `EMCOND_6` 16%; economic `EMCOND_5` **0% EU**, `HU`=0 | trigger conditions track `EM` durability | **Mainstream on substance.** Every substantive trigger SKELETON keeps is in the EU pool; the one it omits (economic emergency) is coded by **0% of the EU pool**. The consolidation from six named categories to three is **not testable** in CCP and rests on first-pass §3d.1. |
| **National Assembly declares** (President may declare temporarily, confirmed in 15 days) | literal `EMDECL`∈{5,6,7} **7% EUw**, BUT legislature **declares-or-approves 60% EUw / 76% of regimes** (caveat 1); `EMAPPR_5` 46% EUw; `HU`=`EMDECL`5 | declaration role tracks `EM`; no genuine peer repeals | **Mainstream — once the single-declarer flattening is corrected.** Spain, Greece, Portugal, Poland, Slovenia all pair an executive declarer with First-Chamber approval; SKELETON's parliamentary-primary design is the democratically strongest variant of the 60%-EUw norm (first-pass §1b). **Hostile-witness:** the literal `EMDECL`=5 cell *is* a 7%-EUw rarity, and a reader who trusts the raw cell would call it an Outlier — caveat 1 is doing real work here. |
| **Two-thirds majority** to declare | **uncoded** — no declaration-supermajority variable | — | **Not testable, and unusually demanding.** The peer qualified-majority comparators are *lower*: Greece three-fifths, Slovakia three-fifths (war), Spain absolute majority (siege) (first-pass §2). A flat two-thirds for *every* declaration is stricter than any coded peer threshold; the President-fallback mitigates the speed cost, but the bar's height is a drafting judgement to flag, not a prevalence finding. |
| President's **temporary** declaration, **15-day** confirmation | executive-declares-with-legislative-ratification = `EMAPPR_5/6/7` **46–60% EUw**; the 15-day window itself **uncoded** | — | **Mainstream mechanism, uncoded calibration.** Fast executive declaration subject to prompt parliamentary confirmation is the EU default (first-pass §1b); the specific 15-day figure is a drafting choice CCP cannot test. |

### Article 88 — Powers during a state of exception

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government may take **measures limiting rights as permitted by Article 24** | `EMRIGHTS`=1 **69% EUw**; `HU`=1 | net +19, zero genuine peer repeals (3a) | **Mainstream.** Calibrated rights-limitation in emergency is the EU norm (86% among the regimes that exist); three EU regimes bar it outright (LU, DK, FR). |
| **Non-derogable rights may not be suspended** | **uncoded** in the emergency module; `EMRIGHTS` records only that limitation exists, never the floor | — | **Not testable here; settled elsewhere.** The floor is Article 24's (DECISIONS 2026-05-28, the ECHR Art 15(2) + Charter Art 4 cluster), already aligned with post-1990 EU peers per first-pass §1d. |
| **National Assembly may not be dissolved** | `EMOTHER_1`=1 **42% EUw** (52%, 11/21, among regimes); `HU`=1 | net +15; **one** genuine peer repeal (Lithuania); three apparent removals reverted (3b) | **Defensible minority bordering Mainstream.** Below 50% pool-wide but the majority safeguard *among regimes that exist*, durable and spreading, named in DECISIONS 2026-05-18, and the standard abuse-resistance device (first-pass §1c, §3a.5). Hungary already carries it. |
| (implicit) narrowing away from Hungary's open-ended powers | `EMOTHER_3` ("all necessary measures") **0% EU**, `HU`=1; `EMOTHER_4` (HoS decrees) **4% EU**, `HU`=1 | `EMOTHER_3` two genuine peer repeals; `EMOTHER_4` **net −2**, two genuine peer repeals (3c) | **SKELETON improves on the baseline.** The two open-ended powers Hungary still codes are at/near 0–4% EUw and actively contracting; Article 88's "necessary … as permitted by Article 24" formulation removes them. **Hostile-witness:** this is a *departure from the Hungarian baseline*, correctly surfaced — the baseline, not SKELETON, is the Outlier. |

### Article 89 — Limitations and oversight during a state of exception

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Constitutional Court keeps full jurisdiction**; emergency measures are **subject to judicial review** | **uncoded** — no variable for in-emergency judicial review or court continuity; `EMAPPR_8` (Constitutional Council *approves*) is a different concept and codes **0 across N** | — | **Not testable — and ahead of the peer pool.** First-pass §1f is the governing evidence: explicit judicial-review clauses for emergency acts are *rare* in peer texts (Germany Art 115g is the closest), so a Hungarian draft that writes this in is doing something slightly ahead of the pool rather than borrowing. DECISIONS 2026-05-18 makes it the keystone safeguard. Its CCP-invisibility is a coding gap, **not** evidence against it — exactly as with the elections-pass-2 boundary-commission finding. |

### Article 90 — Termination of states of exception

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Terminates on **expiry of term**, NA decision, or when conditions cease; **measures lapse on termination** | **uncoded** — CCP v5 has no duration, renewal-cap, or termination variable (caveat 2; EM-module v185/v188 absent) | — | **Not testable.** Time-boxing and renewal are the first-pass file's single most emphasised safeguard (§1c.2, §3a.2: a 15-day EU-median first period, renewal cycles), and `hungarian-baseline.md` §4/§6e flags "shorter time limits" as the specific fix the 2022 reform still needs. CCP can neither confirm nor rebut prevalence; the first-pass file governs, and the clause is high-value. |

**Overall.** **No in-scope SKELETON choice is an Outlier on the evidence.** The
existence of the regime, rights-limitation, the substantive triggers and the war
tier are **Mainstream**; the National-Assembly-declares choice is **Mainstream
once the single-declarer flattening is corrected** (60% EUw legislative
involvement, not the 7% literal cell); no-dissolution is a **Defensible minority
bordering Mainstream**. The two genuine departures are *improvements on the
Hungarian baseline* — Article 88 strips the open-ended `EMOTHER_3`/`EMOTHER_4`
powers the EU pool has shed. **The two clauses to put before the human reader are
both about height and calibration, not prevalence:** (i) Article 87's **flat
two-thirds declaration threshold**, which is *stricter* than any coded peer bar
(Greece/Slovakia 3/5, Spain absolute majority) and is uncoded; and (ii) the
**entire Article 89–90 abuse-resistance layer** (judicial review, duration caps,
amendment-freeze) which is **CCP-invisible** and therefore rests wholly on the
first-pass file — where it is rated among the highest-value clauses in the corpus.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON
article covers**. Running the in-force EU pool against Part XIV:

**Patterns ≥ 66% EUw that ARE already covered (no action):** a state-of-emergency
regime (`EM` 81% EUw → Art 87); rights-limitation with a floor (`EMRIGHTS` 69%
EUw → Art 88 + Art 24); armed forces named (`MILITARY` 100% EUw → Art 86); HoS
commander-in-chief (`COMCHIEF` 76% EUw → Art 86 "civilian command" + the
executive articles). **CCP surfaces no ≥ 66%-EUw emergency pattern that SKELETON
omits.** The one marginal item:

1. **Explicit commander-in-chief designation (`COMCHIEF`=1, 76% EUw).** SKELETON
   Article 86 states the armed forces are "subject to civilian command" but does
   not *name* the commander-in-chief; 20 of 26 EU constitutions designate one
   (the Head of State in the large majority). Hungary codes `COMCHIEF`=1.
   **Abuse-resistance test (PLAN §7):** naming a *ceremonial* HoS as
   commander-in-chief under civilian/parliamentary control is benign and is the
   peer norm. **Recommendation: *defer to human* —** either name the
   commander-in-chief in Article 86 (or the President-powers article) for
   completeness, or record that "civilian command" is deliberately left to the
   executive articles. Minor.

**Below the bar, but surfaced for the human reader (hostile-witness):**

- **Amendment-freeze during emergency (`EMOTHER_2` 15% EUw, `HU`=0).** Below the
  66% bar and a pool-wide minority, but **durable and spreading (net +15, one
  genuine peer repeal)** and standard among post-authoritarian peers (ES, PT, PL,
  LT coded; EE/FR/RO per first-pass text-reading). SKELETON **already adds it** via
  Article 95 (cross-referenced into 87) and DECISIONS 2026-05-28. No new action —
  but the §2d/§3b cells are the quantitative warrant for that pre-made choice, and
  the move takes Hungary **0 → 1**, closing a real baseline gap.
- **Electoral moratorium around an emergency** (first-pass §3a.7, the Polish
  90-day post-emergency ban). **CCP-invisible** — there is no emergency-electoral-
  timing variable — and it is an *elections* clause (topic 09, Article 75/76),
  not an emergency-module one. Flagged here only so the cross-cutting safeguard is
  not lost between topics.

**What SKELETON already does well and should not lose:** the **Article 89–90
abuse-resistance layer** (Constitutional Court review during emergency, duration
caps with renewal, measures-lapse-on-termination) is **CCP-invisible** — its
absence from §2/§3 is a coding gap, not evidence against it, and the first-pass
file rates these among the strongest clauses in the corpus.

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or
CROSS-REFS (per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 87 — National-Assembly declaration vs. the EU coding picture.** Record
  that the literal "legislature declares" cell is a 7%-EUw rarity *only because*
  CCP codes one primary declarer; the honest metric, legislature *declares or
  approves*, is **60% EUw / 76% of EU regimes** (Spain, Greece, Portugal, Poland,
  Slovenia all pair an executive declarer with First-Chamber approval). The choice
  is Mainstream; the caveat should be on the record so a future reader does not
  mistake `EMDECL`=5's rarity for an Outlier.
- **Article 87 — two-thirds declaration threshold.** Note that a flat two-thirds
  bar for *every* declaration is **stricter than any coded peer threshold**
  (Greece/Slovakia three-fifths, Spain absolute majority) and is uncoded by CCP.
  Record the deliberate choice and its rationale (the President-fallback offsets
  the speed cost), since it departs upward from the peer qualified-majority norm.
- **Article 88 — narrowing the open-ended baseline powers.** Record that the
  Hungarian baseline codes `EMOTHER_3`=1 ("all necessary measures", **0% EU**) and
  `EMOTHER_4`=1 (HoS emergency decrees, **4% EU, net −2 contracting**), and that
  Article 88's "necessary … as permitted by Article 24" formulation deliberately
  removes both — i.e. the departure from the 2011 text is evidence-backed.
- **Articles 89–90 — CCP-invisible safeguards.** Note that judicial review during
  emergency (Art 89), duration caps and renewal limits (Art 90), and the
  amendment-freeze (`EMOTHER_2`, Art 95) are either uncoded or minority cells, and
  that the project adopts them on first-pass and abuse-resistance grounds rather
  than prevalence — consistent with DECISIONS 2026-05-18 making Constitutional
  Court continuity the keystone.

**Possible SKELETON.md edits to propose (do not apply):**

- Consider whether **Article 86** (or the President-powers article) should *name*
  the commander-in-chief (`COMCHIEF` 76% EUw), or record that "civilian command"
  is intentionally left to the executive articles (the §5.1 candidate).
- No edit is warranted on prevalence/durability grounds for the substance of
  Articles 87, 88, 89 or 90. The **two items for the human reader are the
  two-thirds declaration threshold (unusually high, uncoded) and the
  CCP-invisible Article 89–90 safeguard layer** — both judgement calls the data
  can frame but not settle.

**No contentious flip-flop exists** in the in-scope variables: the raw `EMOTHER_1`
signal (5 modern peer removals) dissolves to **one genuine peer repeal
(Lithuania)** once reverted recodes are excluded (§3b), and the only genuinely
contracting provisions (`EMOTHER_3`, `EMOTHER_4`) are the open-ended powers
SKELETON **removes**, not ones it keeps.

---

*Pass-2 session 10. The coded surface is good on the emergency *frame* —
existence of a regime, who declares/approves, the trigger conditions, rights-
limitation, no-dissolution and war powers — but blind on exactly the
abuse-resistance *machinery* (judicial review during emergency, maximum duration
and renewal, the supermajority and confirmation thresholds, the non-derogable
floor) that the first-pass file and PLAN §7 treat as the heart of Articles 87–90.
For those, the weight of evidence remains in `research/topics/emergency-powers.md`.
The next phases in `PLAN.md` §8 that touch this material are the rights pass-2's
non-derogable floor (Article 24) and the amendment-procedures pass-2's
no-amendment-during-exception lock (Article 95).*

# Topic 04 — Structure of Government / Separation of Powers (pass 2)

*Quantitative complement to `research/topics/structure-of-government-separation-of-powers.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, Weimar Germany 1945, the pre-1871 German
principalities, Great Colombia 1830, Republic of Vietnam 1975, etc.). Dropping
those 15 leaves **N = 200 in-force constitutions** — the same denominator the
topic-01 and topic-03 pass-2 files use.

Three pools are tracked, derived from `research/country-weights.md`: **EU** (the
26 members = top-26 by composite score), **nEU** (the 20 non-EU democracies in
ranks 27–50), **cand** (4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

**A denominator caveat specific to this topic.** The executive / legislature /
judiciary "Form and Structure" block is **uncoded for 14 of the 200**
in-force constitutions (Abkhazia, Burkina Faso, Burundi, Kyrgyz Republic, Mali,
Oman, San Marino, Somalia, South Ossetia, South Sudan, Syria, Tunisia,
Turkmenistan, Uzbekistan — transitional or authoritarian texts). All 14 are
**outside the peer-50**, so the EU / EUw / nEU / cand rates below are over a
fully-coded pool. Only the **raw** column is diluted: it is computed over N = 200,
so for these structural variables it understates the *coded* prevalence (base 186)
by up to ~7 points. Verdicts use EUw, which is unaffected.

Most variables are `1 = Yes / 2 = No` with `90 = left to ordinary law`,
`96 = other`, `97/98 = undetermined/not specified`; richer schemes are noted per
variable. Rates count only the substantive "adopted" value(s); the residual
codes fall into the denominator but not the numerator.

**The coding caveat that dominates this topic.** CCP codes *institutional
mechanics* (how the executive is selected, whether the legislature can dismiss
the government, which court interprets the constitution) far better than it codes
*principles*. There is **no variable** for a separation-of-powers clause, a
constitutional-supremacy clause, popular sovereignty, a countersignature
requirement, a free legislative mandate, or the **constructive** variant of
no-confidence. The single most important architectural choices of Articles 1, 2,
3, 50 are therefore **invisible to CCP** and must continue to rest on the
first-pass file. What CCP *can* test — the parliamentary-republic machinery, the
mode of presidential selection, no-confidence, the constitutional court — it
tests well, and several of those produce sharp, decision-relevant numbers.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). Sections used:
**Executive → Form and Structure (23), Head of State (24–32), Head of Government
(33–39), Cabinet (42–43)**; **Legislature → Form and Structure (52), First
Chamber (53), Removal/Oversight (63–65), Legislation (66–68), Special Legislation
(69)**; **Judiciary → Form and Structure (73–74), Membership (96–97), Judicial
Review (93–94)**; **Basic Principles (17–18)**.

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[EXECINDP]` | v83 | Executive Form/Structure (23) | 1 explicit exec-independence decl / 2 No (instructions: a "division of powers" reference ≠ Yes) | 1 |
| `[EXECNUM]` | v84 | Executive Form/Structure (23) | 1 "0" / 2 "one executive" / 3 "two executives" | 1, 52 |
| `[HOSHOG]`/`[HOSID]`/`[HOGID]` | v85–87 | Head of State (24) | which executive is HoS / HoG | 47, 52 |
| `[HOSELECT]` | v89 | Head of State (25) | 1 hereditary / 2 elected by citizens / **3 elected by elite group** (legislature counts as 3) / 96 other | 47 |
| `[HOSTERM]` | v92 | Head of State (26) | term length in years (0 = unspecified; 100 = monarch/no limit) | 47 |
| `[HOSDEC]` | v114 | Head of State (31) | 1 HoS has decree power / 2 No | 49 |
| `[HOSPARD]` | v119 | Head of State (32) | 1 HoS has pardon power / 2 No | 49 |
| `[OATH]` | v53 | Basic Principles (18) | 1 office-holders swear to uphold the constitution / 2 No | 47 |
| `[HOGELECT]` | v122 | Head of Government (33) | 1 hereditary / 2 by citizens / 3 by elite group / **4 appointed (multi-body, incl. legislature + another organ)** | 52 |
| `[HOGDISS]` | v131 | Head of Government (36) | 1 provisions to dismiss HoG (incl. no-confidence) / 2 No | 45, 52 |
| `[HOGDCOND_1]` | v132 | Head of Government (37) | checkbox: HoG dismissable on "general dissatisfaction / no confidence" | 45 |
| `[CABINET]` | v163 | Cabinet (42) | 1 cabinet/ministers mentioned / 2 No | 52 |
| `[CABCOLL]` | v166 | Cabinet (43) | 1 individual / 2 collective / 3 either / 4 collective except HoG | 45, 52 |
| `[LEGISL]` | v190 | Legislature Form (52) | 1 a central representative body exists / 2 No | 37 |
| `[HOUSENUM]` | v191 | Legislature Form (52) | 2 **unicameral** / 3 **bicameral** | 37 |
| `[LHSEATS]` | v199 | First Chamber (53) | seat count (open-ended; "0" = not fixed in the constitution) | 37 |
| `[LHLEGIS]` | v200 | First Chamber (53) | 1 first/only chamber may legislate / 2 No | 37 |
| `[LEGDISS]` | v255 | Removal/Replacement (63) | who may dissolve the legislature (1 HoS … 5 itself / 98 nobody-specified) | 49 |
| `[INTEXEC]` | v261 | Oversight Powers (65) | 1 call executive to report / 2 must report / 3 both / 4 neither | 45 |
| `[INVEXE]` | v262 | Oversight Powers (65) | 1 legislature may investigate executive / 2 No | 45 |
| `[LEGAPP]` | v270 | Legislation (66) | who promulgates/may reject a passed bill (1 HoS … 5 no approval needed) | 49 |
| `[OVERRIDE]` | v273 | Legislation (68) | 1 a veto can be overridden | 49 |
| `[LEGSUPR]` | v264 | Legislation (66) | 1 a supermajority is needed for **some** legislation | 42a |
| `[SPECLEG_1]` | v276 | Special Legislation (69) | checkbox: the constitution provides for **Organic Law** | 42a |
| `[JUDIND]` | v310 | Judiciary Form (74) | 1 explicit declaration of judicial independence / 2 No | 59 |
| `[LEVJUD]` | v308 | Judiciary Form (73) | 1 top court only / 2 supreme + courts by law / 3 supreme + specified courts / 4 other, no supreme | 37, 59 |
| `[JUDCRTS_2]` | v309 | Judiciary Form (73) | checkbox: the constitution provides for a **constitutional court** | 3, 59 |
| `[JUDFIN]` | v312 | Judiciary Form (74) | 1 highest ordinary court's decisions are final | 59 |
| `[JUDSAL]` | v382 | Judiciary Membership (96) | 1 judicial salaries explicitly protected | 59 |
| `[JUDRETIR]` | v383 | Judiciary Membership (97) | 1 supreme / 2 ordinary / 3 both / 4 neither: mandatory retirement age | 59 |
| `[INTERP_2]` | v362 | Judicial Review (93) | checkbox: the **Constitutional Court/Council** interprets the constitution | 3 |
| `[UNCONPER]` | v363 | Judicial Review (94) | court majority to void legislation (2 majority / 3 3/5 / 4 2/3 / 90 left to law) | 3 |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; revisited in §4/§6):

- **An explicit separation-of-powers clause** (Articles 1, 3). `EXECINDP` is the
  nearest, but its codebook instructions *exclude* a "division of powers"
  reference (printed p.23), so it measures something else (a declaration that the
  executive organ is independent) and sits at **7% EUw** (§2a). **Not testable.**
- **Popular sovereignty / "all authority emanates from the People"** (Article 2's
  core). No `SOVEREIGNTY` variable; same gap topic-01 pass-2 recorded. `DEMOC`
  (85% EUw, topic 01) is the only adjacent proxy.
- **Constitutional-supremacy clause** (Article 3, "this Constitution is the
  supreme law … acts inconsistent with it have no force"). Not coded. The
  constitutional-review machinery (`JUDCRTS_2`, `INTERP_2`, `UNCONPER`) is the
  only quantifiable proxy.
- **The countersignature requirement** (Article 50). **Zero** codebook hits for
  "countersign". **Entirely untestable** — Article 50 rests on first-pass §8c.
- **A free legislative mandate** (Article 37, "members exercise their mandate
  freely"). Not coded.
- **The *constructive* variant of no-confidence** (Article 45's cross-reference
  to Article 56). CCP codes *whether* the government can be dismissed
  (`HOGDISS`) and *on what ground* (`HOGDCOND_1`), but not whether removal
  requires the simultaneous election of a successor. The mechanism the first-pass
  file calls "the single most important structural mechanism in the peer set" is
  invisible here.
- **Conditions / limits on dissolution** (Article 46; cross-referenced by 49).
  `LEGDISS` codes *who* may dissolve, not the free-vs-conditional distinction the
  first-pass file (§6) treats as the keystone check.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200
(see the §0 denominator caveat — 14 are uncoded on the structural block);
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the EU-26;
`nEU` (n = 20) and `cand` (n = 4) are raw. `HU` = Hungary's coded value.

### 2a. The form of government (Articles 1, 52)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Two executives — dual-executive structure (`EXECNUM`=3) | 66% | 92% | **92%** | 45% | 100% | 3 |
| Single executive (`EXECNUM`=2) | 26% | 8% | **8%** | 55% | 0% | — |
| Cabinet / ministers named (`CABINET`=1) | 92% | 100% | **100%** | 90% | 100% | 1 |
| Cabinet collectively responsible — any (`CABCOLL`∈2,3,4) | 66% | 88% | **89%** | 55% | 75% | 3 |
| Hereditary head of state — monarchy (`HOSELECT`=1) | 14% | 23% | **23%** | 25% | 0% | — |
| Explicit executive-independence declaration (`EXECINDP`=1) | 10% | 8% | **7%** | 10% | 0% | 2 |

The EU is **overwhelmingly the dual-executive parliamentary family**: 92% EUw
specify two executives (a head of state plus a head of government), only 8% a
single executive. 6 of the 26 EU members are monarchies (`HOSELECT`=1: Belgium,
Denmark, Luxembourg, Netherlands, Spain, Sweden); the other **20 are republics** —
the pool Article 47 should be measured against. `EXECINDP` is **not** a
separation-of-powers proxy (§1 note): only 7% EUw, and Hungary itself codes `2`.

### 2b. Selection of the head of state (Article 47)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoS **directly** elected by citizens (`HOSELECT`=2) | 48% | 50% | **50%** | 40% | 100% | — |
| HoS **indirectly** elected by an elite group / legislature (`HOSELECT`=3) | 26% | 27% | **27%** | 30% | 0% | **3** |
| └ *among the 20 EU republics:* **indirect** (`HOSELECT`=3) | — | 35% | **35%** | 40% | 0% | 3 |
| └ *among the 20 EU republics:* **direct** (`HOSELECT`=2) | — | 65% | **65%** | 53% | 100% | — |
| HoS term length = 5 years (`HOSTERM`=5) | — | — | **~75%** of EU presidencies | — | — | 5 |
| Office-holders swear to uphold the constitution (`OATH`=1) | 80% | 92% | **93%** | 80% | 100% | 96* |

The decision-relevant cell is the second block. Among the **20 EU republics**,
**indirect election is a 35%-EUw minority**; direct election is the 65% majority.
The 7 EU republics CCP codes as electing the head of state indirectly are the
**Czech Republic, Estonia, Germany, Greece, Italy, Latvia, Malta**. *Hostile-
witness caveat:* the **Czech** code is stale — CCP still records `HOSELECT`=3 in
its 2023 row even though the Czech Republic switched to **direct** election in
2012/2013, so the true count of indirect EU republics is **six**, making indirect
election an even smaller minority. Hungary's design (`HOSELECT`=3, election by
the National Assembly) sits with **Germany, Italy, Greece, Estonia, Latvia,
Malta** — the stable ceremonial-president cluster. The **5-year term** is the EU
norm: the EU real-term median is 5 and roughly three-quarters of EU presidencies
serve exactly 5 years. \*`HU OATH=96` = Hungary *has* a presidential oath but CCP
codes its form "other".

### 2c. Head-of-state powers (Article 49)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoS promulgates / may reject passed legislation (`LEGAPP`=1) | 74% | 77% | **76%** | 75% | 100% | 1 |
| └ that veto can be overridden (`OVERRIDE`=1) | 58% | 58% | **56%** | 60% | 100% | 1 |
| HoS has the power to pardon (`HOSPARD`=1) | 83% | 96% | **96%** | 70% | 75% | 1 |
| HoS is the organ that may dissolve the legislature (`LEGDISS`=1) | 56% | 85% | **85%** | 50% | 50% | 1 |
| HoS has **decree power** (`HOSDEC`=1) | 52% | 58% | **56%** | 60% | 0% | 1 |

Promulgation (76% EUw), pardon (96% EUw) and formal dissolution authority (85%
EUw) are the standard codified presidential powers — exactly the SKELETON Art 49
list. **`HOSDEC` is the hostile-witness item**: 56% EUw of constitutions give the
head of state *some* decree power, and Hungary's current text codes `1` — but
SKELETON Art 49 deliberately **omits** a general presidential decree power, which
§3 shows is the right call (decree power is the most-stripped HoS power in the
modern peer set).

### 2d. The government and its accountability (Articles 45, 52)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Government / HoG is dismissable (`HOGDISS`=1) | 64% | 88% | **88%** | 40% | 100% | 1 |
| └ on "general dissatisfaction / no confidence" (`HOGDCOND_1`=1) | 53% | 81% | **80%** | 35% | 75% | 1 |
| HoG appointed via a multi-body process incl. legislature (`HOGELECT`=4) | 58% | 88% | **88%** | 30% | 100% | 4 |
| Legislature interpellates / executive must report (`INTEXEC`∈1,2,3) | 64% | 81% | **80%** | 70% | 100% | 1 |
| Legislature may investigate the executive (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | 98 |

Parliamentary accountability is **mainstream and EU-concentrated**: 88% EUw allow
the legislature to dismiss the government, 80% EUw on a no-confidence ground, 80%
EUw provide interpellation/reporting. The nEU column (35–40%) shows these are
*parliamentary-system* markers — they thin out in the presidential non-EU pool,
confirming that Hungary's design choices cluster with its peer family. Hungary
codes `INVEXE=98` (committee-of-inquiry power not in its current constitutional
text), which SKELETON Art 41/45 supplies.

### 2e. The legislature (Article 37)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| A representative legislature exists (`LEGISL`=1) | 93% | 100% | **100%** | 100% | 100% | 1 |
| **Unicameral** (`HOUSENUM`=2) | 52% | 50% | **51%** | 40% | 100% | 2 |
| **Bicameral** (`HOUSENUM`=3) | 41% | 50% | **49%** | 60% | 0% | — |
| First / only chamber may legislate (`LHLEGIS`=1) | 92% | 100% | **100%** | 100% | 100% | 1 |
| Constitution **fixes a specific seat count** (`LHSEATS` = a number) | 50% | 62% | **61%** | 45% | 75% | 0\* |

Unicameral vs bicameral is a near-coin-flip in the EU (51% vs 49% EUw), so
Hungary's unicameralism is squarely defensible on prevalence alone, and §3 shows
the *modern* movement among peer unitary democracies runs toward unicameral.
**Fixing the seat number in the constitution is the EU majority practice** (61%
EUw; 16 EU states do it: Belgium, Bulgaria, Cyprus, Czech Republic, Denmark,
Estonia, Finland, Italy, Latvia, Lithuania, Luxembourg, Netherlands, Poland,
Slovakia, Slovenia, Sweden). \*`HU LHSEATS=0`: Hungary's current text does **not**
fix the count — SKELETON Art 37's "one hundred and ninety-nine members" is a move
*toward* the EU norm, not away from it.

### 2f. Cardinal / organic legislation (Article 42a)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Constitution provides for **Organic Law** (`SPECLEG_1`=1) | 24% | 31% | **29%** | 5% | 0% | 1 |
| A supermajority is needed for some legislation (`LEGSUPR`=1) | 17% | 31% | **31%** | 20% | 50% | 98 |

The organic-law mechanism is a **29%-EUw minority** confined almost entirely to
the EU/Romance-law tradition: the 8 EU adopters are **Croatia, France, Italy,
Lithuania, Portugal, Romania, Spain, Sweden**. Hungary codes `SPECLEG_1=1` (its
cardinal Acts register as Organic Law). *Important coding limit:* `SPECLEG_1`
records only that the category **exists**, not its **breadth** — and breadth is
the entire abuse-resistance question for Article 42a. The closed-list narrowing
the SKELETON adopts is invisible to this variable (see §4). Hungary's
supermajority-for-cardinal-laws is captured by `SPECLEG_1`, not by `LEGSUPR`
(`HU LEGSUPR=98`).

### 2g. Judiciary and constitutional review (Articles 3, 59)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Explicit declaration of judicial independence (`JUDIND`=1) | 75% | 81% | **80%** | 55% | 100% | 1 |
| Constitution provides a **constitutional court** (`JUDCRTS_2`=1) | 42% | 77% | **76%** | 15% | 100% | 1 |
| The constitutional court **interprets** the constitution (`INTERP_2`=1) | 44% | 77% | **76%** | 15% | 100% | 1 |
| Court structure: supreme + specified other courts (`LEVJUD`=3) | 57% | 54% | **54%** | 50% | 25% | 2 |
| Mandatory judicial retirement age (`JUDRETIR`∈1,2,3) | 32% | 38% | **38%** | 40% | 50% | 3 |
| Judicial salaries explicitly protected (`JUDSAL`=1) | 26% | 12% | **11%** | 55% | 0% | 2 |
| Highest ordinary court's decisions final (`JUDFIN`=1) | 26% | 8% | **9%** | 35% | 50% | 98 |

Judicial independence (80% EUw) and a **centralised constitutional court** (76%
EUw, with the court as constitutional interpreter, also 76% EUw) are the EU
mainstream — and the nEU column (15%) shows the Kelsenian constitutional court is
specifically a *European* institution. The contrast with the Netherlands-style
prohibition on review (first-pass §7a) is visible in the data: even in the EU,
24% of the weighted pool does **not** code a constitutional court (the
diffuse-review and parliamentary-supremacy states). `JUDSAL` (11% EUw) and
`JUDFIN` (9% EUw) confirm the first-pass observation that most EU constitutions
leave salary protection and finality to ordinary law — a point relevant to how
much Article 59/61 detail belongs in the text.

---

## 3. Provision durability (chronology evidence)

Method: for every `cowcode`, each variable's values were walked in `year` order
across all coded country-years (1789–2023); residual codes (`90/96/97/98/NA`)
were skipped; consecutive identical states collapsed; an **adopt→explicit-deny
transition counts as a repeal**. Transitions are tagged **(W)** when they occur
inside the *same* `systid` as the country's currently-in-force constitution — a
genuine within-system amendment-out, the strongest fragility signal. As topics 01
and 03 found, raw all-time churn is dominated by 19th-century and post-communist
*regime replacement*; the decision-relevant slices are (a) within-current-system
stability, (b) modern (W) removals among **peers**, (c) directional switches in
the categorical structural variables, and (d) what is spreading now.

### 3a. Stability within the currently-in-force constitution (adopters only)

| Provision | in-force adopters | changed within current system | of which modern (≥1990) |
|---|---:|---:|---:|
| Legislation requires approval/promulgation (`LEGAPP`) | 152 | **0** | 0 |
| Cabinet / ministers (`CABINET`) | 183 | **0** | 0 |
| HoS pardon (`HOSPARD`) | 166 | 6 | 2 |
| Oath to the constitution (`OATH`) | 159 | 5 | 3 |
| Judicial independence (`JUDIND`) | 150 | 3 | 1 |
| Government dismissable (`HOGDISS`) | 127 | 3 | 1 |
| No-confidence ground (`HOGDCOND_1`) | 106 | 10 | 8 |
| Constitutional court (`JUDCRTS_2`) | 85 | 9 | 7 |
| Const. court interprets (`INTERP_2`) | 88 | 7 | 5 |
| Organic law (`SPECLEG_1`) | 48 | 7 | 4 |
| HoS **decree power** (`HOSDEC`) | 104 | **14** | **9** |
| Executive-independence declaration (`EXECINDP`) | 19 | 6 | 5 |

Read-out: **promulgation, the cabinet, the pardon power, the oath, judicial
independence, and government-dismissability are durable** — rarely amended out
once written. `HOSDEC` is the conspicuous churner (14 within-system changes, 9
modern); see §3b.

### 3b. Modern within-still-in-force-system removals — peer focus (hostile-witness)

The crucial finding is **what peers have and have not deleted**.

- **Constitutional court (`JUDCRTS_2`) and constitutional interpretation
  (`INTERP_2`): zero peer removals.** All 7 modern (W) drops are non-peers
  (Central African Republic 2023, Comoros 2018, Côte d'Ivoire 2016, Grenada 1991,
  Rwanda 2003, Yemen 1991, Zambia 1991). **No EU, non-EU democracy, or candidate
  has ever amended its constitutional court out of its current constitution.**
  This is the strongest positive in the topic for Articles 3 and 59.
- **Judicial independence (`JUDIND`): zero peer removals** (the only within-system
  drop is Vietnam 1992). **Government-dismissability (`HOGDISS`): zero peer
  removals** (only Comoros 2018). **Organic law (`SPECLEG_1`): zero peer
  removals** (Albania 1998, Bolivia 2009, Cape Verde 1999, Laos 1991 only).
- **HoS decree power (`HOSDEC`) — the one place peers have actively stripped a
  presidential power within their current systems: Latvia 1991 (W), Poland 1997
  (W), Montenegro 2007 (W), Ukraine 2004 (W).** The modern current is to *remove*
  presidential decree authority, and the variable is net-negative post-1990
  (§3d). SKELETON Art 49 omitting general decree power is therefore both the
  majority static position's *trend-aligned* refinement and a direct
  abuse-resistance gain.
- **No-confidence ground (`HOGDCOND_1`) — Poland 1997 (W) and Ukraine 1996 (W)
  appear as "drops," but these are almost certainly *strengthening* recodes, not
  removals.** Poland 1997 introduced the **constructive** vote of no confidence,
  which is *more* restrictive than "general dissatisfaction," so the checkbox for
  "dismissal is fairly unrestricted" correctly flips off. The underlying
  no-confidence power was retained (Poland still codes `HOGDISS`=1). Treat as a
  coding artifact of the move to constructive no-confidence — which is exactly the
  mechanism SKELETON Art 56 adopts.

### 3c. Directional switches in the categorical structural variables (peers)

These are the variables where a "flip" is a genuine design change, not an
add/drop.

**Head-of-state selection (`HOSELECT`) — the modern current runs toward DIRECT
election.** Post-1990, **27 constitutions worldwide switched toward direct
presidential election and only 8 toward indirect.** Among peers the within-system
or new-system moves *to direct* were **Bulgaria 1991, Romania 1991, Lithuania
1992, Poland 1992, Finland 1981** (and non-EU **Taiwan 1992, South Korea 1987**);
the Czech Republic and Slovakia likewise moved to direct election (2012, 1999),
though CCP's Czech row lags (§2b). The **only** peer move *toward* indirect
election was **Estonia 1992**. This is the central hostile-witness fact for
Article 47: Hungary's indirect-election choice is not only a 35%-EUw minority
(§2b) but runs **against** the dominant post-1990 direction of travel. It remains
defensible — every *ceremonial-president* parliamentary republic (Germany, Italy,
Greece, Estonia, Latvia, Malta) keeps indirect election and none has reversed —
but the drafter is choosing the trend-bucking option for a principled reason
(rival-mandate avoidance; DECISIONS 2026-05-18, first-pass §4a), not the
comparative default.

**Cameral structure (`HOUSENUM`) — peer unitary democracies trend toward
UNICAMERAL.** The within-system moves *to unicameral* among peers were **Denmark
1953, Estonia 1992, Croatia 2001, Norway 2007** (and non-EU **Taiwan 2005**;
Sweden's 1970 abolition predates its current 1974 system). *Hostile-witness
balance:* counting **all** constitutions, post-1990 moves ran 41 *toward
bicameral* against 21 *toward unicameral* — but that bicameral wave is almost
entirely **new presidential/federalising systems** in Africa, Asia and the
Middle East adding senates, not established unitary democracies. Within Hungary's
peer family the signal is unambiguous and one-directional: **no peer unitary
democracy has added a second chamber in the modern period**, and several have
removed one. Hungary's unicameralism (51% EUw, §2e) is safe.

**Executive structure (`EXECNUM`).** Recent peer moves are *into* the
dual-executive column (Netherlands 2002, Belgium 1970, Italy 1947 within their
current systems) or are coding refinements; no peer has collapsed to a single
executive in the modern period. The parliamentary dual executive (92% EUw) is
stable.

### 3d. What is spreading (post-1990 gross additions)

| Provision | constitutions adding post-1990 |
|---|---:|
| Constitutional court (`JUDCRTS_2`) | **+46** |
| Const. court interprets the constitution (`INTERP_2`) | +45 |
| Organic law (`SPECLEG_1`) | +33 |
| Oath to the constitution (`OATH`) | +30 |
| Judicial independence (`JUDIND`) | +21 |
| Government dismissable (`HOGDISS`) | +13 |
| HoS decree power (`HOSDEC`) | +15 add / **−16 drop (net negative)** |

The **constitutional court is among the fastest-spreading institutions in the
whole dataset** (+46 since 1990), with constitutional interpretation following
(+45) — both directly reinforce Articles 3 and 59. Organic law (+33) is also
rising, but from a low base and within the Romance-law family. The lone provision
**not** spreading is presidential decree power (net −1), the §2c hostile-witness
item.

---

## 4. SKELETON design check

Scope: the eleven articles tagged `structure-of-government-separation-of-powers`
— **1, 2, 3** (Part I), **37, 42a, 45** (Part V), **47, 49, 50** (Part VI),
**52** (Part VII), **59** (Part VIII). Verdict scale (per `_TEMPLATE.md` §5):
**Mainstream** ≥50% EUw + stable; **Defensible minority** 20–50% EUw + durable
where adopted; **Outlier** <20% EUw OR repealed in ≥3 peer systems. Every cell
points to a §2/§3 number.

### Article 1 — The State and its form

| Design choice (SKELETON summary) | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Independent, democratic, **parliamentary republic** | dual executive `EXECNUM`=3 92% EUw; gov. dismissable `HOGDISS`=1 88% EUw (2a/2d); 20 of 26 EU are republics | stable; no peer collapse of the dual executive (3c) | **Mainstream** — the parliamentary republic is the EU-modal architecture. |
| Founded on the rule of law / inviolable human dignity | covered by topic-01 pass-2 (`RULELAW` 58% EUw, `DIGNITY` 72% EUw) | durable, rising | **Mainstream** (see topic 01). |
| Not bound to any ideology or religion | topic-01 pass-2 (religious neutrality 53% EUw; ideological half ≈ Slovakia) | durable | cross-topic — see topic 01. |
| **Separation of powers** as an operative principle | **no CCP code** (§1); `EXECINDP` 7% EUw is *not* it | — | **Not testable.** First-pass §3 documents the Portuguese/Polish stand-alone clause as a cheap, high-value, durable borrowing; CCP cannot measure it. |
| Indivisibility of the State | **no CCP code** (topic-01 gap; nearest `FEDUNIT`=unitary) | — | **Not testable** (topic 01). |

### Article 2 — Sovereignty and source of authority

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Sovereignty belongs to the People; exercised directly (referendum) and through representatives; no appropriation of sovereign power | **no CCP variable** (§1); `DEMOC` 85% EUw is the only proxy | — | **Not testable** with topic-04 variables — identical limitation to topic-01 Article 2. No outlier signal; the source-of-authority clause is a comparative-text question, not a CCP-coded one. Direct-democracy mechanics sit in topic 09. |

### Article 3 — Rule of law and constitutional supremacy

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| This Constitution is the supreme law; all authorities are bound by it | **supremacy clause not coded** (§1) | — | **Not testable directly.** |
| Acts inconsistent with the Constitution have no force (enforced by constitutional review) | constitutional court `JUDCRTS_2` 76% EUw; court interprets `INTERP_2` 76% EUw (2g) | **zero peer removals**, ever; **+46 / +45 fastest-spreading** (3b/3d) | **Mainstream** on the institutional machinery that gives the supremacy clause teeth — the strongest-supported, most-durable institution in the topic. |

### Article 37 — Status and composition of the National Assembly

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A supreme representative legislature that legislates | `LEGISL`=1 100% EUw; `LHLEGIS`=1 100% EUw (2e) | rock-stable (3a) | **Mainstream** (universal). |
| **Unicameral** | `HOUSENUM`=2 51% EUw (2e) | peer unitary democracies trend unicameral; no peer added a chamber (3c) | **Mainstream** (slim 51% EUw, but the modern peer-unitary direction and the absence of any Hungarian territorial logic make it the safe choice; first-pass §5a). |
| Fixed at **199 members** (count in the Constitution) | constitution fixes a number in 61% EUw — 16 EU states (2e) | — | **Mainstream** to constitutionalise the count, and an improvement on Hungary's current text (`HU LHSEATS=0`, not fixed). The specific number is a domestic choice CCP cannot weigh. |
| Members exercise a **free mandate** | **no CCP code** (§1) | — | **Not testable.** Universal in the qualitative peer set (first-pass §5b: DE Art 38, IE, FI). |

### Article 42a — Cardinal Acts

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A super-majority "cardinal/organic" category exists | `SPECLEG_1`=1 **29% EUw** (8 EU); `LEGSUPR` 31% EUw (2f) | **zero peer within-system removals**; +33 post-1990 (3b/3d) | **Defensible minority** — the organic-law device is a ~30%-EUw, Romance-law-tradition instrument (FR, ES, IT, PT, HR, LT, RO, SE), durable where adopted, and Hungary already codes it. |
| Cardinal Acts confined to a **closed list** of reserved matters (the abuse-resistance core) | **breadth is not coded** — `SPECLEG_1` measures only existence (§2f) | — | **Not testable, and this is the whole point.** CCP cannot distinguish France's narrow *lois organiques* from Hungary's expansive 2011 category (first-pass §9c). The closed-list discipline must continue to rest on first-pass §9c/§10c, hungarian-baseline §6f, and PLAN §7. |

### Article 45 — Oversight and accountability of the executive

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government collectively responsible to the National Assembly | `CABCOLL` any-collective 89% EUw; `HOGDISS`=1 88% EUw (2a/2d) | durable (3a) | **Mainstream.** |
| Members may question the Government, which must respond | `INTEXEC`∈1,2,3 80% EUw (2d) | — | **Mainstream.** |
| (Cross-ref to no-confidence in Art 56) | `HOGDCOND_1` 80% EUw (2d) | durable; Poland/Ukraine "drops" are constructive-recode artifacts (3b) | **Mainstream** as a bare no-confidence power; the **constructive** refinement is uncoded (§1) and rests on first-pass §4d. |
| (Committee-of-inquiry / investigation power, with Art 41) | `INVEXE`=1 62% EUw (2d) | durable (3a) | **Mainstream**; note `HU INVEXE=98` — SKELETON Art 41 adds what Hungary's text lacks. |

### Article 47 — Status and election of the President of the Republic

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Indirect election by the National Assembly** | `HOSELECT`=3 **35% EUw among the 20 EU republics** (65% elect directly) (2b) | durable in every ceremonial-president republic that uses it (DE, IT, GR, EE, LV, MT); **but the post-1990 current runs toward DIRECT** — 27 switches to direct vs 8 to indirect; peers Bulgaria, Romania, Lithuania, Poland, Finland, Czechia, Slovakia all moved to direct (3c) | **Defensible minority — flag for human review.** Not an Outlier (35% EUw, durable), and DECISIONS 2026-05-18 gives the rival-mandate rationale. *Hostile-witness:* it is the minority **and** trend-bucking option; the Czech code that pads the indirect count is stale. The drafter is choosing against the comparative default for a stated, defensible reason — pass-2 surfaces that this is a deliberate counter-current choice. |
| Five-year term | term = 5 in ~75% of EU presidencies; EU median 5 (2b) | — | **Mainstream.** |
| Oath of office before the National Assembly | `OATH`=1 93% EUw (2b) | durable (3a) | **Mainstream** (corroborates DECISIONS 2026-05-28 Art 47 oath). |

### Article 49 — Powers and duties of the President

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Promulgates laws (with reasoned return, per Art 42) | `LEGAPP`=1 76% EUw; `OVERRIDE`=1 56% EUw (2c) | rock-stable (`LEGAPP` 0 within-system changes, 3a) | **Mainstream.** |
| Power of pardon under conditions set by law | `HOSPARD`=1 96% EUw (2c) | durable (3a) | **Mainstream** (near-universal). |
| Formal authority to dissolve / convene the Assembly (per Arts 46, 48) | `LEGDISS`=1 (HoS is the dissolving organ) 85% EUw (2c) | — | **Mainstream**; the free-vs-conditional *limits* are uncoded (§1) and governed by first-pass §6 + DECISIONS (conditional dissolution). |
| Concludes treaties, accredits diplomats, awards honours | partly coded / standard | — | **Mainstream** (treaty role tracked under topic 12). |
| *(No general decree power)* | `HOSDEC`=1 is 56% EUw, but **net-negative post-1990** and stripped within-system by Latvia, Poland, Montenegro, Ukraine (2c/3b/3d); `HU HOSDEC=1` | the most-removed HoS power | **Restraint is well-founded.** SKELETON's omission of presidential decree power aligns Hungary with the modern de-concentration trend and drops a power its current text carries. *Surface as a positive.* |

### Article 50 — Countersignature and accountability

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Presidential acts require PM/ministerial countersignature, which parks responsibility on the Government | **no CCP code** — zero codebook hits for "countersign" (§1) | — | **Not testable.** First-pass §8c documents the countersignature rule as near-universal in the parliamentary peer set (DE Art 58, NL Art 47, ES Art 64, IT, AT, DK); CCP cannot corroborate or rebut. Rests entirely on the qualitative record. |

### Article 52 — Status and composition of the Government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| The Government (PM + Ministers) exercises the executive function | dual executive `EXECNUM`=3 92% EUw; cabinet named `CABINET`=1 100% EUw (2a) | `CABINET` rock-stable (0 within-system changes, 3a) | **Mainstream.** |
| PM-led cabinet, collectively responsible | `CABCOLL` any-collective 89% EUw (2a) | durable | **Mainstream** (the chancellor-dominant variant the first-pass §4e recommends is within this 89%). |

### Article 59 — Judicial power and independence

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Judicial power exercised by independent courts established by law | `JUDIND`=1 80% EUw (2g) | **zero peer within-system removals** (only Vietnam 1992); +21 post-1990 (3b/3d) | **Mainstream** and durable. |
| Judges independent, subject only to the Constitution and the law | maps to the `JUDIND` declaration (2g) | durable | **Mainstream.** |
| (Court hierarchy, with Art 60) | `LEVJUD`=3 (supreme + specified courts) 54% EUw; `JUDCRTS_2` 76% EUw (2g) | const. court never removed by a peer (3b) | **Mainstream.** |

**Overall:** **no in-scope SKELETON choice is an Outlier** (none is <20% EUw, and
none is a ≥3-peer flip-flop). Nine of the eleven articles' testable choices are
**Mainstream and durable**; the two **Defensible-minority** items are **Article
42a** (organic-law category, 29% EUw, durable, abuse-resistant *if* closed-listed —
the listing being uncoded) and **Article 47** (indirect presidential election,
35% EUw among EU republics, durable but trend-bucking). The most important findings
are **negative**: the architectural principles that carry the most weight for this
topic — the separation-of-powers clause (Arts 1, 3), popular sovereignty (Art 2),
the supremacy clause (Art 3), the countersignature rule (Art 50), the free mandate
(Art 37), and the **constructive** variant of no-confidence (Art 45) — are **not
coded by CCP** and must continue to rest on the first-pass qualitative record.

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. The structural provisions clearing ≥66% EUw are:

| ≥66%-EU provision | EUw | Already in SKELETON? |
|---|---:|---|
| Cabinet / ministers named (`CABINET`) | 100% | Yes — Articles 52, 55 |
| Legislature exists & legislates (`LEGISL`/`LHLEGIS`) | 100% | Yes — Articles 37, 42 |
| Office-holder oath to the constitution (`OATH`) | 93% | Yes — Articles 47 (President); cf. 53 |
| Dual-executive parliamentary structure (`EXECNUM`=3) | 92% | Yes — Articles 1, 47, 52 |
| Cabinet collective responsibility (`CABCOLL`) | 89% | Yes — Articles 45, 52 |
| Government dismissable / no-confidence (`HOGDISS`) | 88% | Yes — Articles 45, 56 |
| Multi-body HoG investiture (`HOGELECT`=4) | 88% | Yes — Article 53 |
| HoS dissolves the legislature (`LEGDISS`) | 85% | Yes — Articles 46, 49 |
| Interpellation / executive reporting (`INTEXEC`) | 80% | Yes — Article 45 |
| Judicial independence declaration (`JUDIND`) | 80% | Yes — Article 59 |
| Constitutional court + interprets (`JUDCRTS_2`/`INTERP_2`) | 76% | Yes — Articles 3, 65–67 |
| Promulgation / presidential approval of laws (`LEGAPP`) | 76% | Yes — Articles 42, 49 |

**No candidate addition is recommended for topic 04.** Every structural provision
that clears the ≥66%-EU threshold is already placed in the SKELETON. The
next tier (50–65% EUw: `HOSPARD` 96%, `INVEXE` 62%, `LEVJUD` 54%, unicameralism
51%, `OVERRIDE` 56%, `HOSDEC` 56%) is likewise covered — and in the one case where
the data would push *toward* a provision the SKELETON omits, presidential **decree
power** (`HOSDEC` 56% EUw), the abuse-resistance test (PLAN §7) and the durability
evidence (§3b, decree power is net-negative and peer-stripped) both argue **against**
adding it. The SKELETON's omission is correct, not a gap.

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **The constitutional court is the safest institutional bet in the topic.**
   `JUDCRTS_2` and `INTERP_2` are each 76% EUw, have **zero** peer within-system
   removals ever, and are the two fastest-spreading institutions in the topic
   (+46 / +45 since 1990, §3b/§3d). This corroborates the 2026-05-18 Constitutional
   Court decisions and the hungarian-baseline §6e "kept shell" reasoning, and the
   rejection of the Netherlands-style review prohibition (first-pass §7a, §10c).
2. **Parliamentary accountability is anchor-grade.** Government-dismissability
   (88% EUw), no-confidence (80% EUw), collective responsibility (89% EUw) and
   interpellation (80% EUw) are all durable EU-concentrated provisions (§2d, §3a)
   — strengthening the 2026-05-18 constructive-no-confidence and oversight
   decisions.
3. **Dropping presidential decree power is trend-aligned, not idiosyncratic.**
   `HOSDEC` is the single most-removed head-of-state power in the modern peer set
   (Latvia, Poland, Montenegro, Ukraine within-system; net-negative post-1990,
   §3b/§3d). SKELETON Art 49's omission of a general decree power can be recorded
   as a deliberate, evidence-backed restraint — and one that drops a power
   Hungary's current text (`HU HOSDEC=1`) carries.
4. **Constitutionalising the 199-seat count is an improvement, not an
   eccentricity.** 61% EUw fix the chamber size in the constitution (16 EU
   states); Hungary's current text does not (§2e). SKELETON Art 37 moves toward
   the EU norm.

### 6b. SKELETON items flagged for human review (not edits)

- **Article 47 — indirect presidential election is the minority *and* trend-
  bucking choice.** It is a 35%-EUw option among EU republics (direct election is
  65%), and the post-1990 peer current runs decisively toward **direct** election
  (Bulgaria, Romania, Lithuania, Poland, Finland, Czechia, Slovakia all switched;
  only Estonia went the other way — §2b/§3c). The choice remains **Defensible**
  (every ceremonial-president parliamentary republic — Germany, Italy, Greece,
  Estonia, Latvia, Malta — keeps it and none has reversed) and DECISIONS
  2026-05-18 states the rival-mandate rationale. But the human should weigh that
  Hungary would be selecting the comparative *counter-current*, and that the CCP
  figure padding the "indirect" column (Czech Republic) is a stale code. This is
  the single most decision-relevant surfacing in topic 04.
- **Article 42a — `SPECLEG_1` validates the *existence* of cardinal Acts but is
  blind to their *breadth*.** The 29%-EUw organic-law category is durable and
  defensible; the abuse-resistance question (closed list vs Hungary's expansive
  2011 scope) is uncodeable in CCP. The closed-list discipline must keep resting
  on first-pass §9c/§10c, hungarian-baseline §6f, PLAN §7 — pass-2 can neither
  corroborate nor rebut the *narrowing*, only confirm the category is mainstream
  where it exists.
- **Article 45 — the *constructive* qualifier on no-confidence is invisible to
  CCP.** The data confirm bare no-confidence is mainstream (80% EUw) and that
  Poland's 1997 "drop" is a constructive-recode artifact (§3b), but the
  constructive mechanism itself rests on first-pass §4d and DECISIONS.
- **Article 59 — judicial salary protection and decision-finality are rarely
  constitutionalised** (`JUDSAL` 11% EUw, `JUDFIN` 9% EUw, §2g). Consistent with
  the SKELETON keeping these to ordinary law / Article 61; no change implied, but
  recorded so a future drafter does not over-constitutionalise judicial detail.

### 6c. Coding gaps recorded (untestable in CCP v5)

Surfaced, not resolved — all governed by the first-pass qualitative file: the
**separation-of-powers clause** (Arts 1, 3), **popular sovereignty / source of
authority** (Art 2), the **constitutional-supremacy clause** (Art 3), the
**countersignature requirement** (Art 50), the **free legislative mandate**
(Art 37), the **constructive** variant of no-confidence (Art 45), the **breadth /
closed-list** discipline on cardinal Acts (Art 42a), and the **free-vs-conditional
dissolution** distinction (Art 49/46). For every one of these the first-pass file
is the governing evidence; CCP measures mechanics, not these principles.

### 6d. Open questions for the reconciliation pass

1. **Article 47 presidential election** (the live one): retain indirect election
   by the National Assembly (35% EUw among EU republics, durable, trend-bucking),
   or reconsider in light of the strong post-1990 peer current toward direct
   election? The first-pass file and DECISIONS argue retain; pass-2 adds only that
   the comparative default now points the other way, and that the parliamentary-
   ceremonial-president cluster (DE, IT, GR, EE, LV, MT) is the right reference
   set, not the whole republic pool.
2. **Article 42a closed list**: pass-2 confirms the organic-law *category* is
   mainstream-EU (29% EUw, durable) and that the *narrowing* is the part CCP
   cannot see — no new decision needed, but the reconciliation pass should note
   that the comparative case for Art 42a is the *category*, while the case for the
   *closed list* is purely the Hungarian abuse record.
3. No prevalence-driven candidate additions for topic 04 — every ≥66%-EU
   structural provision is already placed, and the one ≥50% omission (presidential
   decree power) is omitted **on purpose** and should stay omitted.

Pass-2 research 04 complete: structure-of-government-separation-of-powers

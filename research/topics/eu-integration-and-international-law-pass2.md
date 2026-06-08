# Topic 12 — EU Integration and International Law (pass 2)

*Quantitative complement to `research/topics/eu-integration-and-international-law.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; the same **15 defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, the historical-Germany `cowcode` 255 row, the
pre-1871 German principalities, Great Colombia 1830, Republic of Vietnam 1975,
Orange Free State, Transvaal, etc.) are dropped, leaving **N = 200 in-force
constitutions** — the identical denominator topics 01, 03, 04, 05, 06, 08, 09, 10
and 11 pass-2 use. Modern Germany is `cowcode` 260 (Basic Law, in-force row 2023)
and is correctly retained.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is a boolean: **1** if Hungary's Fundamental Law (CCP's
latest Hungary row — the 2011 system as amended, coded year 2023, `systid` 998)
satisfies the tested pattern, **0** if not; the raw coded value is given in prose
wherever it carries the story.

**Five coding caveats that shape every reading below — read first.**

1. **CCP v5 has NO European-Union variable, and no transfer-of-sovereign-powers
   variable.** The entire supranational-integration question is coded by exactly one
   generic binary — **`INTORGS` ("Does the constitution contain provisions
   concerning international organizations?", v486)** — which cannot distinguish a
   one-line UN reference from a detailed German-Art-23 EU chapter. The only codebook
   string "European Union" is an *example* under `v47 [REGIONS]`, a geographic
   sampling tag, **not** a constitutional-content variable. **Article 93 — the sole
   `length: long` article in scope and the substantive heart of this topic — is
   therefore almost entirely CCP-invisible:** the two-thirds transfer-of-competences
   threshold, EU-law primacy and direct effect, the cardinal-Act parliamentary-
   participation machinery, and the (deliberately omitted) "constitutional identity"
   reservation all have **no variable**. For Article 93 the first-pass file's 26
   verbatim EU constitutions and **DECISIONS 2026-05-18 (EU clause)** are the
   governing evidence; §2/§3 can corroborate only that *a* supranational-integration
   provision exists and is near-universal and durable.
2. **`TREATST` (treaty rank) *undercounts* functional treaty primacy.** The
   "treaties superior to ordinary legislation" cell (`TREATST`=1) is **37% EUw**, but
   **44% EUw code `TREATST`=98 (Not Specified)** and only **49% EUw specify any rank
   at all**. The 98-coders include the strongest monist systems in the first-pass
   file: **the Netherlands** (Art 94 primacy is coded Not-Specified because it
   reaches only self-executing "provisions binding on all persons") and **Germany**
   (Art 25 primacy is over *customary* law — `CUSTLAW2`=2 — while treaties take
   statutory rank via Art 59). So `TREATST`=1 is the modal *specified* rank but a
   minority of the whole pool, and the true prevalence of "ratified treaties prevail
   over conflicting statute" is materially higher than 37%.
3. **`CUSTLAW2` (rank of customary law) is gated and thin.** It is asked only where
   `CUSTLAW`=1 (58% EUw), and its "directly binding **and superior** to ordinary law"
   value (=2) is only **16% EUw** (DE, GR, SK, SI). SKELETON Article 91's "form part
   of the legal order" maps to the milder **directly-binding** value (=1), not the
   superior variant (=2). **Hungary's own 2011 text downgraded `CUSTLAW2` from 2 →
   1** at the 1949-system → Fundamental-Law break (§3d) — the coded trace of
   first-pass §4.4's note that the 1989 wording is "clean and preferable to the 2011
   wording".
4. **`TREATAP_*` (who approves treaties) is checkbox-recoded across replacements,
   exactly like `AMNDAPCT` in topic 11.** The First-Chamber cell (`TREATAP_4`) shows
   a net −4 post-1990 (§3c), but **every** peer "repeal" still codes *any* legislative
   approval = 1 in its current text — the systems simply moved the checkbox from
   "First Chamber" to "Both Chambers required" (`TREATAP_6`) on becoming/recoding
   bicameral. The durable fact is "**a legislative chamber ratifies**" (88% EUw);
   Hungary is unicameral, so `TREATAP_4` is the correct cell.
5. **Standard residual handling.** Binary variables code 1 = "Yes/in the
   constitution", 2 = "No". Checkbox families (`TREATINI_*`, `TREATAP_*`) code 1 =
   present, 0 = absent, **99 = Not Applicable** (assigned where the gate `TREAT` ≠ 1).
   Residual codes 96/97/98 and blanks fall into the `raw` denominator but never the
   numerator. The gated variables `CUSTLAW2`, `TREATINI_*`, `TREATAP_*`, `TREATRVW`,
   `TREATST` are asked only where their gate (`CUSTLAW`=1 or `TREAT`=1) holds; in the
   EU pool both gates are **100%**, so EU/EUw rates for the gated variables run over
   the true base, while the `raw` rate is diluted by the ~7–8% of N missing the
   international module entirely.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). The coded module is the
**International** block (printed pp. 113–116): three sub-sections — *General*
(`INTLAW`, `CUSTLAW`, `CUSTLAW2`, `INTORGS`), *War and Foreign Policy* (`HEADFORN`
borrowed for Article 44's representation limb), and *Treaties* (`TREAT`,
`TREATINI_*`, `TREATAP_*`, `TREATRVW`, `TREATST`).

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[INTLAW]` | v483 | International → General (113) | any provision on constitution↔international-law relationship (1 Yes / 2 No) | 91, 92 |
| `[CUSTLAW]` | v484 | International → General (113) | refers to **customary** intl law / "law of nations" (1 / 2) | **91** |
| `[CUSTLAW2]` | v485 | International → General (113) | **status** of customary law (asked if `CUSTLAW`=1): **1 directly binding, 2 directly binding & superior to ordinary law, 3 requires incorporation**, 98 Not Specified, 99 NA | **91** |
| `[INTORGS]` | v486 | International → General (113) | provisions concerning **international organizations** (1 / 2) — *the only supranational/EU proxy* | **93, 94** |
| `[HEADFORN]` | v487 | International → War & Foreign Policy (114) | who **represents the state for foreign affairs**: **1 Head of State**, 2 HoG, 3 Govt/Cabinet, 4 foreign minister, 98 Not Specified | **44** |
| `[TREAT]` | v490 | International → Treaties (115) | constitution **mentions international treaties** (1 / 2) | **92, 44** |
| `[TREATINI_1..6,90]` | v491 | International → Treaties (115) | **who initiates** treaties (checkboxes; asked if `TREAT`=1): **_1 HoS**, _2 HoG, _3 Govt/Cabinet, _4 First Chamber, _5 Second Chamber, _6 both required, _90 left to law | **44** |
| `[TREATAP_1..6,90]` | v492 | International → Treaties (115–116) | **who approves** treaties (checkboxes; asked if `TREAT`=1): _1 HoS, _3 Govt, **_4 First Chamber**, _5 Second Chamber, _6 both required, _90 left to law | **44** |
| `[TREATRVW]` | v496 | International → Treaties (116) | treaties **reviewable for constitutionality** (asked if `TREAT`=1): 1 Yes / 2 No / 98 Not Specified / 99 NA | 44 (candidate) |
| `[TREATST]` | v497 | International → Treaties (116) | **status of treaties vs ordinary legislation** (asked if `TREAT`=1): **1 superior**, 2 inferior, 3 equal (later-in-time wins), 90 left to law, 98 Not Specified, 99 NA | **92** |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; the first-pass file
governs each, revisited in §4/§5):

- **EU membership as such**, and any **EU-specific** machinery — primacy, direct
  effect, the subsidiarity / parliamentary-participation apparatus, the
  identity-reservation question (Article 93). No variable (caveat 1).
- **The majority required to transfer sovereign powers** to a supranational body
  (Article 93's "two-thirds"). No variable analogous to the amendment-threshold
  `AMNDAPCT`. The first-pass §3.2 comparative table is the evidence.
- **The aspirational content of an international-cooperation clause** — "peace,
  justice, human rights, the rule of law, the protection of the environment"
  (Article 94). No variable for promoting peace / the international legal order
  (first-pass §3.5: NL Art 90, PT Art 7).
- **Selective-by-subject treaty ratification** — Article 44 reserves National
  Assembly consent for treaties "affecting fundamental rights, state finances, or
  matters reserved to legislation". `TREATAP_*` records *who* approves, not *which
  subject-matters* trigger approval (the DE Art 59 / ES 94 enumerated-category
  design).
- **Prior vs posterior treaty review.** `TREATRVW` records only that treaties are
  reviewable, not *when* (France-54 pre-ratification vs identity-style post-hoc).

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26
EU members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies
(`nEU`) and the 4 candidates (`cand`). `HU` = 1 where Hungary's coded value
satisfies the pattern.

### 2a. General and customary international law (Article 91)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Has **any** international-law provision (`INTLAW`=1) | 86% | 100% | **100%** | 90% | 100% | **1** |
| Refers to **customary** law / law of nations (`CUSTLAW`=1) | 33% | 58% | **58%** | 40% | 100% | **1** |
| └ customary law **directly binding** (`CUSTLAW2`=1) | 12% | 15% | **15%** | 15% | 50% | **1** |
| └ directly binding **& superior to statute** (`CUSTLAW2`=2) | 4% | 15% | **16%** | 5% | 25% | 0 |
| └ directly binding, **any** (`CUSTLAW2`∈{1,2}) | 16% | 31% | **31%** | 20% | 75% | **1** |
| └ **requires incorporation** (`CUSTLAW2`=3) | 2% | 4% | **4%** | 0% | 0% | 0 |

**Existence of an international-law clause is universal in the EU (100% EUw); a
customary-law clause is a bare majority (58% EUw, 15/26).** The 15 EU `CUSTLAW`=1
adopters are **Austria, Bulgaria, Czech Republic, Estonia, Germany, Greece, Ireland,
Italy, Lithuania, Poland, Portugal, Romania, Slovak Republic, Slovenia, Sweden** —
the German-Art-25 / Italian-Art-10 / Austrian-Art-9 family the first-pass §3.3 names.
**The specific *rank* of customary law is where SKELETON Article 91 sits in a
minority cell:** "directly binding" alone (`CUSTLAW2`=1) is **15% EUw**, and the
"directly binding **and superior** to statute" variant (=2) is **16% EUw (only DE,
GR, SK, SI)**. Article 91's text — "form part of the legal order" — is the
directly-binding/monist-incorporation choice (`CUSTLAW2`∈{1,2} = **31% EUw**), and it
pointedly does **not** assert superiority over statute. Hungary currently codes
`CUSTLAW2`=1 (directly binding); its 1989-system text coded =2 (superior), so the
2011 Fundamental Law was a coded **downgrade** (caveat 3, §3d).

### 2b. Treaties: existence and rank (Article 92)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Mentions** international treaties (`TREAT`=1) | 86% | 100% | **100%** | 90% | 100% | **1** |
| Treaties **superior** to ordinary legislation (`TREATST`=1) | 26% | 38% | **37%** | 15% | 75% | **1** |
| Treaties **equal** (later-in-time wins) (`TREATST`=3) | 7% | 12% | **12%** | 10% | 25% | 0 |
| Treaty rank **specified at all** (`TREATST`∈{1,2,3}) | 34% | 50% | **49%** | 30% | 100% | **1** |
| Treaty rank left **Not Specified** (`TREATST`=98) | 48% | 42% | **44%** | — | — | 0 |

**Mentioning treaties is universal (100% EUw); coding them *superior* to statute is a
37%-EUw minority — but an undercounted one (caveat 2).** The 10 EU `TREATST`=1
adopters are **Bulgaria, Croatia, Cyprus, Czech Republic, Estonia, France, Greece,
Poland, Slovak Republic, Slovenia**; Lithuania, Portugal and Spain code =3 (equal).
The **44% EUw coding 98 (Not Specified)** is the decisive context: it contains
**Germany, the Netherlands, Austria, Belgium, Denmark, Finland, Italy, Latvia,
Luxembourg, Malta, Sweden** — including the two systems the first-pass §3.3 rates as
having the *strongest* treaty/intl-law primacy (NL Art 94, DE), which code 98 because
their primacy runs through a different mechanism (self-executing provisions; customary
law). So "treaties prevail over conflicting statute" is the **modal *specified*
rank** and functionally far more common than 37%. Hungary codes `TREATST`=1 (added
in the 2011 text, §3d); SKELETON Article 92 keeps it.

### 2c. International organizations — the only EU / supranational proxy (Articles 93, 94)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Has an **international-organizations** provision (`INTORGS`=1) | 64% | 96% | **96%** | 50% | 100% | **1** |

**A supranational/international-organizations clause is near-universal in the EU
(96% EUw, 25/26) — and the single EU non-adopter is Malta** (`INTORGS`=2),
**exactly** the gap the first-pass §5 flagged ("Malta has no EU clause… the only EU
member with that gap"). This is the one clean quantitative corroboration §2 can offer
for Articles 93–94. **But it is only existence.** `INTORGS`=1 is coded identically
for Belgium's lapidary Art 34, Estonia's accession meta-clause, and Germany's
elaborate Art 23 — so it cannot test any of Article 93's actual design choices
(primacy, the two-thirds transfer threshold, the cardinal-Act machinery). Hungary
codes `INTORGS`=1. The full EU `INTORGS`=1 list spans every member but Malta; the
non-EU rate (50%) and the candidate rate (100%) bracket it.

### 2d. Treaty-making machinery (Article 44)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Head of State** is the foreign-affairs representative (`HEADFORN`=1) | 66% | 85% | **83%** | 65% | 100% | **1** |
| Treaties **initiated by Head of State** (`TREATINI_1`=1) | 52% | 65% | **64%** | 65% | 25% | **1** |
| Treaties **approved by First Chamber** (`TREATAP_4`=1) | 46% | 69% | **70%** | 25% | 100% | **1** |
| Treaties approved by **any legislative chamber** (`TREATAP_4/5/6`) | 68% | 88% | **88%** | 70% | 100% | **1** |
| Treaties approved by **Both Chambers required** (`TREATAP_6`=1) | 22% | 19% | **18%** | 40% | 0% | 0 |
| Treaties approved by **Government** (`TREATAP_3`=1) | 4% | 12% | **11%** | 0% | 25% | **1** |
| Treaties **reviewable for constitutionality** (`TREATRVW`=1) | 36% | 50% | **49%** | 35% | 50% | 0 |

**Every limb SKELETON Article 44 actually states is Mainstream.** "The President
represents Hungary in international relations" is `HEADFORN`=1 at **83% EUw** (22 EU;
only Ireland and Sweden vest foreign representation in the Government, `HEADFORN`=3).
"The President concludes treaties" is `TREATINI_1`=1 at **64% EUw**. "Treaties
affecting fundamental rights / state finances / matters reserved to legislation
require National Assembly ratification" is `TREATAP_4`=1 at **70% EUw**, and **any
legislative ratification is 88% EUw** — the parliamentary-consent backbone. Hungary
already codes all three (`HEADFORN`=1, `TREATINI_1`=1, `TREATAP_4`=1, plus
`TREATAP_3`=1 for the residual government-handled treaties). `TREATAP_6` (both
chambers, 18% EUw) is the bicameral variant, inapplicable to unicameral Hungary.
**`TREATRVW` (treaty constitutionality review) is a near-even split at 49% EUw** (13
EU: AT, BG, CZ, EE, FR, LT, NL, PL, PT, RO, SK, SI, ES); Hungary codes it **98 (Not
Specified)** on the treaty article even though its Constitutional Court holds the
power elsewhere (FL 24(2)(f)) — a coding-placement nuance that makes treaty review a
genuine candidate-addition question (§5).

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08–11): for every `cowcode`, each variable's values were
walked in `year` order across all coded country-years (1789–2023); residual codes
(96/97/98/99) skipped; consecutive identical states collapsed; an adopt → explicit-
deny transition counts as a repeal. Two refinements separate genuine repeals from
coding churn:

- A **within-system peer removal** is a within-current-`systid` adopt→deny transition
  in an EU ∪ nEU ∪ cand system.
- A **genuine current peer repeal** additionally requires the peer's **current
  in-force value to still be the denied value** — the honest flip-flop test.

| Variable (design unit) | all-time +/− | post-1990 +/− (net) | within-system peer removals | **genuine current peer repeals** |
|---|---|---|---|---|
| `INTLAW` (any intl-law provision) | +34 / −22 | +11 / −5 (**+6**) | none | **none** |
| `CUSTLAW` (customary-law clause) | +73 / −34 | +34 / −8 (**+26**) | none | **none** |
| `CUSTLAW2`∈{1,2} (binding vs incorporation) | +1 / −2 | +0 / −1 (**−1**) | none | **none** |
| `CUSTLAW2`=2 (superior vs merely binding) | +2 / −2 | +2 / −2 (**0**) | none | **none** |
| `INTORGS` (int-orgs / EU proxy) | +92 / −36 | +34 / −12 (**+22**) | none (2 non-peer, pre-1990) | **none** |
| `TREAT` (treaties mentioned) | +27 / −12 | +12 / −1 (**+11**) | none | **none** |
| `TREATST`=1 (treaties superior) | +9 / −4 | +3 / −1 (**+2**) | none | **none** |
| `TREATRVW` (treaty review) | +2 / −0 | +0 / −0 (**0**) | none | **none** |
| `TREATAP_4` (First Chamber approves) | +87 / −81 | +29 / −33 (**−4**) | none (1 non-peer) | **none** (checkbox recoding) |
| `TREATINI_1` (HoS initiates) | +45 / −48 | +16 / −18 (**−2**) | **Netherlands** (EU) | **Netherlands** |
| `HEADFORN`=1 (HoS foreign rep) | +5 / −3 | +3 / −2 (**+1**) | none | **none** |

### 3a. The anchors — universal and immovable

- **`INTLAW` (any intl-law provision): net +6 post-1990, zero peer removals ever.**
  The two all-time peer "repeals" (Costa Rica, Israel) are pre-1990 regime-
  replacement coding. Every EU constitution has an intl-law clause (100% EUw).
- **`TREAT` (mentions treaties): net +11 post-1990, zero within-system removals.**
  The lone peer repeal (Israel) is regime-replacement. Universal in the EU.
- **`HEADFORN`=1 (HoS represents the state abroad): net +1, zero repeals.** Stable.

### 3b. The spreading clauses — fast-rising and never repealed by a peer

- **`INTORGS` (the EU / supranational proxy) is the topic's clearest durability
  result: net +22 post-1990 (+34 / −12), and ZERO peer removals of any kind.** The
  only two within-system repeals in the entire record are **Lebanon (1943) and Jordan
  (1984)** — both non-peer, both pre-1990. The EU adoption-timing trace is textbook
  "widely spreading, durable": every EU member added `INTORGS`=1 at the founding of
  its current constitution or by amendment, clustered on the accession wave —
  **Netherlands 2002, Slovenia 2003, Latvia 2003, Romania 2003**, Czech 1993, Slovak
  1992, Lithuania 1992, Estonia 1992, Croatia 1991, Bulgaria 1991 — with only Malta
  never adopting. This is strong durability backing for *having* a supranational-
  integration article (Articles 93–94); it says nothing about the article's depth
  (caveat 1).
- **`CUSTLAW` (customary-law clause): net +26 post-1990 (+34 / −8), zero within-
  system peer removals.** A fast-spreading provision; the 7 all-time peer repeals
  (incl. France, Germany, Spain) are **across-system** — each of those states' *current*
  constitutions retains a customary-law clause, so they are recoding artefacts, not
  living-text repeals. Durability backing for Article 91's existence.
- **`TREATST`=1 (treaties superior to statute): net +2 post-1990, ZERO EU within-
  system repeals.** The one peer repeal (Spain) is across-system — Spain's current
  text codes =3 (equal). Treaties-superior is durable wherever a system adopts it,
  reinforcing Article 92.

### 3c. The two checkbox/recoding cells — net-negative but not flip-flops

- **`TREATAP_4` (First Chamber approves treaties): net −4 post-1990 — the topic's
  most negative cell — yet ZERO within-system peer removals and ZERO genuine
  repeals.** This is the same artefact as `AMNDAPCT` in topic 11: the nine peer
  "repeals" (Argentina, Bulgaria, Chile, Costa Rica, Estonia, France, Poland,
  Portugal, Spain) **all retain *any* legislative treaty-approval in their current
  text** — they moved the checkbox from "First Chamber" to "Both Chambers required"
  (`TREATAP_6`) on becoming/recoding bicameral, or vice versa. The within-system
  removal count is a single non-peer (Azerbaijan 1995→2009). The durable design unit
  — "**a legislative chamber ratifies treaties**" — is 88% EUw and untouched. Hungary
  is unicameral, so Article 44's `TREATAP_4` choice is the right cell and is not
  affected by the recoding.
- **`CUSTLAW2` rank cells: tiny n, net ≈ 0, zero peer flip-flops.** The directly-
  binding-vs-incorporation walk is net −1 (one across-system case, Estonia); the
  superior-vs-binding walk is net 0 (one across-system case, Serbia). Hungary's own
  2 → 1 move (§3d) is across the 1949→2011 system break, not a within-system flip.

### 3d. The one genuine EU peer repeal, and the Hungarian trajectory

- **`TREATINI_1` (Head of State initiates treaties) carries the topic's single
  genuine current EU within-system repeal: the Netherlands (1814 → 2002, current
  value 0).** In its 2002/2008 consolidation the Netherlands moved treaty *initiation*
  away from the Crown toward government-led practice. This is **one** EU system — well
  below the ≥3-system contentious-flip-flop threshold — and reflects the Dutch shift
  to executive-government treaty-making, not a repudiation of head-of-state
  involvement as such (the King still formally concludes). It is the one durability
  caveat against Article 44's "the President… concludes international treaties"
  (`TREATINI_1`=1, 64% EUw), surfaced here for the human reader; `HEADFORN`=1 (the
  President *represents* the state, 83% EUw) is unaffected.
- **Hungary's coded trajectory confirms the baseline picture and two notable
  2011 recodings.** Across the 1949-system → 2011 Fundamental-Law break (`systid` 421
  → 998): `CUSTLAW2` went **2 → 1** (a **downgrade**: the 1989 text coded customary
  law "directly binding & superior", the 2011 text only "directly binding");
  `TREATST` went **98 → 1** (an **upgrade**: the 2011 text added the coded treaty-
  superiority). `INTLAW`=1, `TREAT`=1, `HEADFORN`=1, `TREATINI_1`=1, `TREATAP_4`=1
  are stable since 1920; `INTORGS` went 2 → 1 in the 1949 system; `TREATRVW`=98
  throughout. **SKELETON keeps the stable spine (President represents/concludes,
  Assembly ratifies; treaties and customary law part of the legal order; treaties
  superior) and — through Article 91's "form part of the legal order" — declines to
  re-assert the 1989 customary-law *superiority* the 2011 text had already dropped
  (§4, §5).**

**Summary.** Every provision SKELETON *relies on* — an intl-law clause, a customary-
law clause, a supranational/int-orgs clause, treaties mentioned and ranked superior,
head-of-state representation, and legislative ratification — is **durable where
adopted, with zero EU within-system genuine repeals**, save the **single** Dutch
`TREATINI_1` move (§3d). **No in-scope choice is a ≥3-system contentious flip-flop.**
The two net-negative cells (`TREATAP_4` −4, `CUSTLAW2` ≈0) are checkbox/across-system
recoding, not repeal (§3c).

---

## 4. SKELETON design check

Scope: the five articles tagged `eu-integration-and-international-law` — **44**
(Part V), **91, 92, 93, 94** (Part XV). Verdict scale (per `_TEMPLATE.md` §5):
**Mainstream** ≥ 50% EUw + stable; **Defensible minority** 20–50% EUw + durable where
adopted + a topic-file/DECISIONS argument; **Outlier** < 20% EUw OR repealed in ≥ 3
systems. Every testable cell points to a §2/§3 number; uncoded limbs are named
explicitly. Articles 44, 91, 92, 93 carry `hungarian_baseline: yes`; Article 94 is
`partial`. The governing prior decision is **DECISIONS 2026-05-18 "EU clause (Article
93)"** (explicit EU clause, two-thirds transfer, **no** constitutional-identity
clause).

### Article 44 — Ratification of international treaties (Part V)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| President **represents** Hungary in international relations | `HEADFORN`=1 **83% EUw**; `HU`=1 | net +1, zero repeals (3a) | **Mainstream.** Only IE, SE diverge (Govt-led, `HEADFORN`=3). |
| President **concludes** international treaties | `TREATINI_1`=1 **64% EUw**; `HU`=1 | net −2 post-1990; **one genuine EU repeal — Netherlands** (3d) | **Mainstream.** *Hostile-witness:* the Netherlands moved treaty *initiation* to the government in 2002 (the lone EU within-system repeal); 1 system « the 3-system flip-flop bar, and the President still formally concludes. |
| Treaties affecting rights/finances/legislation need **National Assembly ratification** | `TREATAP_4`=1 **70% EUw**; any-legislative **88% EUw**; `HU`=1 | net −4 post-1990 is checkbox recoding — all peers retain any-legislative approval (3c) | **Mainstream.** The parliamentary-consent backbone; the **subject-matter selectivity** (which treaties trigger consent) is the DE-59/ES-94 design and is **uncoded**. |

### Article 91 — International law in the domestic legal order (Part XV)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Generally recognized rules** of international law **form part of the legal order** | existence `CUSTLAW`=1 **58% EUw**; rank `CUSTLAW2`∈{1,2} (directly binding) **31% EUw**, of which "superior" (=2) only **16% EUw**; `HU`=1 (=1, directly binding) | `CUSTLAW` net +26, zero within-system repeals (3b); `CUSTLAW2` ≈0, no flip-flop (3c) | **Mainstream on existence / Defensible minority on rank.** The clause exists in 58% EUw (DE 25, IT 10, AT 9 family — the primary sources). "Form part of the legal order" = directly-binding monist incorporation (31% EUw), durable. *Hostile-witness:* Article 91 deliberately does **not** assert *superiority over statute* (`CUSTLAW2`=2, 16% EUw), which first-pass §4.3.E recommended and which Hungary's **own 1989 text** had (downgraded to =1 in 2011, §3d) — see §5. |

### Article 92 — International treaties (Part XV)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Ratified treaties **form part of the legal order** | `TREAT`=1 **100% EUw**; `HU`=1 | net +11, zero repeals (3a) | **Mainstream** (universal). |
| …and have **precedence over conflicting ordinary law** | `TREATST`=1 **37% EUw literal / understated** — 44% EUw code 98 incl. NL, DE monist-by-other-route; of *specified* ranks (49% EUw) superior is the plurality; `HU`=1 | net +2, **zero EU within-system repeals** (3b) | **Defensible minority — strongly durable, and undercounted.** Within the 20–50% band on the literal cell, but the modal *specified* treaty rank, durable, matching primary sources ES 96 / PL 91, and Hungary already codes it. Caveat 2 means functional treaty primacy is materially commoner than 37%. |

### Article 93 — Membership of the European Union (Part XV, `length: long`)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary **participates in the EU**; Treaties and EU law **take effect** in Hungary | only proxy `INTORGS`=1 **96% EUw** (sole EU non-adopter Malta); `HU`=1 | `INTORGS` net +22, **zero peer repeals** (3b) | **Not testable beyond existence; existence is Mainstream + durable.** A supranational clause is near-universal and fast-spreading, but `INTORGS` cannot see EU-specificity, primacy, or direct effect (caveat 1). First-pass §2/§4 + DECISIONS 2026-05-18 govern. |
| **Transfer of further competences** requires a **two-thirds** majority | **uncoded** — no transfer-threshold variable (caveat 1) | — | **Not testable; first-pass governs.** First-pass §3.2 puts 2/3 as the modal EU transfer threshold (DE, AT, SI, BG, HR, and Hungary's Art E); DECISIONS 2026-05-18 adopts it and rejects per-Treaty referenda. |
| **National Assembly participation** in EU matters via a cardinal Act | **uncoded** (the cardinal-Act device is HU-specific; cross-ref `42a`) | — | **Not testable.** First-pass §3.1(b) "dedicated EU-chapter" family (DE 23, AT 23a–k, FR Title XV) is the model. |
| **No "constitutional identity" reservation** in the text | **uncoded** | — | **Not testable; consistent with DECISIONS 2026-05-18**, which leaves identity doctrine to the Constitutional Court rather than constitutionalizing the litigation-prone PL-K3/21 device (first-pass §3.4, §4.2). |

### Article 94 — International cooperation (Part XV, `hungarian_baseline: partial`)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary **cooperates** with states and international organizations | int-orgs limb `INTORGS`=1 **96% EUw**; `HU`=1 | net +22, zero repeals (3b) | **Mainstream** on the int-orgs limb. |
| …in pursuit of **peace, justice, human rights, rule of law, environment** | **uncoded** — no variable for promoting peace / the international legal order | — | **Not testable; first-pass governs.** The open, hortatory framing is the PT-Art-7 / DE-Art-24 / NL-Art-90 model (first-pass §3.5). A short, low-risk solemn clause; durable in kind. |

**Overall.** **No in-scope SKELETON choice is an Outlier on the evidence, and there
is no contentious flip-flop.** Article 44's three coded limbs are **Mainstream**
(83% / 64% / 88% EUw), with the lone Dutch `TREATINI_1` repeal surfaced. Article 91
is **Mainstream on existence (58% EUw), Defensible-minority on rank**, and consciously
milder than the "superior" variant. Article 92 is a **Defensible minority that is
strongly durable and undercounted** (treaty primacy, 37% EUw literal but far more
common functionally). **Articles 93 and 94 — including the entire substantive EU
clause — are CCP-invisible beyond the generic `INTORGS`=1 (96% EUw, the topic's most
durable, fastest-spreading cell):** every load-bearing design choice (two-thirds
transfer, primacy, cardinal-Act participation, the omitted identity reservation)
rests on the first-pass file and DECISIONS 2026-05-18, not on prevalence. The
decision-relevant facts for the human reader are about the parts CCP cannot see.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article
covers**. Running the in-force EU pool against Articles 44 + 91–94:

**Patterns ≥ 66% EUw that ARE already covered (no action):** an intl-law clause
(`INTLAW` 100% EUw → Art 91/92); a treaty clause (`TREAT` 100% EUw → Art 92/44); a
supranational/int-orgs clause (`INTORGS` 96% EUw → Art 93/94); head-of-state foreign
representation (`HEADFORN` 83% EUw → Art 44); legislative treaty ratification
(any-chamber 88% EUw → Art 44). **CCP surfaces no ≥ 66%-EUw coded pattern that
SKELETON omits** — customary-law clause (58%), treaty review (49%), treaty
superiority (37%) and customary-law superiority (16%) all sit below the bar. So there
is **no prevalence-driven must-add**.

**Below the bar, but surfaced for the human reader (hostile-witness):**

1. **Pre-ratification treaty constitutionality review (`TREATRVW`=1, 49% EUw, `HU`=98).**
   Just under the bar and a near-even split (13 EU: AT, BG, CZ, EE, FR, LT, NL, PL,
   PT, RO, SK, SI, ES). SKELETON Articles 44 and 92 are silent on it; Hungary codes
   `TREATRVW`=98 on the treaty article though its Constitutional Court holds the power
   under FL 24(2)(f). First-pass §4.3.F explicitly recommends the **France-54 / Spain-
   95 / Romania-11(3)** model: a treaty found unconstitutional **before** ratification
   forces a prior constitutional amendment. **Abuse-resistance test (PLAN §7):
   favourable but with a sharp edge.** *Prior* review is a rule-of-law safeguard
   against smuggling unconstitutional commitments into binding law; but *posterior*
   "identity" review is precisely the PL-K3/21 abuse vector that **DECISIONS
   2026-05-18 deliberately declined to constitutionalize**. **Recommendation: *defer
   to human* —** the live question is whether to add explicit **prior** treaty review
   to Article 44/92 (or to record that it falls under the Constitutional Court's
   Article 68 jurisdiction), kept distinct from the posterior identity-review the
   project rejects.

2. **Customary-law primacy over statute in Article 91 (`CUSTLAW2`=2, 16% EUw, `HU`
   now =1).** First-pass §4.3.E recommends that general principles of international law
   "prevail over conflicting statute" — the German-Art-25 *superior* variant
   (`CUSTLAW2`=2: DE, GR, SK, SI). SKELETON Article 91 says only "form part of the
   legal order" (`CUSTLAW2`=1). Below the bar and a 16%-EUw minority — **and Hungary's
   own 1989 text had the superior variant, which the 2011 text downgraded** (§3d).
   **Abuse-resistance test:** strengthening customary-law rank hardens the
   international rule-of-law floor (pro-watchlist), but the "superior to statute"
   formulation is itself a minority and can complicate the statute/treaty hierarchy.
   **Recommendation: *defer to human* —** whether Article 91 should restore the 1989
   "superior" rank (`CUSTLAW2`=2) or keep the milder "part of the legal order"
   (`CUSTLAW2`=1). Not prevalence-driven either way; the first-pass file argues for the
   stronger version.

**What SKELETON already does well and should not lose:** the **subject-matter
selectivity** of Article 44 (which treaties trigger Assembly consent — DE 59 / ES 94),
the **two-thirds transfer threshold** and **cardinal-Act EU-participation machinery**
of Article 93, the **omission of a constitutional-identity reservation**, and the
**aspirational framing** of Article 94 are all **CCP-invisible** — their absence from
§2/§3 is a coding gap (caveat 1), not evidence against them. The supranational clause
(`INTORGS`) and the customary-law clause (`CUSTLAW`) are, on the coded surface, two of
the most durable and fastest-spreading provisions in the pool (§3b).

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or
CROSS-REFS (per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 93 — record the CCP blind spot.** Note that CCP v5 has **no EU variable
  and no transfer-of-powers-threshold variable** (caveat 1); the only coded proxy is
  the generic `INTORGS`=1 (96% EUw, the topic's most durable/fastest-spreading cell,
  zero peer repeals, sole EU non-adopter Malta). The entire substantive EU clause —
  two-thirds transfer, primacy, cardinal-Act participation, the omitted identity
  reservation — rests on the first-pass file and the existing 2026-05-18 decision, so
  a future reader does not mistake CCP silence for weak support.
- **Article 92 — treaty primacy is undercounted, not rare.** Record that `TREATST`=1
  ("treaties superior") is **37% EUw literal** but that **44% EUw code 98 (Not
  Specified)** including the strongest monist systems (NL Art 94, DE), so treaty-over-
  statute precedence is the modal *specified* rank and functionally far more common
  (caveat 2); it is durable (net +2, zero EU within-system repeals) and matches ES 96
  / PL 91.
- **Article 91 — the customary-law rank choice is a live, documented downgrade-vs-
  restore question.** Record that "form part of the legal order" maps to `CUSTLAW2`=1
  (directly binding, 31% EUw with the superior variant), that the "superior to
  statute" variant (`CUSTLAW2`=2) is 16% EUw, and that **Hungary's 1989 text had the
  superior rank and the 2011 text dropped it** — so SKELETON's wording follows the
  milder 2011 line, against first-pass §4.3.E's recommendation to restore primacy.
- **Article 44 — record the checkbox-recoding and the Dutch outlier.** Note that
  legislative treaty ratification is 88% EUw and durable (the `TREATAP_4` net −4 is
  bicameral checkbox recoding, §3c), and that the **only genuine EU within-system
  repeal in the topic is the Netherlands moving treaty *initiation* to the government
  (`TREATINI_1`, 2002)** — a single-system caveat to "the President concludes
  treaties", not a flip-flop.

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for the substance of
  Articles 44, 91, 92, 93 or 94. Every coded choice is Mainstream or a durable
  Defensible minority; nothing is an Outlier or a flip-flop.
- **Two genuine open questions for the human reader, neither prevalence-driven:**
  (i) whether to add **pre-ratification treaty constitutionality review** to Article
  44/92 (49% EUw, first-pass §4.3.F recommended, abuse-resistance favourable but must
  stay distinct from posterior identity review per DECISIONS 2026-05-18); and (ii)
  whether Article 91 should **restore the 1989 "superior to statute" rank** for
  customary international law (`CUSTLAW2`=2, 16% EUw, first-pass §4.3.E recommended)
  or keep the milder "form part of the legal order".
- **Cross-reference note (not a substantive edit):** Article 92's metadata lists
  `cross_refs_in: [44, 91]` and Article 91 `cross_refs_out: [92]`, consistent with the
  §4 dependency chain (Art 44 ratification → Art 92 treaty rank; Art 91 customary law
  → Art 92). A job for the cross-reference-audit workflow, surfaced only.

**No contentious flip-flop exists** in the in-scope variables: the only net-negative
cells (`TREATAP_4` −4, `CUSTLAW2` ≈0) dissolve to **zero genuine peer repeals** once
checkbox/across-system recoding is excluded (§3c), and the single genuine current EU
repeal anywhere in the topic (`TREATINI_1` → the Netherlands) is one system, well
below the ≥3-system threshold.

---

*Pass-2 session 12. The coded surface is strong on the *frame* of the topic — that an
international-law clause, a customary-law clause, a supranational clause, a treaty
clause with a rank, head-of-state representation, and legislative ratification all
exist — and on durability it is unusually clean (zero EU within-system genuine
repeals on every relied-upon variable except the lone Dutch `TREATINI_1` move; the
supranational and customary-law clauses are among the fastest-spreading provisions in
the pool). But CCP v5 is **structurally blind to the heart of this topic**: there is
no EU variable, no transfer-of-powers threshold, no primacy/direct-effect coding, and
no identity-reservation coding, so **Article 93 — the longest article in scope — is
testable only at the level of "a supranational clause exists" (96% EUw).** For its
substance, and for Article 94's aspirational framing and Article 91's customary-law
*rank*, the weight of evidence remains in
`research/topics/eu-integration-and-international-law.md` and DECISIONS 2026-05-18.*

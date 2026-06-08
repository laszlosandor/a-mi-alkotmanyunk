# Topic 06 — The Executive (pass 2)

*Quantitative complement to `research/topics/the-executive.md` (and its companions
`research/topics/art11-government-pm.md`, `research/topics/government-pm-t2.md`).*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, Weimar Germany 1945, the pre-1871 German
principalities, Great Colombia 1830, Republic of Vietnam 1975, etc.). Dropping
those 15 leaves **N = 200 in-force constitutions** — the same denominator topics
01, 03, 04 and 05 pass-2 use.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

**A comparator note specific to this topic.** Six of the 26 EU members are
**monarchies** (Belgium, Denmark, Luxembourg, Netherlands, Spain, Sweden); the
other **20 are republics**. Almost every head-of-state variable (selection,
term, term-limit, succession, removal, immunity) is *Not Applicable* for a
hereditary monarch, so for Articles 47, 48 and 51 the decision-relevant
denominator is the **20 EU republics**, reported as **`EUrep`** / **`EUrepW`**
alongside the full-EU figure. This is the same refinement topic 04 §2b used for
Article 47.

**Overlap with topic 04 (and 05).** Five in-scope articles — **45** (oversight),
**47** (President: status/election), **49** (President: powers), **50**
(countersignature) and **52** (Government: status) — received their canonical
structural treatment in `structure-of-government-separation-of-powers-pass2.md`
(§2a–2d, §4). This file re-reports them through the **executive-internal** lens,
cross-references topic 04 rather than re-deriving them, and adds the depth topic
04 did not reach: the **head-of-state term-limit and succession machinery**
(Art 48), **presidential removal / impeachment** (Art 51), **government
formation** (Art 53), the **prime minister and ministers** (Arts 54–55), the
**no-confidence machinery** (Art 56), **government regulatory power** (Art 57),
the **civil service** (Art 58) and the **armed forces / commander-in-chief**
(Art 86).

**Scope reconciliation.** The session parameters list the in-scope set as
"Articles 11, 45, 46, 47 … 58, 86." SKELETON `id: 11` is *Privacy of person,
home, and correspondence* (Part II) — a rights article, **not** executive; the
"11" is the legacy **Phase-4 "Article 11 — Government and Prime Minister"** label
from the 16-article research outline (`PLAN.md` §8), which maps to SKELETON Arts
47–58. The fifteen articles that actually carry the `topics: [the-executive]` tag
in `SKELETON.md` are **45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58,
86**, and that is the scope of the §4 design check below.

**The coding caveat that dominates this topic.** CCP codes the *machinery* of the
executive unusually well — how the head of state and head of government are
selected, dismissed, and succeeded; pardon, promulgation, decree and dissolution
powers; cabinet collective responsibility; the commander-in-chief. But the
provisions that carry the *abuse-resistance* weight for the executive are mostly
**invisible**: the **countersignature** rule (Art 50 — zero codebook hits,
already recorded by topic 04 §4), the **constructive** qualifier on no-confidence
(Art 56 — CCP codes only *whether* and *on what ground* the government can be
dismissed, not whether removal requires electing a successor), the **PM's
directional authority** / *Richtlinienkompetenz* (Art 54), the **numeric cabinet
cap** (Art 55 — the Irish 7–15 device; uncoded), the **three-attempt / 60-day
formation timing** and the **caretaker-government** continuity rule (Art 53), the
**conditional / cooling-off limits** on dissolution (Art 46), and the **political
neutrality** of the civil service (Art 58). For each of these the first-pass
qualitative file remains the governing evidence.

Most variables are `1 = Yes / 2 = No` with `90 = left to ordinary law`,
`96 = other`, `97/98 = undetermined / not specified`, `99 = not applicable`;
the head-of-state/head-of-government selection, term-limit, succession, immunity,
removal-grounds and commander-in-chief variables use richer schemes noted per
variable. Rates count only the substantive "adopted" value(s); residual codes
fall into the denominator but not the numerator.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). Sections used:
**Executive → Form and Structure (23), Head of State (24–32), Head of Government
(33–40), Deputy Executive (40–41), Cabinet (42–45)**; **War and Foreign Policy
(114)**; **Special Issue Domains → Military (152–153)**; **Regulatory and
Oversight Bodies → Additional (CIVIL, 111)** and **Criminal Procedures
(ILLADMIN, 88)**; plus the Legislature oversight/dissolution variables owned by
topics 04/05.

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[EXECNUM]` | v84 | Exec Form/Structure (23) | 1 "0" / 2 one exec / **3 two executives** | 52 |
| `[HOSELECT]` | v89 | Head of State (25) | 1 hereditary / **2 by citizens** / **3 by elite group** (legislature = 3) / 90 / 96 | 47 |
| `[HOSTERM]` | v92 | Head of State (26) | term length in years (0 = unspecified; 100 = monarch/life) | 47, 48 |
| `[HOSTERML]` | v93 | Head of State (26) | **1 one term / 2 two total / 3 no successive / 4 two successive / 5 no limit** / 98 | 48 |
| `[HOSAGE]` | v94 | Head of State (26–27) | minimum age (integer; 90/96/98 residual) | 47 |
| `[HOSDISS]` | v96 | Head of State (28) | **1 provisions to dismiss the HoS exist** / 2 No | 51 |
| `[HOSDCOND_1..5]` | v97 | Head of State (29) | grounds checkboxes: 1 general dissatisfaction / 2 crimes-conduct / 3 treason / 4 constitutional violation / 5 incapacity | 51 |
| `[HOSPDISS_2]` | v98 | Head of State (29) | checkbox: **first chamber may propose** HoS dismissal | 51 |
| `[HOSADISS_8]` | v104 | Head of State (30) | checkbox: **Constitutional Court/Council approves** HoS dismissal | 51 |
| `[HOSSUCC]` | v111 | Head of State (30) | **1 normal process / 2 legislature appoints / 3 judiciary / 4 line of succession** | 48 |
| `[HOSIMM]` | v112 | Head of State (31) | 1 absolute / 2 limited / 3 denied immunity | 51 |
| `[HOSDEC]` | v114 | Head of State (31) | 1 HoS has decree power / 2 No | 49 |
| `[HOSPARD]` | v119 | Head of State (32) | 1 HoS has pardon power / 2 No | 49 |
| `[OATH]` | v53 | Basic Principles (18) | 1 office-holders swear to uphold the constitution / 2 No | 47 |
| `[HOGELECT]` | v122 | Head of Government (33) | 1 hereditary / 2 citizens / 3 elite group (legislature alone) / **4 appointed (multi-body incl. legislature)** | 53 |
| `[HOGLEGR]` | v129 | Head of Government (35) | 1 must be a member of legislature / 2 cannot be / 3 may or may not | 54 |
| `[HOGDISS]` | v131 | Head of Government (36) | 1 provisions to dismiss the HoG exist (incl. no-confidence) / 2 No | 45, 56 |
| `[HOGDCOND_1]` | v132 | Head of Government (37) | checkbox: HoG dismissable on "general dissatisfaction / no confidence" | 45, 56 |
| `[HOGPDISS_3]` | v133 | Head of Government (37) | checkbox: **first chamber may propose** HoG dismissal | 56 |
| `[CABINET]` | v163 | Cabinet (42) | 1 cabinet/ministers mentioned / 2 No | 52, 55 |
| `[CABAPPT_2]` | v164 | Cabinet (42) | checkbox: **HoG nominates/appoints** the cabinet | 53, 54 |
| `[CABAPPR_3]` | v165 | Cabinet (42–43) | checkbox: **first chamber approves** the cabinet (Irish-style) | 53 |
| `[CABCOLL]` | v166 | Cabinet (43) | 1 individual / 2 collective / 3 either / 4 collective except HoG | 45, 52 |
| `[CABRESTL]` | v170 | Cabinet (45) | 1 minister must be a legislator / 2 cannot be / 3 may or may not | 55 |
| `[CABRESTM_5]` | v171 | Cabinet (45) | checkbox: minister must be a citizen | 55 |
| `[HOGDEC]` | v149 | Head of Government (39) | 1 HoG has decree power / 2 No | 57 |
| `[DEPEXEC]` | v157 | Deputy Executive (40) | 1 a deputy executive (deputy PM / vice-president) is specified / 2 No | 48, 54 |
| `[HEADFORN]` | v487 | War and Foreign Policy (114) | who represents the state abroad (**1 HoS** / 2 HoG / 3 Gov / 4 foreign min.) | 49 |
| `[WARAP]` | v489 | War and Foreign Policy (114–115) | who approves a declaration of war (4 first chamber / 6 both chambers / 8 no approval …) | 86 |
| `[MILITARY]` | v639 | Military (152) | 1 the armed forces are mentioned / 2 No | 86 |
| `[COMCHIEF]` | v640 | Military (153) | **1 HoS / 2 HoG / 96 other** (civilian defence minister / collegial) | 86 |
| `[CIVIL]` | v475 | Reg./Oversight (111) | 1 the constitution provides for **meritocratic recruitment of civil servants** / 2 No | 58 |
| `[ILLADMIN]` | v349 | Criminal Procedures (88) | 1 protection against **illegal / ultra-vires administrative action** / 2 No | 58 |
| `[INTEXEC]` | v261 | Legislature Oversight (65) | 1 call exec to report / 2 must report / 3 both / 4 neither | 45 |
| `[INVEXE]` | v262 | Legislature Oversight (65) | 1 legislature may investigate the executive / 2 No | 45 |
| `[LEGDISS]` | v255 | Legislature Removal (63) | who may dissolve the legislature (**1 HoS** … 5 itself / 96/98) | 46, 49 |
| `[LEGAPP]` | v270 | Legislation (66) | who promulgates / may reject a passed bill (1 HoS … 5 no approval) | 49 |
| `[OVERRIDE]` | v273 | Legislation (68) | 1 a veto can be overridden | 49 |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; revisited in §4/§6):

- **The countersignature requirement** (Article 50). Zero codebook hits for
  "countersign"; **entirely untestable** (topic 04 §4).
- **The *constructive* variant of no-confidence** (Article 56). `HOGDISS` /
  `HOGDCOND_1` code *whether* and *on what ground* the government can be removed,
  **not** whether removal requires simultaneously electing a successor — the
  single most important mechanism in the first-pass file (§7.1).
- **The PM's directional authority / *Richtlinienkompetenz*** (Article 54).
  `HOGLEGR` codes the PM's *legislature-membership* status, not the
  general-guidelines-of-policy power (Germany Art 65) the first-pass file (§8.5)
  treats as the keystone.
- **The numeric cabinet cap** (Article 55 — the Irish 7–15 device, first-pass
  §8.1). No cabinet-size variable exists; only `CABAGE` (age) and `CABRESTL/M`
  (eligibility) are coded.
- **The three-attempt / 60-day formation window and the caretaker-government
  continuity rule** (Article 53). `HOGELECT` codes *who selects* the HoG, not the
  fallback cascade or the outgoing-government duty (first-pass §6.6, §15.2).
- **The conditional / cooling-off limits on dissolution** (Article 46; topic 05
  §1).
- **The civil service's political neutrality** (Article 58). `CIVIL` codes only
  meritocratic *recruitment*; the neutrality/impartiality limb is uncoded.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the EU-26;
`nEU` (n = 20) and `cand` (n = 4) are raw. For the head-of-state articles the
**`EUrep`** column (over the 20 EU republics) is the decision-relevant one.
`HU` = Hungary's coded value.

### 2a. Form of the executive (Article 52) — cross-ref topic 04 §2a

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Two executives — dual-executive structure (`EXECNUM`=3) | 66% | 92% | **92%** | 45% | 100% | 3 |
| Cabinet / ministers named (`CABINET`=1) | 92% | 100% | **100%** | 90% | 100% | 1 |
| Cabinet collectively responsible — any (`CABCOLL`∈2,3,4) | 66% | 88% | **89%** | 55% | 75% | 3 |

Identical to topic 04 §2a (its canonical treatment). The EU is overwhelmingly the
**dual-executive parliamentary family** (92% EUw); the cabinet is universal (100%
EUw) and collective responsibility near-universal (89% EUw). Hungary sits with the
majority on all three.

### 2b. Head-of-state selection and term (Article 47) — cross-ref topic 04 §2b

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoS **hereditary** — monarchy (`HOSELECT`=1) | 14% | 23% | **23%** | 25% | 0% | — |
| HoS **directly** elected (`HOSELECT`=2) | 48% | 50% | **50%** | 40% | 100% | — |
| └ *among the 20 EU republics:* **direct** | — | 65% | **65%** | — | — | — |
| HoS **indirectly** elected by legislature/elite (`HOSELECT`=3) | 26% | 27% | **27%** | 30% | 0% | **3** |
| └ *among the 20 EU republics:* **indirect** | — | 35% | **35%** | — | — | 3 |
| Office-holder oath to the constitution (`OATH`=1) | 80% | 92% | **93%** | 80% | 100% | 96\* |

Unchanged from topic 04 §2b: among the **20 EU republics**, indirect election is a
**35%-EUw minority** (direct election is 65%). The 7 EU republics CCP codes as
electing the HoS indirectly are **Czech Republic, Estonia, Germany, Greece, Italy,
Latvia, Malta** — but the **Czech code is stale** (Czechia switched to *direct*
election in 2012/2013), so the true count is **six**, the stable
ceremonial-president cluster Hungary's design (`HOSELECT`=3) joins. On **term
length**, Hungary's **5 years** is the EU-republic mode: of the 20, **12 serve 5
years** (Bulgaria, Croatia, Cyprus, Czech Republic, Estonia, Greece, Lithuania,
Poland, Portugal, Romania, Slovakia, Slovenia), with Latvia at 4, Austria/Finland
at 6, Ireland/Italy at 7. \*`HU OATH=96`: Hungary *has* a presidential oath but
CCP codes its form "other" (topic 04 §2b; DECISIONS 2026-05-28 adds the oath
explicitly in Art 47).

### 2c. Head-of-state term limit and succession (Article 48)

| Pattern | raw | EU | **EUw** | nEU | cand | HU | **EUrep** |
|---|---:|---:|---:|---:|---:|---|---:|
| Re-election capped: **two successive terms** (`HOSTERML`=4) | 15% | 38% | **40%** | 10% | 25% | — | **52%** |
| Re-election capped: **two terms total** (`HOSTERML`=2) | 30% | 23% | **22%** | 15% | 75% | **2** | **29%** |
| └ **either two-term cap** (`HOSTERML`∈2,4) | — | — | **62%** | — | — | 2 | **81%** |
| Only one term (`HOSTERML`=1) | 5% | 0% | **0%** | 15% | 0% | — | 0% |
| Explicitly **no term limit** (`HOSTERML`=5) | 10% | 8% | **8%** | 10% | 0% | — | 0% |
| Succession: **normal selection process** runs (`HOSSUCC`=1) | 49% | 73% | **73%** | 35% | 75% | **1** | **80%** |
| Succession: predetermined **line of succession** (`HOSSUCC`=4) | 28% | 23% | **23%** | 30% | 25% | — | 15% |
| A **deputy executive** is specified (`DEPEXEC`=1) | 60% | 58% | **59%** | 60% | 75% | 1 | — |

SKELETON Art 48 ("the President may be re-elected once") is a **two-term cap**.
That is the EU-republic norm: **81% of EU republics cap the presidency at two
terms** (`HOSTERML`∈2,4) — split between *two-successive* (`=4`: Austria, Czech
Republic, Estonia, Finland, Germany, Latvia, Lithuania, Portugal, Slovakia,
Slovenia) and *two-total* (`=2`: Bulgaria, Croatia, Greece, Ireland, Poland,
Romania). **Hungary codes `HOSTERML=2`** (two total). The successive-vs-total
distinction is a drafting nuance — the primary source, Germany Art 54(2), is
`=4`; Hungary's existing text is `=2` — but either lands inside the 81% two-term
consensus, and **explicit no-limit (`=5`) is 0% among EU republics**. On
**succession**, SKELETON Art 48 (the Speaker of the National Assembly exercises
the President's functions until a new President is elected) is the **normal
process runs + an interim office-holder** pattern: `HOSSUCC`=1 is **80% EUw among
EU republics** and Hungary already codes it; the interim-Speaker arrangement is
the deputy/acting layer (`DEPEXEC`, 59% EUw). Germany, Bulgaria and Portugal code
the adjacent `HOSSUCC`=4 (line of succession); both readings are mainstream.

### 2d. Head-of-state powers (Article 49) — cross-ref topic 04 §2c

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoS promulgates / may reject passed legislation (`LEGAPP`=1) | 74% | 77% | **76%** | 75% | 100% | 1 |
| └ that veto can be overridden (`OVERRIDE`=1) | 58% | 58% | **56%** | 60% | 100% | 1 |
| HoS has the power to pardon (`HOSPARD`=1) | 83% | 96% | **96%** | 70% | 75% | 1 |
| HoS is the organ that may dissolve the legislature (`LEGDISS`=1) | 56% | 85% | **85%** | 50% | 50% | 1 |
| HoS is the state's **foreign-affairs representative** (`HEADFORN`=1) | 66% | 85% | **83%** | 65% | 100% | 1 |
| HoS has **decree power** (`HOSDEC`=1) | 52% | 58% | **56%** | 60% | 0% | **1** |

Promulgation (76% EUw), pardon (96% EUw), dissolution authority (85% EUw) and the
**head-of-state-as-foreign-representative** role (83% EUw — supporting Art 49's
"concludes treaties; accredits and receives diplomatic representatives") are the
standard codified presidential powers, exactly the SKELETON Art 49 list. As topic
04 §2c found, **`HOSDEC` is the hostile-witness item**: 56% EUw give the head of
state *some* decree power and Hungary's current text codes `1`, but SKELETON Art
49 deliberately **omits** a general presidential decree power — §3 confirms that
is the right call.

### 2e. Head-of-state removal and immunity (Article 51)

| Pattern | raw | EU | **EUw** | nEU | cand | HU | **EUrep** |
|---|---:|---:|---:|---:|---:|---|---:|
| **Provisions to dismiss the HoS exist** (`HOSDISS`=1) | 74% | 85% | **85%** | 65% | 100% | 1 | **100%** |
| └ ground: **constitutional violation** (`HOSDCOND_4`=1) | 33% | 31% | **30%** | 35% | 75% | 1 | 40% |
| └ ground: **crimes / serious conduct** (`HOSDCOND_2`=1) | 44% | 38% | **40%** | 45% | 25% | 1 | 50% |
| └ ground: **treason** (`HOSDCOND_3`=1) | 26% | 27% | **25%** | 10% | 0% | 0 | 35% |
| └ ground: general dissatisfaction (`HOSDCOND_1`=1) | 14% | 8% | **8%** | 10% | 0% | 0 | 10% |
| **First chamber proposes** removal (`HOSPDISS_2`=1) | 50% | 46% | **47%** | 60% | 100% | 1 | **60%** |
| **Constitutional Court approves/decides** removal (`HOSADISS_8`=1) | 12% | 27% | **26%** | 0% | 50% | 1 | **34%** |
| HoS limited immunity (`HOSIMM`=2) | 39% | 58% | **57%** | 45% | 50% | 3\* | 75% |
| HoS absolute immunity (`HOSIMM`=1) | 18% | 27% | **26%** | 10% | 25% | — | 10% |

**This is the topic's strongest new positive, and SKELETON Art 51 matches it
almost cell-for-cell.** Art 51 — "the President may be removed only by decision of
the **Constitutional Court** on the initiative of **two-thirds of the National
Assembly**, for grave violation of this Constitution or commission of a serious
offence" — maps to: removal provisions exist (`HOSDISS`=1, **100% of EU
republics**); the **first chamber initiates** (`HOSPDISS_2`=1, **60% EUw among EU
republics**); the **Constitutional Court decides** (`HOSADISS_8`=1, **34% EUw
among EU republics**); and the grounds are **constitutional violation**
(`HOSDCOND_4`, 40% EU-rep) and **serious offence** (`HOSDCOND_2`, 50% EU-rep). The
Constitutional-Court-as-trier is the **German / Italian / Austrian impeachment
model** — the 7 EU-republic adopters are **Bulgaria, Croatia, Czech Republic,
Germany, Italy, Slovakia, Slovenia** (Art 51's cited sources are DE Art 61 and IT
Art 90) — and **Hungary already codes `HOSADISS_8`=1**. \*On immunity, **limited
immunity is the EU-republic norm (75%)**; Hungary's row codes `HOSIMM`=3
("specifically denied"), an idiosyncratic code that is tangential to the SKELETON
(no in-scope article grants or denies presidential immunity in terms; Art 51
governs removal, which implies liability for the enumerated grounds). Surfaced,
not weighed.

### 2f. Government formation (Article 53)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoG appointed via **multi-body process incl. the legislature** (`HOGELECT`=4) | 58% | 88% | **88%** | 30% | 100% | **4** |
| HoG elected by the **legislature alone** (`HOGELECT`=3) | 6% | 4% | **4%** | 5% | 0% | — |
| **HoG nominates/appoints** the cabinet (`CABAPPT_2`=1) | 46% | 69% | **69%** | 30% | 100% | 1 |
| **First chamber approves** the cabinet — Irish model (`CABAPPR_3`=1) | 20% | 19% | **18%** | 10% | 100% | 0 |

The SKELETON Art 53 cascade — President proposes a PM candidate, the National
Assembly elects by absolute majority, dissolution after three failed attempts —
is a **multi-body appointment with the legislature in the loop**: `HOGELECT`=4 is
**88% EUw**, the dominant EU pattern, and the **only** EU state coding "legislature
alone" (`=3`) is Finland. Hungary already codes `HOGELECT=4`. §3c shows **Bulgaria
and Romania both *moved into* the multi-body model** (from legislature-alone) after
1990 — the trend runs toward Art 53's design. The Irish requirement of a
**parliamentary vote on the whole cabinet** (`CABAPPR_3`, 18% EUw) is the
*minority* path the SKELETON does **not** take (Hungary codes `0`); Art 54's
"PM appoints and dismisses Ministers" is the 69%-EUw `CABAPPT_2` chancellor-model
instead. The three-attempt / 60-day timing and the caretaker-government rule are
**uncoded** (§1).

### 2g. The Prime Minister and the ministers (Articles 54, 55)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **HoG nominates/appoints** the cabinet (`CABAPPT_2`=1) | 46% | 69% | **69%** | 30% | 100% | 1 |
| Cabinet / ministers mentioned (`CABINET`=1) | 92% | 100% | **100%** | 90% | 100% | 1 |
| PM's legislature-membership **left open** (`HOGLEGR`∈96,98) / mixed | — | mixed | — | — | — | 98 |
| Minister's legislature-membership **left open** (`CABRESTL`∈96,98) / mixed | — | mixed | — | — | — | 98 |
| Minister must be a citizen (`CABRESTM_5`=1) | 32% | 27% | **26%** | 35% | 0% | 0 |

Art 54 (PM "directs the work of the Government … appoints and dismisses
Ministers") rests on `CABAPPT_2` (**69% EUw**) for the appointment power, and the
cabinet is universal (100% EUw) for Art 55. **The PM's legislature-membership rule
is genuinely split in the EU** — must-be (Ireland, Lithuania, Malta),
cannot-be (Belgium, France, Slovakia, Sweden), may-or-may-not (Austria, Bulgaria,
Denmark, Greece, Italy, Romania …), or unspecified (Germany, Croatia, Latvia,
Netherlands, Poland …) — and Hungary, like Germany and the Netherlands, codes it
`98` (unspecified); SKELETON Arts 54–55 likewise leave it open, which is
defensible. The **PM's directional authority** (Germany Art 65
*Richtlinienkompetenz*) and the **numeric cabinet cap** (Ireland 7–15) are both
**uncoded** (§1) and rest on first-pass §8.1/§8.5.

### 2h. No-confidence machinery (Article 56) — cross-ref topic 04 §2d, topic 05 §2j

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Government / HoG is dismissable (`HOGDISS`=1) | 64% | 88% | **88%** | 40% | 100% | 1 |
| └ on "general dissatisfaction / no confidence" (`HOGDCOND_1`=1) | 53% | 81% | **80%** | 35% | 75% | 1 |
| └ the **first chamber** proposes the dismissal (`HOGPDISS_3`=1) | 52% | 77% | **77%** | 30% | 100% | 1 |

As topic 04 §2d: parliamentary removal of the government is **mainstream and
EU-concentrated** — dismissable 88% EUw, on a no-confidence ground 80% EUw, with
the first chamber as the moving body 77% EUw, and Hungary codes all three `1`. The
**constructive** qualifier SKELETON Art 56 adopts (no-confidence "only by electing
a successor") is **not coded** (§1); it rests on first-pass §7.1 and DECISIONS
2026-05-18. The nEU column (30–40%) confirms these are *parliamentary-system*
markers, thinning out in the presidential non-EU pool.

### 2i. Government regulatory power (Article 57)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| HoG has **decree / regulation power** (`HOGDEC`=1) | 24% | 38% | **38%** | 10% | 50% | **1** |

SKELETON Art 57 ("issues regulations **within the limits set by law**") is the
*constrained, delegated* regulatory register (its cited source is Germany Art 80,
delegated regulation). `HOGDEC` — "Does the Head of Government have decree power?"
— catches this at **38% EUw**: many EU constitutions vest ordinary rulemaking in
"the Government" through phrasings CCP does not score as "decree," so the cell
understates constrained regulatory authority. The decision-relevant point is the
*qualifier*: the legislature pass-2 (§2f) showed a **supermajority-locked
autonomous decree is essentially absent from the EU** and the autonomous-decree
abuse vector was peer-stripped (Latvia, Romania); Art 57's "within the limits set
by law" is the abuse-resistant version, and the constraint itself is the part
CCP cannot measure.

### 2j. Civil service and lawful administration (Article 58)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Protection against **illegal / ultra-vires administrative action** (`ILLADMIN`=1) | 42% | 58% | **56%** | 45% | 50% | 1 |
| **Meritocratic recruitment** of civil servants (`CIVIL`=1) | 30% | 19% | **19%** | 30% | 0% | 1 |

Art 58 has two limbs. "Public administration acts according to law … in service of
the public interest" maps to `ILLADMIN` (**56% EUw — mainstream**), and Hungary
codes it `1`. "The civil service rests on **merit** …" maps to `CIVIL`, a
**19%-EUw minority** — the 5 EU adopters are **Germany, Italy, Portugal, Slovenia,
Spain**, precisely Art 58's cited cluster (DE Art 33, PT Art 269) — and **Hungary
already codes `CIVIL=1`**. The **political-neutrality** limb of Art 58 is uncoded
(§1). §3 shows `CIVIL` is **rising** (+15 net post-1990).

### 2k. Armed forces and the commander-in-chief (Article 86)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| The armed forces are mentioned (`MILITARY`=1) | 86% | 100% | **100%** | 85% | 100% | 1 |
| Commander-in-chief is the **head of state** (`COMCHIEF`=1) | 66% | 77% | **76%** | 55% | 100% | 1 |
| Commander-in-chief is **"other"** — civilian defence min. / collegial (`COMCHIEF`=96) | 8% | 15% | **16%** | 20% | 0% | — |
| War declaration **approved by the first chamber** (`WARAP`=4) | 26% | 42% | **43%** | 15% | 100% | 8\* |
| War declaration **approved by both chambers** (`WARAP`=6) | 10% | 12% | **11%** | 15% | 0% | 8\* |

The armed forces are mentioned in **every EU constitution** (100% EUw). On
command, the codebook offers only **HoS (76% EUw)**, HoG, or "other (96)". The
**`COMCHIEF`=96 "other" cell (16% EUw) is the civilian-control cluster — Denmark,
Germany, Netherlands, Sweden** — i.e. the **German Art 65a civilian-defence-
minister model** Art 86 cites. SKELETON Art 86's operative principle, "[the armed
forces] are **subject to civilian command**," is *compatible with both* the
HoS-as-commander pattern (a civilian president, 76% EUw) and the civilian-minister
pattern (16% EUw): the variable assigns the office, the SKELETON asserts the
principle, and the two do not conflict (Hungary codes `COMCHIEF=1`).
Parliamentary authorisation of force is a sizeable EU practice (first-chamber
approval 43% EUw) but mostly lives in the emergency-powers articles (87–90), not
Art 86. \*`HU WARAP=8` ("no approval needed") is a war-declaration code, not a
SKELETON Art 86 design choice.

### 2l. Oversight (Article 45) and dissolution (Article 46) — cross-ref topics 04/05

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Interpellation / executive must report (`INTEXEC`∈1,2,3) | 64% | 81% | **80%** | 70% | 100% | 1 |
| Legislature may investigate the executive (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | 98 |
| The head of state may dissolve the legislature (`LEGDISS`=1) | 56% | 85% | **85%** | 50% | 50% | 1 |

As topics 04 §2d and 05 §2j/§2k: interpellation/reporting is 80% EUw, government
collective responsibility 89% EUw, government-dismissability 88% EUw, and
head-of-state dissolution 85% EUw — all mainstream. Hungary codes `INVEXE=98`
(committee-of-inquiry power absent from its current text), which SKELETON Arts
41/45 supply. The **conditional** nature of Art 46 dissolution is uncoded (topic
05 §1).

---

## 3. Provision durability (chronology evidence)

Method (identical to topics 01/03/04/05): for every `cowcode`, each variable's
values were walked in `year` order across all coded country-years (1789–2023);
residual codes (`0/90/96/97/98/99/NA`) skipped; consecutive identical states
collapsed; an **adopt→explicit-deny transition counts as a repeal**. A transition
is **within-system (W)** only when **both endpoints share the country's
currently-in-force `systid`** — a genuine within-system amendment-out, as distinct
from a *regime-replacement* recode at a new constitution's first year. (Applying
the both-endpoints test matters here: several apparent "peer removals" — Finland
1999, Netherlands 2002 dropping merit civil-service language, Romania/Lithuania
1991–92 dropping a deputy executive, Poland 1997 / Ukraine 1996 on the
no-confidence ground — are *new-constitution boundaries*, not amendments-out, and
fall away once both endpoints must share the current system.) The decision-relevant
slices are (a) within-current-system stability, (b) modern (≥1990) within-system
removals among **peers**, (c) directional switches in the categorical variables,
and (d) what is spreading now.

### 3a. Modern within-still-in-force-system removals — peer focus (hostile-witness)

**The dominant finding is uniform and positive: on essentially every executive
adopt/deny variable there are ZERO modern within-system removals among the peer
pool (EU ∪ nEU ∪ cand).** Walking `HOSDISS`, `HOSPARD`, `LEGAPP`, `HOGDISS`,
`HOGDCOND_1`, `CABINET`, `MILITARY`, `ILLADMIN`, `HOSADISS_8`, `OVERRIDE`,
`HOSIMM` and `LEGDISS`, **not one** EU member, non-EU democracy, or candidate has
amended the provision *out* of its current constitution since 1990 (both-endpoints
test). Specifically:

- **Provisions to remove the head of state (`HOSDISS`): zero peer removals**, net
  **+28** post-1990 — and the **Constitutional-Court-as-trier (`HOSADISS_8`) is
  zero peer removals and net +10 (rising)**. The Art 51 impeachment architecture
  is durable *and* spreading.
- **Promulgation (`LEGAPP`): zero changes within any current system, ever
  (0 modern)** — the most stable provision in the topic; with the **overridable
  veto (`OVERRIDE`) also at zero changes**, Art 49's promulgation/return design is
  rock-solid.
- **Pardon (`HOSPARD`): zero peer removals. Cabinet (`CABINET`): zero changes
  within any current system (rock-stable). Government-dismissability (`HOGDISS`):
  zero peer removals**, net +9. **The armed-forces mention (`MILITARY`): zero peer
  removals.** **Lawful-administration protection (`ILLADMIN`): zero peer
  removals**, net **+23** (one of the fastest-spreading provisions in the topic).
- **The no-confidence ground (`HOGDCOND_1`): zero peer within-system removals.**
  The Poland 1997 and Ukraine 1996 "drops" that appear in a naïve cross-system
  walk are **constructive-recode artifacts** (topic 04 §3b): introducing the
  *constructive* vote turns off the "general dissatisfaction" checkbox while
  *strengthening* the mechanism — exactly what SKELETON Art 56 does.

### 3b. The one genuine hostile-witness churner — presidential decree power

**`HOSDEC` (Art 49) is the single executive power peers actively shed.** It is
**net −2 post-1990**, the only executive variable that is net-negative, with a
modern **within-system** peer removal (**Ukraine 2004**) and, counting
new-system adoptions that *omitted* it, a de-concentration pattern across
**Latvia, Poland, Montenegro, Serbia** (topic 04 §3b). SKELETON Art 49's omission
of a general presidential decree power is therefore both the trend-aligned
refinement and a direct abuse-resistance gain — and it drops a power Hungary's
current text carries (`HU HOSDEC=1`).

One **minor** hostile-witness item: **merit civil service (`CIVIL`, Art 58)** shows
a within-system peer drop at **Netherlands 2002**. But `CIVIL` is **net +15
(rising)**, only 19% EUw, and the Netherlands retained merit recruitment in
ordinary law; the drop is a constitutional-housekeeping recode, not a repudiation.
Surfaced for the human; it does not unsettle Art 58 (which Hungary already codes).

### 3c. Directional switches in the categorical variables (peers)

**Head-of-state selection (`HOSELECT`) — the modern current runs toward DIRECT
election (the Article 47 hostile-witness, cross-ref topic 04 §3c).** Post-1990,
peer moves ran **9 toward direct** (Bulgaria 1991, Romania 1991, Lithuania 1992,
Poland 1992, Ukraine 1991, Serbia 1992/2006, Montenegro 2006, Taiwan 1992)
against **2 toward indirect** (Estonia 1992; Serbia transiently 2003). Hungary's
indirect-election choice is the minority **and** runs against the dominant
direction of travel — defensible (every ceremonial-president republic keeps it and
none has reversed) but trend-bucking, exactly as topic 04 flagged.

**Head-of-state term limits (`HOSTERML`) — the modern current runs TOWARD limits,
never away (the key Article 48 result).** Of the 6 peer moves post-1990, the
substantive ones all *tighten or impose* a cap: **Serbia 1992, Lithuania 1992 and
South Africa 1996 each moved from "no limit" (`5`) to a two-term cap**; the others
(Brazil 1997, Israel 1998, Taiwan 2000) rearrange *among* limit types. **No peer
weakened or abolished a presidential term limit in the modern period.** (The
classic autocratic term-limit-removal move appears only outside the peer pool.)
This is strong, hostile-witness-clearing support for Art 48's two-term cap.

**Head-of-government selection (`HOGELECT`) — peers moved INTO the multi-body
model.** Post-1990, **Bulgaria 1991 and Romania 1991 both switched from
"legislature alone" to "multi-body appointed" (`=4`)** — toward Hungary's Art 53
design; Finland moved the other way (to legislature-alone, its 1999 parliamentary
turn); Israel's 1992 direct-PM-election experiment was reversed in 2003. The
88%-EUw multi-body pattern (§2f) is the stable attractor.

**Commander-in-chief (`COMCHIEF`) — near-frozen, with the one peer shift running
toward CIVILIAN command.** Only 3 directional moves worldwide post-1990 and **zero
peer moves between HoS and HoG**; the sole peer change is **Netherlands 2002**
moving command *off* the head of state to the civilian-minister/"other" model
(`=96`). The assignment is the most stable categorical in the topic, and what
movement exists supports Art 86's "civilian command" principle.

### 3d. What is spreading (post-1990 net additions)

| Provision | net post-1990 |
|---|---:|
| Protection vs. illegal administration (`ILLADMIN`, Art 58) | **+23** |
| Head-of-state removal provisions (`HOSDISS`, Art 51) | **+28** |
| Interpellation / executive reporting (`INTEXEC`, Art 45) | +16 |
| Merit civil service (`CIVIL`, Art 58) | +15 |
| Deputy executive (`DEPEXEC`, Art 48/54) | +14 |
| Const.-Court approval of HoS removal (`HOSADISS_8`, Art 51) | +10 |
| HoS dissolves the legislature (`LEGDISS`, Arts 46/49) | +10 |
| Government dismissable (`HOGDISS`, Arts 45/56) | +9 |
| Pardon (`HOSPARD`, Art 49) | +5 |
| **Presidential decree power (`HOSDEC`, Art 49)** | **−2 (the only net-negative)** |

The Article 51 removal architecture (`HOSDISS` +28, `HOSADISS_8` +10), lawful
administration (`ILLADMIN` +23) and executive accountability (`INTEXEC` +16,
`HOGDISS` +9) are all *rising*; merit civil service (`CIVIL` +15) is rising from a
low base. The lone provision contracting is the one SKELETON omits — presidential
decree power.

---

## 4. SKELETON design check

Scope: the fifteen articles tagged `the-executive` — **45, 46** (Part V), **47,
48, 49, 50, 51** (Part VI), **52, 53, 54, 55, 56, 57, 58** (Part VII), **86**
(Part XIV). Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥50% EUw +
stable; **Defensible minority** 20–50% EUw + durable where adopted; **Outlier**
<20% EUw OR repealed in ≥3 peer systems. Every cell points to a §2/§3 number.
Articles 45, 47, 49, 50 and 52 carry their canonical verdicts in topic 04 §4;
reproduced here in brief.

### Article 45 — Oversight and accountability of the executive

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government collectively responsible; members may question, Government must respond | `CABCOLL` 89% EUw, `HOGDISS` 88% EUw, `INTEXEC` 80% EUw (2a/2l) | zero peer removals (3a) | **Mainstream** (topic 04 §4). |

### Article 46 — Dissolution and end of term

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Term ends with the new Assembly; President may dissolve **only in the cases set out** | `LEGDISS`=1 (HoS dissolves) 85% EUw (2l) | no peer moved to no-dissolution in the modern period (topic 05 §3c) | **Mainstream** on the dissolving organ; the **conditional / cooling-off limits** are uncoded (§1) and rest on first-pass §10 and the Art 56 confidence machinery. |

### Article 47 — Status and election of the President

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Indirect election by the National Assembly** | `HOSELECT`=3 **35% EUw among the 20 EU republics** (direct is 65%) (2b) | durable in every ceremonial-president republic that uses it (DE, IT, GR, EE, LV, MT); **but the post-1990 current runs toward DIRECT** — 9 peer moves to direct vs 2 to indirect (3c) | **Defensible minority — flag for human review** (topic 04 §4). Not an Outlier (35% EUw, durable; DECISIONS 2026-05-18 rival-mandate rationale), but the minority **and** trend-bucking option; the Czech code padding the indirect count is stale. |
| Five-year term | term = 5 in 12 of 20 EU republics (2b) | stable | **Mainstream.** |
| Oath before the National Assembly | `OATH`=1 93% EUw (2b) | durable (topic 04 §3a) | **Mainstream** (corroborates DECISIONS 2026-05-28). |

### Article 48 — Term and replacement of the President

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| May be **re-elected once** (a two-term cap) | either two-term cap `HOSTERML`∈2,4 = **81% of EU republics**; `HU=2` (2c); explicit no-limit is 0% of EU republics | **peers moved TOWARD limits, never away** (Serbia, Lithuania, South Africa 5→capped); no peer weakened a term limit post-1990 (3c) | **Mainstream** — the two-term cap is the EU-republic consensus and the strengthening direction; the successive-vs-total nuance (DE `=4` vs `HU=2`) is a drafting detail inside the consensus. |
| Speaker exercises functions on vacancy until a new President is elected | `HOSSUCC`=1 (normal process runs) **80% EUw among EU republics**; `DEPEXEC` 59% EUw (2c); `HU=1` | durable | **Mainstream** — the interim-office-holder-then-normal-election pattern; DE/BG/PT code the adjacent line-of-succession (`=4`), also mainstream. |

### Article 49 — Powers and duties of the President

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Promulgates laws (with reasoned return, per Art 42) | `LEGAPP`=1 76% EUw; `OVERRIDE`=1 56% EUw (2d) | rock-stable — 0 within-system changes ever (3a) | **Mainstream.** |
| Power of pardon under conditions set by law | `HOSPARD`=1 96% EUw (2d) | zero peer removals (3a) | **Mainstream** (near-universal). |
| Concludes treaties; accredits/receives diplomats; represents the state | `HEADFORN`=1 (HoS is foreign representative) 83% EUw (2d) | durable | **Mainstream.** |
| Convenes/dissolves the Assembly (per Arts 46, 48) | `LEGDISS`=1 85% EUw (2d) | — | **Mainstream**; free-vs-conditional limits uncoded (§1). |
| *(No general decree power)* | `HOSDEC`=1 is 56% EUw but **net −2 post-1990**, peer-stripped (Ukraine within-system; Latvia/Poland/Montenegro/Serbia) (2d/3b); `HU HOSDEC=1` | the only contracting HoS power | **Restraint is well-founded — surface as a positive.** SKELETON's omission aligns Hungary with the de-concentration trend and drops a power its current text carries (topic 04 §4). |

### Article 50 — Countersignature and accountability

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Presidential acts require PM/ministerial countersignature, parking responsibility on the Government | **no CCP code** — zero codebook hits for "countersign" (§1) | — | **Not testable** (topic 04 §4). First-pass §4.3 documents countersignature as near-universal in the parliamentary peer set (DE Art 58, IT Art 89, NL, ES, AT, NO with personal liability); CCP can neither corroborate nor rebut. |

### Article 51 — Removal and incapacity of the President

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Removal **only by the Constitutional Court** on the **initiative of 2/3 of the National Assembly**, for grave constitutional violation or serious offence | removal provisions exist in **100% of EU republics** (`HOSDISS`); first chamber initiates `HOSPDISS_2` **60% EUw (EU-rep)**; **Const. Court decides `HOSADISS_8` 34% EUw (EU-rep)**; grounds constitution-violation 40% / serious-offence 50% (EU-rep) (2e); `HU` codes all of these | `HOSDISS` zero peer removals, **+28**; `HOSADISS_8` zero peer removals, **+10 (rising)** (3a/3d) | **Mainstream-to-Defensible, and a strong positive.** The removal *power* is universal among EU republics and durable; the **Constitutional-Court-as-trier** is a 34%-EUw **Defensible minority** but it is the **German/Italian/Austrian impeachment model** (Art 51's DE Art 61 / IT Art 90 sources; adopters BG, HR, CZ, DE, IT, SK, SI) — and Hungary already codes it. No outlier signal. |

### Article 52 — Status and composition of the Government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| The Government (PM + Ministers) exercises the executive function | dual executive `EXECNUM`=3 92% EUw; cabinet `CABINET`=1 100% EUw (2a) | `CABINET` rock-stable (3a) | **Mainstream** (topic 04 §4). |
| PM-led cabinet, collectively responsible | `CABCOLL` any-collective 89% EUw (2a) | durable | **Mainstream.** |

### Article 53 — Formation of the Government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| President proposes a PM candidate; Assembly elects by absolute majority; dissolution after three failed attempts | HoG via **multi-body process incl. legislature** `HOGELECT`=4 **88% EUw** (2f); `HU=4` | durable; **Bulgaria & Romania moved INTO the multi-body model** post-1990 (3c) | **Mainstream** on the appointment architecture. The **three-attempt / 60-day window** and the **caretaker continuity** rule are uncoded (§1); the timing rests on first-pass §6.1/§6.6 (DE Art 63, ES Art 99, GR Art 37). |

### Article 54 — The Prime Minister

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| PM directs the Government and appoints/dismisses Ministers | **HoG appoints the cabinet** `CABAPPT_2`=1 **69% EUw** (2g); `HU=1` | durable | **Mainstream** on the appointment power. |
| PM's legislature membership **left open** | `HOGLEGR` is genuinely split in the EU; `HU=98`, with DE/NL/HR/LV/PL also unspecified (2g) | — | **Defensible / Mainstream** — leaving it open is a well-populated EU option. |
| PM sets the general guidelines of policy (*Richtlinienkompetenz*) | **no CCP code** (§1) | — | **Not testable.** Universal in the qualitative peer set (first-pass §8.5: DE Art 65, also ES, IT, GR, SI, PL). |

### Article 55 — Ministers and ministries

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Ministers head ministries; individually responsible; structure set by law | cabinet mentioned `CABINET`=1 100% EUw (2g) | rock-stable (3a) | **Mainstream.** |
| *(No numeric cabinet cap)* | **no CCP code** — cabinet size is uncoded (§1) | — | **Not testable.** The Irish 7–15 cap (first-pass §8.1) is a pure import the data can neither support nor rebut; surfaced in §5/§6. |

### Article 56 — Constructive vote of no confidence

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| No confidence **only by electing a successor** (constructive) | bare no-confidence `HOGDISS` 88% EUw, ground `HOGDCOND_1` 80% EUw, first-chamber proposer `HOGPDISS_3` 77% EUw (2h); the **constructive requirement is uncoded** (§1) | `HOGDISS`/`HOGDCOND_1` zero peer removals; Poland/Ukraine "drops" are constructive-recode artifacts (3a) | **Mainstream** as a bare no-confidence power; the **constructive** refinement — the most important mechanism in the first-pass file — is invisible to CCP and rests on first-pass §7.1 and DECISIONS 2026-05-18. |

### Article 57 — Powers and duties of the Government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government directs policy and administration; **issues regulations within the limits set by law** | `HOGDEC`=1 (regulation/decree power) **38% EUw** (2i); `HU=1` | durable where adopted | **Defensible minority on the coded variable**, but the operative restraint is the **"within the limits set by law"** qualifier (Art 57's DE Art 80 delegated-regulation source), which is the abuse-resistant register; an *autonomous* decree power is what the legislature pass-2 (§2f) and §3b show peers strip — Art 57 avoids it. |

### Article 58 — Civil service and public administration

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Public administration acts according to law, impartially, in the public interest | `ILLADMIN`=1 **56% EUw** (2j); `HU=1` | zero peer removals; **+23 post-1990** (3a/3d) | **Mainstream.** |
| The civil service rests on **merit**, professionalism, political neutrality | `CIVIL`=1 **19% EUw** (5 EU: DE, IT, PT, SI, ES — Art 58's cited cluster) (2j); `HU=1` | **rising (+15)**; one within-system peer drop (NL 2002, a housekeeping recode) (3b/3d) | **Defensible minority** — a 19%-EUw but rising, durable, pro-good-governance provision that Hungary already codes and whose adopters are Art 58's exact sources. The **neutrality** limb is uncoded (§1). |

### Article 86 — The armed forces and national defence

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| The armed forces serve defence/sovereignty and are **subject to civilian command** | armed forces mentioned `MILITARY`=1 **100% EUw**; commander-in-chief is the HoS 76% EUw or a civilian minister/"other" 16% EUw (the DE/DK/NL/SE cluster) (2k); `HU COMCHIEF=1` | `MILITARY` zero peer removals; `COMCHIEF` near-frozen, the one peer shift (NL 2002) running toward civilian command (3a/3c) | **Mainstream.** "Civilian command" is the operative principle, satisfied by both the HoS-commander (76% EUw) and civilian-minister (16% EUw) patterns; the German Art 65a model Art 86 cites is the `COMCHIEF`=96 cluster. CCP codes the *office*, not the *principle* — the civilian-control assertion itself is the part that rests on first-pass §9. |

**Overall:** **no in-scope SKELETON choice is an Outlier** (none is <20% EUw, and
none is a ≥3-peer flip-flop). Eleven of the fifteen articles' testable choices are
**Mainstream and durable**. The **Defensible-minority** items are **Article 47**
(indirect presidential election, 35% EUw among EU republics, durable but
trend-bucking — the single most decision-relevant surfacing, shared with topic
04), **Article 51**'s Constitutional-Court-as-trier (34% EUw, but the DE/IT/AT
impeachment model and already Hungary's design), **Article 57**'s coded
regulation power (38% EUw, with the abuse-resistant "within the limits of law"
qualifier uncoded), and **Article 58**'s merit-civil-service limb (19% EUw, but
rising and already Hungary's design). The single most important *new* finding is
**positive**: **Article 51's removal architecture — first-chamber initiative +
Constitutional-Court decision for constitutional violation / serious offence —
matches the durable, rising EU-republic impeachment model cell-for-cell and is
already coded in Hungary's text.** As in topic 04, the heaviest abuse-resistance
provisions — the **countersignature** rule (50), the **constructive** qualifier on
no-confidence (56), the **PM's directional authority** (54), the **cabinet cap**
(55), the **formation timing and caretaker rule** (53), and the **conditional
dissolution** limits (46) — are **not coded by CCP** and continue to rest on the
first-pass record.

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. The executive provisions clearing ≥66% EUw:

| ≥66%-EU provision | EUw | Already in SKELETON? |
|---|---:|---|
| Cabinet / ministers named (`CABINET`) | 100% | Yes — Arts 52, 55 |
| Armed forces mentioned (`MILITARY`) | 100% | Yes — Art 86 |
| Pardon power (`HOSPARD`) | 96% | Yes — Art 49 |
| Office-holder oath (`OATH`) | 93% | Yes — Art 47 |
| Dual-executive parliamentary structure (`EXECNUM`=3) | 92% | Yes — Arts 52, 47 |
| Cabinet collective responsibility (`CABCOLL`) | 89% | Yes — Arts 45, 52 |
| Government dismissable / no-confidence (`HOGDISS`) | 88% | Yes — Arts 45, 56 |
| Multi-body HoG investiture (`HOGELECT`=4) | 88% | Yes — Art 53 |
| Head-of-state dissolves the legislature (`LEGDISS`) | 85% | Yes — Arts 46, 49 |
| Provisions to remove the head of state (`HOSDISS`) | 85% | Yes — Art 51 |
| Head-of-state foreign-affairs representation (`HEADFORN`) | 83% | Yes — Art 49 |
| Interpellation / executive reporting (`INTEXEC`) | 80% | Yes — Art 45 |
| First chamber proposes no-confidence (`HOGPDISS_3`) | 77% | Yes — Art 56 |
| Commander-in-chief specified (`COMCHIEF`=1/2/96) | ~92% | Yes — Art 86 |
| Promulgation / approval of laws (`LEGAPP`) | 76% | Yes — Arts 42, 49 |
| Two-term presidential cap (`HOSTERML`∈2,4, EU-rep) | 81% (EU-rep) | Yes — Art 48 |

**No candidate addition is recommended for topic 06.** Every executive provision
that clears the ≥66%-EU threshold is already placed in the SKELETON. The next tier
(50–65% EUw — `HOSADISS_8` Const.-Court removal 34% but already in Art 51,
`ILLADMIN` 56% in Art 58, `OVERRIDE` 56% in Art 49, `DEPEXEC` 59% adjacent to Art
48, `HOSDEC` 56% omitted **on purpose**) is likewise covered, and in the one case
where the data point *toward* a provision the SKELETON omits — presidential
**decree power** (`HOSDEC` 56% EUw) — the abuse-resistance test (PLAN §7) and the
durability evidence (§3b, net-negative and peer-stripped) both argue **against**
adding it. The SKELETON's omission is correct, not a gap.

Two **first-pass-recommended** additions are *uncoded* and so cannot clear a
prevalence bar, but are surfaced for the human (see §6): an **explicit
caretaker-government continuity clause** (Art 53; first-pass §15.2(10),
near-universal in DE/FI/ES/SI/SK/HR text) and a **numeric cabinet cap** (Art 55;
the Irish 7–15 device, first-pass §8.1).

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **Article 51 is the topic's strongest new evidence-backed match.** Removal of
   the head of state by the **Constitutional Court** on a **two-thirds parliamentary
   initiative** for **constitutional violation / serious offence** is the durable,
   rising EU-republic impeachment model: removal provisions exist in 100% of EU
   republics, first-chamber initiative is 60% EUw (EU-rep), the
   Constitutional-Court-as-trier is 34% EUw (EU-rep) with **zero peer removals and
   +10 net post-1990**, and Hungary already codes every limb (§2e, §3a/§3d). The
   adopters of the court-tried variant — Bulgaria, Croatia, Czechia, Germany,
   Italy, Slovakia, Slovenia — are Art 51's DE/IT source family.
2. **The two-term presidential cap (Art 48) is doubly safe.** 81% of EU republics
   cap the presidency at two terms and **no peer weakened a term limit post-1990**
   — the modern moves all ran *toward* limits (§2c, §3c). Explicit no-limit is 0%
   among EU republics.
3. **No peer has removed the executive accountability toolkit from a standing
   constitution.** Zero modern within-system peer removals on `HOSDISS`, `HOSPARD`,
   `LEGAPP`, `HOGDISS`, `HOGDCOND_1`, `CABINET`, `MILITARY`, `ILLADMIN`,
   `HOSADISS_8`, `OVERRIDE`, `HOSIMM`, `LEGDISS` (§3a) — anchor-grade reassurance
   for Parts VI–VII.
4. **Dropping presidential decree power is trend-aligned, not idiosyncratic.**
   `HOSDEC` is the only net-negative executive power (peer-stripped Ukraine
   within-system; Latvia/Poland/Montenegro/Serbia by omission), and SKELETON Art 49
   drops a power Hungary's current text carries (`HU HOSDEC=1`) (§2d/§3b). Mirrors
   topic 04 §6a(3).
5. **Government formation moves with the trend.** The multi-body investiture
   (`HOGELECT`=4) is 88% EUw and **Bulgaria and Romania switched into it** post-1990
   (§2f/§3c); Art 53's architecture is on the strongest footing (the *timing* is a
   first-pass call).

### 6b. SKELETON items flagged for human review (not edits)

- **Article 47 — indirect presidential election is the minority *and* trend-bucking
  choice** (35% EUw among EU republics; 9 peer moves to direct vs 2 to indirect
  post-1990; the Czech code padding the indirect count is stale). Defensible (every
  ceremonial-president republic keeps it; DECISIONS 2026-05-18 rival-mandate
  rationale) but the comparative default now points the other way. Unchanged from
  topic 04 §6b — **the single most decision-relevant surfacing in this cluster.**
- **Article 48 — successive vs total two-term cap.** "Re-elected once" is
  mainstream either way, but the primary source (DE Art 54(2)) codes *two
  successive* (`HOSTERML`=4) while Hungary's existing text codes *two total*
  (`=2`); the human may wish to make the successive/non-successive question explicit
  rather than leave it to interpretation (§2c).
- **Article 57 — the coded regulation power is a 38%-EUw minority**, but the
  abuse-resistant content is the **"within the limits set by law"** qualifier,
  which CCP cannot see; the concern is only that an *autonomous* decree reading must
  be foreclosed in the drafted text (§2i, cross-ref legislature pass-2 §2f).
- **Article 58 — merit civil service is a 19%-EUw minority** (rising, and Hungary's
  own coding), confined to DE/IT/PT/SI/ES. Defensible and pro-good-governance, but
  the human should note it is a minority device and that its **political-neutrality**
  limb is uncoded (§2j).
- **Article 86 — `COMCHIEF` codes the office, not the principle.** "Civilian
  command" is compatible with the 76%-EUw HoS-commander pattern and the 16%-EUw
  civilian-minister pattern alike; if the drafter intends the German Art 65a
  civilian-defence-minister model specifically, that is the `COMCHIEF`=96 minority
  (DK/DE/NL/SE) and should be stated in terms, not left to "civilian command" alone
  (§2k).

### 6c. Coding gaps recorded (untestable in CCP v5)

Surfaced, not resolved — all governed by the first-pass qualitative file: the
**countersignature** requirement (Art 50 — zero codebook hits), the **constructive**
variant of no-confidence (Art 56), the **PM's directional authority /
*Richtlinienkompetenz*** (Art 54), the **numeric cabinet cap** (Art 55), the
**three-attempt / 60-day formation window** and the **caretaker-government
continuity** rule (Art 53), the **conditional / cooling-off limits on dissolution**
(Art 46), and the **political-neutrality** limb of the civil service (Art 58). CCP
codes executive *machinery*, not these principles.

### 6d. Open questions for the reconciliation pass

1. **Article 47 presidential election** (the live one, shared with topic 04): retain
   indirect election by the National Assembly (35% EUw among EU republics, durable,
   trend-bucking), or reconsider given the strong post-1990 peer current toward
   direct election? First-pass and DECISIONS argue retain; pass-2 adds only that the
   comparative default now points the other way and that the ceremonial-president
   cluster (DE, IT, GR, EE, LV, MT) is the right reference set.
2. **Article 53 caretaker government**: add an explicit outgoing-government
   continuity clause (first-pass §15.2(10), near-universal in peer *text* but
   uncoded in CCP), or rely on the constructive-no-confidence design to avoid any
   gap? Prevalence cannot speak to this; it is a first-pass / drafting call.
3. **Article 55 cabinet cap**: adopt the Irish 7–15 numeric cap (first-pass §8.1, a
   pure import the data cannot weigh), or leave cabinet size to ordinary law?
4. **Article 48 term-limit drafting**: make the successive-vs-total two-term rule
   explicit (DE `=4` vs Hungary's existing `=2`), given that both are inside the
   81%-EU-republic two-term consensus but the wording currently leaves it open.

Pass-2 research 06 complete: the-executive

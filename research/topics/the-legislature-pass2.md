# Topic 05 — The Legislature (pass 2)

*Quantitative complement to `research/topics/the-legislature.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Great Colombia 1830, the pre-1871 German principalities,
Austria-Hungary 1918, Weimar Germany 1945, Republic of Vietnam 1975, etc.).
Dropping those 15 leaves **N = 200 in-force constitutions** — the same
denominator topics 01, 03 and 04 pass-2 use.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023). All 26 EU, 20 nEU and 4 cand peers are present and
fully coded on the Legislature block.

Most variables are `1 = Yes / 2 = No` with `90 = left to ordinary law`,
`96 = other`, `97/98 = undetermined/not specified`, `99 = not applicable`;
richer schemes (immunity type, override threshold, who-dissolves) are noted per
variable. Rates count only the substantive "adopted" value(s); the residual
codes fall into the denominator but not the numerator.

**Overlap with topic 04.** Three in-scope articles — **37** (composition),
**42a** (cardinal Acts) and **45** (executive oversight) — are also tagged
`structure-of-government-separation-of-powers`, where they received their
canonical structural treatment (`structure-of-government-separation-of-powers-pass2.md`
§2e/§2f/§2d). This file re-reports them through the **legislature-internal**
lens and cross-references topic 04 rather than re-deriving the constitutional-court
or dual-executive machinery. The new contribution here is the legislature's own
plumbing: **immunity** (Art 39), **term length and electoral-system
specification** (Art 38), **sessions/quorum/committees** (Arts 40–41),
**legislative initiative, promulgation and veto-override mechanics** (Art 42),
the **budget-bill and treaty-ratification special processes** (Arts 43–44), and
**dissolution** (Art 46).

**The coding caveat that dominates this topic.** CCP codes the *machinery* of a
legislature unusually well — the immunity type, the term length, who may
initiate and promulgate, the override threshold, the budget and treaty special
processes — and several of those produce sharp, decision-relevant numbers. But
the provisions that carry the *abuse-resistance* weight are mostly **invisible**:
the **immunity waiver threshold** (Art 39 — the actual lever; Sweden's 5/6 is
uncoded, only the absolute/limited *type* is coded), the **free mandate** (Art 37,
recorded as a gap in topic 04), the **self-adopted rules of procedure** and
**"majority of votes cast"** default (Art 40), the **closed-list breadth** of
cardinal Acts (Art 42a — topic 04 §2f), the **budget rollover** rule (Art 43),
the **conditional** nature of dissolution (Art 46), and the **constructive**
variant of no-confidence (Art 45 → 56, topic 04). For each of these the
first-pass qualitative file remains the governing evidence.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). Sections used:
**Legislature → Form and Structure (52), First Chamber (53–57), Removal and
Replacement (63), Oversight Powers (65), Legislation (66–68), Special Legislation
(69), Rules and Restrictions (69–72)**; and, for Article 44 only,
**International → Treaties (115–116)**.

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[LEGISL]` | v190 | Legislature Form/Structure (52) | 1 a central representative body exists / 2 No | 37 |
| `[HOUSENUM]` | v191 | Legislature Form/Structure (52) | 1 "0" / **2 unicameral** / **3 bicameral** | 37 |
| `[LHLEAD]` | v198 | First Chamber (53) | who presides (2 = a member of the first/only chamber) | 40 |
| `[LHSEATS]` | v199 | First Chamber (53) | seat count (open-ended; "0" = not fixed in the constitution) | 37 |
| `[LHLEGIS]` | v200 | First Chamber (53) | 1 first/only chamber may legislate / 2 No | 37 |
| `[LHSELECT_3]` | v202 | First Chamber (54) | checkbox: members **elected by citizens** (1 appointed / 2 elite group / 3 citizens) | 38 |
| `[LHELSYS]` | v204 | First Chamber (54) | **1 one method / 2 two methods (mixed) / 3 yes, no details / 4 No** / 90 left to law | 38 |
| `[LHTERM]` | v222 | First Chamber (56) | maximum term length in years (integer; 90 left to law; 98 not specified) | 38 |
| `[IMMUNITY]` | v260 | Removal/Replacement (65) | **1 absolute / 2 limited / 3 none** / 90 left to law | 39 |
| `[INTEXEC]` | v261 | Oversight Powers (65) | 1 call executive to report / 2 must report / 3 both / 4 neither | 45 |
| `[INVEXE]` | v262 | Oversight Powers (65) | 1 legislature may investigate executive / 2 No | 41, 45 |
| `[LEG_IN_*]` | v263 | Legislation (66) | checkboxes: who may initiate (2 HoG, 3 Gov, 5 member, 7 public, …) | 42 |
| `[LEGSUPR]` | v264 | Legislation (66) | 1 a supermajority is needed for **some** legislation | 42a |
| `[LEGAPP]` | v270 | Legislation (66) | who approves/rejects a passed bill (1 HoS … 5 no approval needed) | 42 |
| `[LEGAPPDF]` | v271 | Legislation (67) | default mode (1 becomes law / 2 rejected / 3 returned / **4 executive must act**) | 42 |
| `[OVERRIDE]` | v273 | Legislation (68) | 1 a veto can be overridden | 42 |
| `[OVERPCT]` | v275 | Legislation (68) | override threshold (**2 majority / 3 3-5 / 4 2-3 / 5 3-4 / 6 unspec.**) | 42 |
| `[SPECLEG_1]` | v276 | Special Legislation (69) | checkbox: the constitution provides for **Organic Law** | 42a |
| `[SPECLEG_2]` | v276 | Special Legislation (69) | checkbox: the constitution provides for **Budget Bills** (a special budget process) | 43 |
| `[EXSESS_*]` | v297 | Rules and Restrictions (69) | checkboxes: who may convene an **extraordinary session** | 40 |
| `[PUBMEET]` | v301 | Rules and Restrictions (71) | 1 meetings (generally) **public** / 2 private | 40 |
| `[QUORUM]` | v304 | Rules and Restrictions (72) | 1 a quorum is required for a valid session | 40 |
| `[QUORUMW]` | v305 | Rules and Restrictions (72) | quorum as % of membership (open-ended; "0" = unspecified) | 40 |
| `[COMMIT]` | v307 | Rules and Restrictions (72) | 1 legislative committees are mentioned | 40, 41 |
| `[LEGDISS]` | v255 | Removal/Replacement (63) | who may dissolve the legislature (1 HoS … 5 itself / 98 none specified) | 46 |
| `[TREAT]` | v490 | Treaties (115) | 1 the constitution mentions international treaties | 44 |
| `[TREATAP_4]` | v492 | Treaties (116) | checkbox: the **first/only chamber approves treaties** | 44 |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; revisited in §4/§6):

- **The free legislative mandate** (Article 37, "members exercise their mandate
  freely"). Not coded (also recorded by topic 04 §1).
- **The immunity *waiver threshold*** (Article 39). `IMMUNITY` codes only the
  *type* (absolute / limited / none); whether lifting immunity needs a simple
  majority, 2/3 or Sweden's 5/6 — the actual abuse-resistance lever the
  first-pass file (§3g, §6) emphasises — is **not coded**. **The single most
  decision-relevant gap in the topic.**
- **Self-adopted rules of procedure** and the **"majority of votes cast" default**
  (Article 40). The presence of a quorum (`QUORUM`) and of committees (`COMMIT`)
  is coded; the autonomy-of-procedure principle and the default decision rule are
  not.
- **The closed-list *breadth* of cardinal Acts** (Article 42a). `SPECLEG_1`
  records only that an organic-law category *exists*, not how wide it is — the
  whole abuse-resistance question (topic 04 §2f, §4).
- **Budget rollover** if no budget is adopted in time (Article 43). `SPECLEG_2`
  records that a special budget process exists; the fall-back rule (previous
  budget continues) is not coded.
- **The conditional / cooling-off limits on dissolution** (Article 46).
  `LEGDISS` codes *who* may dissolve, not the free-vs-conditional distinction
  the first-pass file (§4h, §8) treats as the keystone check.
- **The *constructive* variant of no-confidence** (Article 45 → 56). Recorded as
  a gap by topic 04 §1.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the
EU-26; `nEU` (n = 20) and `cand` (n = 4) are raw. `HU` = Hungary's coded value.

### 2a. Composition (Article 37) — cross-ref topic 04 §2e

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| A representative legislature exists (`LEGISL`=1) | 93% | 100% | **100%** | 100% | 100% | 1 |
| **Unicameral** (`HOUSENUM`=2) | 52% | 50% | **51%** | 40% | 100% | 2 |
| First/only chamber may legislate (`LHLEGIS`=1) | 92% | 100% | **100%** | 100% | 100% | 1 |
| Constitution fixes a specific seat count (`LHSEATS` = a number) | 50% | 62% | **61%** | 45% | 75% | 0\* |

Identical to topic 04 §2e (the canonical treatment). Unicameralism is a 51%-EUw
near-coin-flip; fixing the seat count is the 61%-EUw majority practice. \*`HU
LHSEATS=0`: Hungary's current text does **not** fix the count — SKELETON Art 37's
"one hundred and ninety-nine members" moves *toward* the EU majority. The **free
mandate** in Art 37 is uncoded (§1).

### 2b. Election and term (Article 38)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Members **elected by citizens** (`LHSELECT_3`=1) | 88% | 100% | **100%** | 95% | 100% | 1 |
| **Four-year term** (`LHTERM`=4) | 33% | 69% | **69%** | 55% | 75% | **4** |
| Five-year term (`LHTERM`=5) | 45% | 19% | **19%** | 25% | 25% | — |
| Constitution **specifies the electoral system** (`LHELSYS`∈1,2,3) | 43% | 62% | **63%** | 60% | 0% | **90** |
| Electoral system left to ordinary law / unspecified (`LHELSYS`∈4,90) | 48% | 38% | **37%** | 35% | 100% | 90 |

Direct election of members is **universal in the EU** (100% EUw). The **four-year
term is the clear EU norm** (69% EUw; the 18 four-year EU states are Austria,
Bulgaria, Croatia, Czech Republic, Denmark, Estonia, Finland, Germany, Greece,
Latvia, Lithuania, Netherlands, Poland, Romania, Slovakia, Slovenia, Spain,
Sweden). Five-year terms are a 19%-EUw minority (Belgium, Cyprus, Italy,
Luxembourg, Malta); Ireland codes 7 (the constitutional ceiling, ordinary law
sets less), France and Portugal leave it uncoded. Hungary's four-year term sits
with the majority.

The **electoral-system cell is the decision-relevant one**: **63% EUw specify the
electoral system in the constitution** (16 EU states — Austria, Belgium, Czechia,
Estonia, Finland, Ireland, Italy, Latvia, Luxembourg, Malta, Netherlands, Poland,
Portugal, Slovenia, Spain, Sweden), while **Hungary codes `LHELSYS=90` — "left
explicitly to non-constitutional law."** SKELETON Art 38's "proportional or
mixed, set out in a cardinal Act" constitutionalises the *type* and so moves
Hungary from the non-specifying minority **toward** the 63%-EUw majority — the
PR-floor that PLAN §7 and first-pass §3c call for. (Note: CCP's `LHELSYS` codes
*whether* the system is specified and *one vs two methods*, **not** PR vs
majoritarian; no EU state codes value 2 "mixed". The PR-vs-majoritarian content
and the suffrage qualifiers "universal, equal, direct, secret" are suffrage-side
and sit with topic 14.)

### 2c. Status of members — immunity (Article 39)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Any immunity** (`IMMUNITY`∈1,2) | 76% | 100% | **100%** | 70% | 100% | 1 |
| └ **Limited** immunity (`IMMUNITY`=2) | 76% | **100%** | **100%** | 70% | 100% | — |
| └ **Absolute** immunity (`IMMUNITY`=1) | 1% | 0% | **0%** | 0% | 0% | **1** |

**This is the topic's sharpest hostile-witness result, and it points at Hungary's
*current* text, not at the SKELETON.** **All 26 EU members code `IMMUNITY=2`
(Limited Immunity)** — immunity for certain acts, waivable — and **none codes
Absolute**. Absolute immunity is a 1%-of-200 rarity worldwide. **Hungary codes
`IMMUNITY=1` (Absolute Immunity).** And §3c shows Hungary *got there recently*:
its 1949/1989-system row codes Limited (`2`); the **2011 Fundamental Law broadened
it to Absolute (`1`)**.

SKELETON Art 39 — "immunity … for opinions expressed and votes cast" plus
"criminal proceedings … require the consent of the National Assembly, except in
cases of flagrant offence" — is the **waivable / limited** model. It therefore
(a) aligns Hungary with the **100%-EUw Limited norm**, (b) **reverses the 2011
broadening**, and (c) runs with the only modern reform direction in the data
(Ukraine 1996, absolute→limited; §3c). *Hostile-witness caveat:* CCP's
absolute/limited cut is coarse, and the variable says **nothing about the waiver
threshold** — the first-pass abuse-resistance lever (Sweden/Finland 5/6, §1).
The *type* realignment is mainstream; the *threshold* choice is uncoded and must
rest on first-pass §3g/§6.

### 2d. Sessions, quorum, committees (Article 40)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Quorum required** for a valid session (`QUORUM`=1) | 68% | 58% | **57%** | 75% | 75% | 1 |
| Committees mentioned (`COMMIT`=1) | 80% | 85% | **84%** | 80% | 100% | 1 |
| Meetings (generally) **public** (`PUBMEET`=1) | 50% | 85% | **84%** | 45% | 50% | 1 |
| An **extraordinary-session** convener is specified (any `EXSESS_1..6`=1) | — | 77% | — | 75% | 50% | 98\* |

A quorum requirement is the EU majority but **not universal** (57% EUw; the 15
EU adopters include Austria, Belgium, Bulgaria, Cyprus, Czechia, Denmark, Greece,
Italy, Latvia, Luxembourg, Malta, Netherlands, Poland, Slovakia, Slovenia). This
corroborates first-pass §3h: "quorum rules are minimal in text." Where a quorum
*percentage* is set (`QUORUMW`), the mode is **majority-present** (values cluster
at 50/51); Hungary codes `QUORUMW=51`. Committees (84% EUw) and public sessions
(84% EUw) are EU-mainstream; extraordinary sessions are provided for by ~77% of
the EU. SKELETON Art 40 (ordinary + extraordinary sessions, self-adopted rules,
majority of votes cast) is covered on the codeable elements; the **self-adopted
rules** and **"majority of votes cast" default** are uncoded (§1). \*`HU
EXSESS=98`: Hungary's text does not pin a convener in the form CCP codes — not a
SKELETON concern.

### 2e. Committees and inquiry (Article 41)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Committees mentioned (`COMMIT`=1) | 80% | 85% | **84%** | 80% | 100% | 1 |
| Legislature may **investigate the executive** (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | **98** |

Committees are EU-mainstream (84% EUw). The **committee-of-inquiry / investigation
power is 62% EUw** — and **Hungary codes `INVEXE=98` (not in its current
constitutional text)**, exactly as topic 04 §2d found. SKELETON Art 41 (committees
of inquiry "with the right to demand information, documents, and testimony")
therefore *adds* the oversight tool Hungary's text lacks and brings it to the EU
norm. The first-pass file (§3f) treats the German Art 44 / Dutch *enquête* model
as the reference.

### 2f. Legislative process (Article 42)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Initiative incl. an **ordinary member** (`LEG_IN_5`=1) | 81% | 100% | **100%** | 75% | 100% | 1 |
| Initiative incl. the **Government** (`LEG_IN_2/3`=1) | 50% | 77% | **76%** | 50% | 75% | 1 |
| Initiative held by **both** government and members | 46% | 77% | **76%** | 40% | 75% | 1 |
| Initiative incl. the **public / citizens** (`LEG_IN_7`=1) | 18% | 35% | **34%** | 15% | 75% | 0 |
| Passed law needs **approval / promulgation** (`LEGAPP`=1) | 74% | 77% | **76%** | 75% | 100% | 1 |
| Default = "executive **must act**: sign or return" (`LEGAPPDF`=4) | — | 31% | — | — | — | 4 |
| A veto **can be overridden** (`OVERRIDE`=1) | 58% | 58% | **56%** | 60% | 100% | 1 |
| Override needs only a **majority** (`OVERPCT`=2) | 20% | 38% | **38%** | 20% | 50% | 98 |
| Override needs a **supermajority** (`OVERPCT`∈3,4,5) | 28% | 4% | **4%** | 30% | 25% | 98 |

**Member initiative is universal in the EU** (100% EUw); **shared
government-and-member initiative is 76% EUw** — the SKELETON Art 42 core (the
first-pass §3d "no serious democracy restricts initiation to the executive").
**Citizen initiative (`LEG_IN_7`) is a 34%-EUw minority** (9 EU states: Austria,
Greece, Italy, Latvia, Lithuania, Poland, Portugal, Romania, Slovenia) — durable
and the fastest-spreading initiative limb (§3d), but a minority; Art 42's "or by
citizens under … Article 77" is **Defensible minority**, not mainstream.
Promulgation (76% EUw) and overridable veto (56% EUw) match topic 04 §2c.

The **override-threshold cell strongly supports Art 42's no-absolute-veto
design**: among EU states that specify a threshold, **simple/absolute majority
dominates (38% EUw) and a *supermajority* override is essentially absent — only
Poland (3/5), 4% EUw**. The Finland-model simple-majority re-adoption SKELETON
Art 42 adopts is squarely the EU pattern; no EU peer locks legislation behind a
supermajority override.

### 2g. Cardinal Acts (Article 42a) — cross-ref topic 04 §2f

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Constitution provides for **Organic Law** (`SPECLEG_1`=1) | 24% | 31% | **29%** | 5% | 0% | 1 |
| A supermajority is needed for some legislation (`LEGSUPR`=1) | 17% | 31% | **31%** | 20% | 50% | 98 |

Unchanged from topic 04 §2f (its canonical treatment): the organic-law device is
a **29%-EUw minority** confined to the Romance-law tradition (Croatia, France,
Italy, Lithuania, Portugal, Romania, Spain, Sweden). `SPECLEG_1` records that the
category **exists**, not its **breadth** — and breadth is the whole
abuse-resistance question for Art 42a's closed list (uncoded; §1).

### 2h. State budget (Article 43)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Constitution provides a **special budget process** (`SPECLEG_2`=1) | 79% | 92% | **92%** | 65% | 100% | 1 |
| Special **tax-bill** process (`SPECLEG_3`=1) | 41% | 42% | **43%** | 70% | 0% | 0 |

A dedicated budget process is **anchor-grade EU practice — 92% EUw**; only
Croatia and Ireland (among the 26) lack it. Hungary codes `SPECLEG_2=1`. SKELETON
Art 43 (annual budget on the Government's proposal) is firmly in the mainstream.
The **rollover fall-back** Art 43 specifies (previous budget continues, scaled
monthly, if none is adopted) is **uncoded** (§1) but is documented in first-pass
§3e for Germany (Art 111), Sweden, Romania (Art 138) and Finland.

### 2i. Treaty ratification (Article 44) — topic 12 owns the depth

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Constitution mentions treaties (`TREAT`=1) | 86% | 100% | **100%** | 90% | 100% | 1 |
| The **legislature approves treaties** (`TREATAP_4`=1) | 46% | 69% | **70%** | 25% | 100% | 1 |

Treaties are mentioned by every EU constitution, and **legislative approval of
treaties is 70% EUw** (18 EU states). SKELETON Art 44 (the President concludes
treaties; those affecting rights, finances, or matters reserved to legislation
need National Assembly ratification) matches the EU mainstream. Hungary codes
`TREATAP_4=1`. Treaty *hierarchy* and *constitutional review of treaties*
(`TREATST`, `TREATRVW`) sit with topic 12.

### 2j. Oversight of the executive (Article 45) — cross-ref topic 04 §2d

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Interpellation / executive must report (`INTEXEC`∈1,2,3) | 64% | 81% | **80%** | 70% | 100% | 1 |
| Legislature may investigate the executive (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | 98 |

As topic 04 §2d: interpellation/reporting is 80% EUw, collective responsibility
89% EUw, government-dismissability 88% EUw. The **constructive** qualifier on
no-confidence (Art 45 → 56) is uncoded (§1) and rests on first-pass §3f and
DECISIONS.

### 2k. Dissolution (Article 46)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| The **head of state** may dissolve the legislature (`LEGDISS`=1) | 56% | 85% | **85%** | 50% | 50% | 1 |
| **No dissolver** specified / dissolution barred (`LEGDISS`∈96,98) | 32% | 12% | **11%** | 45% | 25% | — |

Dissolution by the head of state is the **85%-EUw mainstream** (22 of 26 EU
states; identical to topic 04 §2c read as the dissolving organ). Within the EU
only Finland codes "no dissolver specified" (`98`) and Cyprus/Latvia code "other"
(`96`); the **fixed-term no-dissolution model is a non-EU phenomenon** (Norway,
nEU; first-pass §4h). SKELETON Art 46 (the President "may dissolve … only in the
cases set out in this Constitution") keeps the mainstream dissolving organ while
**conditioning** the power — but the free-vs-conditional distinction itself is
uncoded (§1) and rests on first-pass §8 and the Art 56/68 confidence machinery.

---

## 3. Provision durability (chronology evidence)

Method (identical to topics 01/03/04): for every `cowcode`, each variable's
values were walked in `year` order across all coded country-years (1789–2023);
residual codes (`0/90/96/97/98/99/NA`) skipped; consecutive identical states
collapsed; an **adopt→explicit-deny transition counts as a repeal**. Transitions
are tagged **(W)** when they occur inside the *same* `systid` as the country's
currently-in-force constitution. The decision-relevant slices are (a)
within-current-system stability, (b) modern (≥1990) within-system removals among
**peers**, (c) directional switches in the categorical variables, and (d) what is
spreading now.

### 3a. Stability within the currently-in-force constitution (adopters only)

| Provision | in-force adopters | changed within current system | of which modern (≥1990) |
|---|---:|---:|---:|
| Law needs approval/promulgation (`LEGAPP`) | 156 | **1** | **0** |
| Immunity, any (`IMMUNITY`) | 157 | 2 | 1 |
| Member initiative (`LEG_IN_5`) | 165 | 24 | 10 |
| Investigate executive (`INVEXE`) | 81 | 9 | 4 |
| Committees (`COMMIT`) | 164 | 28 | 17 |
| Interpellation/reporting (`INTEXEC`) | 129 | 33 | 26 |
| Budget special process (`SPECLEG_2`) | 161 | 30 | 19 |
| Organic law (`SPECLEG_1`) | 48 | 30 | 21 |
| Public/citizen initiative (`LEG_IN_7`) | 35 | 23 | 17 |
| Legislature approves treaties (`TREATAP_4`) | 92 | 51 | 36 |

Promulgation and immunity are **rock-stable** (`LEGAPP` changed within its current
system once, ever, and never since 1990; `IMMUNITY` twice ever). The higher
within-system counts for committees, interpellation, budget and treaty-approval
are mostly *additions* (provisions being written *in*), not repeals — see §3b/§3d.

### 3b. Modern within-still-in-force-system removals — peer focus (hostile-witness)

**The crucial finding is uniform: on every adopt/deny legislature variable there
are ZERO modern within-system removals among the peer pool (EU ∪ nEU ∪ cand).**
Across `IMMUNITY`, `INVEXE`, `INTEXEC`, `COMMIT`, `LEGAPP`, `SPECLEG_1`,
`SPECLEG_2`, `TREATAP_4`, `LEG_IN_5` and `LEG_IN_7`, **not one** EU member, non-EU
democracy, or candidate has amended the provision *out* of its current
constitution since 1990. The all-time repeal counts are dominated by 19th-century
churn and post-communist / post-authoritarian regime replacement, not by peers
deleting these provisions from a standing democratic constitution.

- **Immunity (`IMMUNITY`): zero peer removals; the institution is near-immovable**
  — only 2 within-system changes worldwide, ever, and the single modern one is a
  non-peer. No peer has ever stripped legislative immunity from a standing
  constitution.
- **Promulgation (`LEGAPP`): zero peer removals; net 0 post-1990.** The
  presidential promulgation/return step (Art 42) is the most stable provision in
  the topic.
- **Committees, interpellation, investigation, budget process, treaty approval,
  member initiative: zero peer removals.** Every Art 40/41/42/43/44/45 mechanism
  is durable where adopted.

### 3c. Directional switches in the categorical variables (peers)

**Immunity type (`IMMUNITY`) — and Hungary's own move (the key fact for Art 39).**
Type changes are vanishingly rare: only **3 peer directional moves in the whole
record** (Estonia 1919→20 absolute→limited; Germany 1849→1919 limited→absolute;
**Ukraine 1978→1996 absolute→limited (W)**). The lone *modern* peer move runs
**toward Limited** — the de-immunisation direction. Against that backdrop,
**Hungary's own trajectory is the outlier: its 1949/1989-system row codes Limited
(`2`); the 2011 Fundamental Law broadened immunity to Absolute (`1`).** SKELETON
Art 39's waivable/limited model thus reverses a recent, idiosyncratic Hungarian
broadening and rejoins both the 100%-EUw Limited norm (§2c) and the only modern
reform current.

**Lower-house term (`LHTERM`) — the modern peer current converges on FOUR years.**
50 peer term changes occurred all-time (18 within current systems). The
**post-1990 within-system moves run decisively to 4 years: Estonia (→4, 1992),
Latvia (→4, 1991), Lithuania (→4, 1992), Taiwan (→4, 1999)** — every post-communist
peer that re-set its term landed on four. The lone modern move *to* 5 years is
**Belgium (2014)**; Ukraine oscillated (→4 1996, →5 2004). Hungary's four-year
term (69% EUw static, §2b) is therefore both the EU majority *and* the modern
convergence point — doubly safe.

**Electoral-system specification (`LHELSYS`) — a genuinely mixed current.** 39
peer moves all-time (17 within-system). Western European peers moved *toward
constitutionalising* the system (Netherlands →1 2002 (W); Spain →1 1978 (W);
Luxembourg →1; Italy stays specified), but three **post-communist peers moved the
other way, to value 4** ("not specified in the constitution"): **Bulgaria (1991),
Lithuania (1992), Romania (1991)**. So while 63% EUw *statically* specify the
electoral system (§2b), constitutionalising a PR floor is **not** a one-directional
modern trend in Hungary's closest cohort. SKELETON Art 38's choice is the
EU-majority position and abuse-resistance-motivated (PLAN §7), but it runs with
the Western, not the post-communist, current — surface for the human.

**Who dissolves (`LEGDISS`).** Only 12 peer moves all-time; the modern
within-system moves (Croatia →HoS 2000; Israel →HoG 2003; Montenegro →either
2007; France →HoS 1958) are reassignments *among* dissolving organs, **not** moves
to a no-dissolution rule. No peer adopted Norway-style indissolubility in the
modern period within its current system; the 85%-EUw HoS-dissolution model (§2k)
is stable.

### 3d. What is spreading (post-1990 gross additions, net of removals)

| Provision | net post-1990 |
|---|---:|
| Organic law (`SPECLEG_1`) | **+25** |
| Public/citizen initiative (`LEG_IN_7`) | **+20** |
| Committees (`COMMIT`) | +17 |
| Interpellation/reporting (`INTEXEC`) | +16 |
| Budget special process (`SPECLEG_2`) | +9 |
| Member initiative (`LEG_IN_5`) | +3 |
| Investigate executive (`INVEXE`) | +2 |
| Immunity (`IMMUNITY`) | −1 (one non-peer drop) |
| Promulgation (`LEGAPP`) | 0 |
| Treaty approval (`TREATAP_4`) | −4 (all non-peer; zero peer removals, §3b) |

The fastest-spreading legislature provisions are the **organic-law category**
(+25, the §2g Romance-law device) and **citizen legislative initiative** (+20,
the §2f Art 42 limb) — both *rising*, which strengthens the case that Art 42's
citizen-initiative path and Art 42a's cardinal-Act category, though minorities,
are live and growing institutions rather than fading ones. Committees,
interpellation and the budget process are also net-positive. The only negatives
are coding/regime-change artifacts among non-peers.

---

## 4. SKELETON design check

Scope: the eleven articles tagged `the-legislature` — **37, 38, 39, 40, 41, 42,
42a, 43, 44, 45, 46** (all Part V). Verdict scale (per `_TEMPLATE.md` §5):
**Mainstream** ≥50% EUw + stable; **Defensible minority** 20–50% EUw + durable
where adopted; **Outlier** <20% EUw OR repealed in ≥3 peer systems. Every cell
points to a §2/§3 number. Articles 37, 42a and 45 carry their canonical verdicts
in topic 04 §4; reproduced here in brief.

### Article 37 — Status and composition of the National Assembly

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Supreme representative legislature that legislates | `LEGISL`/`LHLEGIS` 100% EUw (2a) | rock-stable | **Mainstream** (topic 04 §4). |
| Unicameral, 199 members | `HOUSENUM`=2 51% EUw; `LHSEATS` fixed 61% EUw (2a) | peer unitary democracies trend unicameral (topic 04 §3c) | **Mainstream**; fixing the count improves on `HU LHSEATS=0`. |
| Members exercise a **free mandate** | **no CCP code** (§1) | — | **Not testable** (topic 04 §4). |

### Article 38 — Election and term of the National Assembly

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Election by universal/equal/direct/secret suffrage | members elected by citizens `LHSELECT_3`=1 **100% EUw** (2b); suffrage qualifiers sit with topic 14 | durable | **Mainstream.** |
| **Four-year term** | `LHTERM`=4 **69% EUw** (2b) | post-1990 peer current converges on 4 (EE, LV, LT, TW; §3c) | **Mainstream** — majority *and* modern convergence point. |
| Electoral system is **proportional or mixed, set in a cardinal Act** | constitution specifies the system in **63% EUw** (16 EU states); `HU LHELSYS=90` does not (2b) | mixed current — W. Europe constitutionalises, post-communist peers (BG, LT, RO) moved to leave it to law (§3c) | **Mainstream** to constitutionalise the system, and an improvement on Hungary's current text; *hostile-witness:* the PR-floor runs with the Western, not the post-communist, current — surface. The PR-vs-majoritarian *content* is uncoded by `LHELSYS`. |

### Article 39 — Status of members (immunity)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Absolute immunity for **opinions and votes**; **criminal proceedings need chamber consent except flagrant offence** (a *limited / waivable* regime) | **`IMMUNITY`=2 (Limited) is 100% EUw**; absolute is 0% EUw, 1% of 200, and `HU=1` (Absolute) (2c) | immunity near-immovable (zero peer removals; only modern type-move is →Limited; **Hungary itself broadened to Absolute in 2011**, §3b/§3c) | **Mainstream — and a positive correction.** SKELETON Art 39's waivable model *is* the 100%-EUw category and **reverses Hungary's 2011 broadening** to Absolute. *Hostile-witness:* the **waiver threshold** (the real abuse-resistance lever, SE/FI 5/6) is uncoded (§1) and must rest on first-pass §3g/§6. |

### Article 40 — Sessions, quorum, and rules of procedure

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Ordinary + extraordinary sessions | an extraordinary-session convener is specified in ~77% EU (2d) | durable | **Mainstream.** |
| Quorum requirement | `QUORUM`=1 57% EUw; mode = majority-present (2d) | stable | **Mainstream** (slim; first-pass §3h notes quorum is deliberately minimal in text — under-specifying is equally defensible). |
| Rules of procedure **self-adopted**; decisions by **majority of votes cast** | **no CCP code** (§1); committees 84% EUw and public sessions 84% EUw are the codeable neighbours | — | **Not testable** on the core principles; the surrounding machinery is Mainstream. |

### Article 41 — Committees and powers of inquiry

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Standing and ad hoc committees | `COMMIT`=1 84% EUw (2e) | durable; +17 post-1990 (3d) | **Mainstream.** |
| Committees of **inquiry** with power to demand information/documents/testimony | `INVEXE`=1 62% EUw; **`HU INVEXE=98`** (2e) | zero peer removals; +2 post-1990 (3b/3d) | **Mainstream**, and *adds what Hungary's text lacks* — the German Art 44 / Dutch *enquête* tool (first-pass §3f). |

### Article 42 — Legislative process

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Initiative by Government, **any member**, a committee | member initiative `LEG_IN_5` **100% EUw**; gov+member 76% EUw (2f) | durable; +3 post-1990 (3d) | **Mainstream** (committee initiative not separately coded). |
| Initiative also **by citizens** (per Art 77) | `LEG_IN_7` **34% EUw** (9 EU states) (2f) | durable; **+20 post-1990, the 2nd fastest-spreading limb** (3d) | **Defensible minority** — a rising, durable 1/3-of-EU device, not a flip-flop. |
| President **promulgates within 15 days or returns** with objections | `LEGAPP`=1 76% EUw; `LEGAPPDF`=4 (exec must act) (2f) | `LEGAPP` rock-stable (1 change ever, 0 modern; 3a/3b) | **Mainstream.** |
| Return overridable (no absolute veto; simple-majority re-adoption) | `OVERRIDE`=1 56% EUw; **majority-override dominant, supermajority override only Poland 4% EUw** (2f) | durable | **Mainstream** — the no-absolute-veto design is the EU pattern; no peer locks ordinary law behind a supermajority override. |

### Article 42a — Cardinal Acts

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A super-majority "cardinal/organic" category exists | `SPECLEG_1`=1 **29% EUw** (8 EU); `LEGSUPR` 31% EUw (2g) | zero peer removals; +25 post-1990 (3b/3d) | **Defensible minority** (topic 04 §4). |
| Confined to a **closed list** of reserved matters | **breadth is not coded** — `SPECLEG_1` measures only existence (2g) | — | **Not testable, and that is the point** — CCP cannot distinguish France's narrow *lois organiques* from Hungary's 2011 sprawl; the closed-list discipline rests on first-pass §5/§9c, hungarian-baseline §6f, PLAN §7 (topic 04 §4). |

### Article 43 — Adoption of the state budget

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Annual budget on the Government's proposal (special budget process) | `SPECLEG_2`=1 **92% EUw** (2h) | zero peer removals; +9 post-1990 (3b/3d) | **Mainstream** — anchor-grade; only Croatia and Ireland (of 26) lack a coded special process. |
| **Rollover** of the previous budget, scaled monthly, if none adopted in time | **no CCP code** (§1) | — | **Not testable.** Documented in first-pass §3e (DE Art 111, SE, RO Art 138, FI §83). |

### Article 44 — Ratification of international treaties

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| President concludes treaties; the **National Assembly ratifies** those affecting rights/finances/legislation | `TREAT` 100% EUw; **legislature approves treaties `TREATAP_4` 70% EUw** (2i) | zero peer removals (3b) | **Mainstream** (treaty hierarchy / review sit with topic 12). |

### Article 45 — Oversight and accountability of the executive

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government collectively responsible; members may question, Government must respond | `INTEXEC` 80% EUw; `CABCOLL`/`HOGDISS` 89/88% EUw (2j; topic 04 §2d) | durable | **Mainstream** (topic 04 §4). |
| (Cross-ref to **constructive** no-confidence in Art 56) | bare no-confidence 80% EUw; constructive variant **uncoded** (§1) | durable | **Mainstream** as bare no-confidence; the constructive refinement rests on first-pass §3f. |

### Article 46 — Dissolution and end of term

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Term ends with the new Assembly's convening; President may dissolve **only in the cases set out** in the Constitution | `LEGDISS`=1 (HoS dissolves) **85% EUw** (2k) | no peer moved to no-dissolution in the modern period (3c) | **Mainstream** on the dissolving organ; the **conditional / cooling-off limits** are uncoded (§1) and rest on first-pass §4h/§8 and the Art 56/68 confidence machinery. |

**Overall:** **no in-scope SKELETON choice is an Outlier** (none is <20% EUw, and
none is a ≥3-peer flip-flop). Nine of the eleven articles' testable choices are
**Mainstream and durable**; the **Defensible-minority** items are the
**citizen-initiative limb of Article 42** (`LEG_IN_7` 34% EUw, durable, +20
post-1990) and **Article 42a** (organic-law category, 29% EUw, per topic 04). The
most decision-relevant single finding is **positive and points at the existing
text, not the SKELETON: Article 39's limited/waivable immunity is the 100%-EUw
norm and corrects Hungary's lone "Absolute Immunity" coding, which the 2011
Fundamental Law itself introduced** (§2c, §3c). As in topic 04, the heaviest
abuse-resistance provisions — the **free mandate** (37), the **immunity waiver
threshold** (39), **self-adopted rules / majority-of-votes-cast** (40), the
**closed-list breadth** of cardinal Acts (42a), **budget rollover** (43),
**conditional dissolution** (46) and the **constructive** no-confidence (45) — are
**not coded** and continue to rest on the first-pass record.

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. The legislature provisions clearing ≥66% EUw:

| ≥66%-EU provision | EUw | Already in SKELETON? |
|---|---:|---|
| Representative legislature exists & legislates (`LEGISL`/`LHLEGIS`) | 100% | Yes — Arts 37, 42 |
| Members elected by citizens (`LHSELECT_3`) | 100% | Yes — Art 38 |
| **Limited / waivable** immunity (`IMMUNITY`=2) | 100% | Yes — Art 39 |
| Member legislative initiative (`LEG_IN_5`) | 100% | Yes — Art 42 |
| Treaties mentioned (`TREAT`) | 100% | Yes — Art 44 |
| Special budget process (`SPECLEG_2`) | 92% | Yes — Art 43 |
| Committees (`COMMIT`) | 84% | Yes — Arts 40, 41 |
| **Public / open sessions (`PUBMEET`)** | 84% | **Not explicit** — see below |
| Interpellation / executive reporting (`INTEXEC`) | 80% | Yes — Art 45 |
| Head of state dissolves the legislature (`LEGDISS`) | 85% | Yes — Arts 46, 49 |
| Government legislative initiative (`LEG_IN_2/3`) | 76% | Yes — Art 42 |
| Promulgation / approval of laws (`LEGAPP`) | 76% | Yes — Art 42 |
| Four-year term (`LHTERM`=4) | 69% | Yes — Art 38 |
| Legislature approves treaties (`TREATAP_4`) | 70% | Yes — Art 44 |

**One marginal candidate: publicity of sessions (`PUBMEET`=1, 84% EUw).** SKELETON
Art 40 specifies ordinary/extraordinary sessions, self-adopted rules, and the
decision rule, but does **not** state that sittings are (as a rule) **public**.
Open parliamentary sessions are coded for 84% of the weighted-EU pool and Hungary
already codes `PUBMEET=1`. Abuse-resistance (PLAN §7): publicity of legislative
proceedings is unambiguously **pro-accountability** and anti-capture — there is no
downside risk to constitutionalising it. **Recommendation: defer to human
decision** — a one-clause "sittings of the National Assembly are public, save in
exceptional cases it determines" would close a real 84%-EUw gap, but the omission
may be deliberate (left to the rules of procedure) or covered by a transparency
provision elsewhere; the reconciliation pass should confirm before adding.

No other ≥66%-EU legislature provision is missing — every structural and
procedural item that clears the threshold is already placed in Part V. The
notable **sub-threshold** items (citizen initiative 34% EUw, organic law 29% EUw,
quorum 57% EUw, override 56% EUw) are all either already in the SKELETON as
deliberate choices or correctly treated as Defensible-minority / optional, and
none is a prevalence-driven "must add."

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **Article 39 immunity is the topic's strongest evidence-backed correction.**
   All 26 EU members code Limited immunity (`IMMUNITY`=2, 100% EUw); absolute
   immunity is 0% EUw and 1% of the 200; **Hungary alone codes Absolute (`1`), a
   broadening its own 2011 Fundamental Law introduced over the Limited 1949/1989
   position** (§2c, §3c). SKELETON Art 39's waivable / consent-required model
   rejoins the EU-universal category and reverses the 2011 change — record as a
   deliberate, evidence-backed restraint. (The **waiver threshold** remains a
   separate, uncoded decision — see 6d.)
2. **The four-year term is doubly safe.** It is the 69%-EUw majority *and* the
   post-1990 peer convergence point (Estonia, Latvia, Lithuania, Taiwan all reset
   to four; §2b, §3c). SKELETON Art 38 is on the strongest possible footing.
3. **No peer has ever removed legislative immunity, promulgation, committees,
   inquiry power, the budget process, treaty approval, or member initiative from a
   standing constitution** (zero modern within-system peer removals on every
   adopt/deny variable, §3b). The whole Art 40–45 toolkit is durable where
   adopted — anchor-grade reassurance for Part V.
4. **Adding committees of inquiry (Art 41) and constitutionalising the budget
   process (Art 43) move Hungary toward the EU norm** (`INVEXE` 62% EUw with
   `HU=98`; `SPECLEG_2` 92% EUw), and **constitutionalising the electoral system
   (Art 38)** moves Hungary from the non-specifying minority (`HU LHELSYS=90`)
   toward the 63%-EUw majority.

### 6b. SKELETON items flagged for human review (not edits)

- **Article 42 citizen-initiative limb** is a **34%-EUw minority** (`LEG_IN_7`, 9
  EU states; §2f). It is **Defensible** — durable and the second fastest-spreading
  initiative limb (+20 post-1990, §3d) — not a flip-flop, but the human should note
  it is a minority device that depends on the Art 77 popular-initiative design.
- **Article 38 PR floor** is the EU-majority static position (63% EUw specify the
  electoral system) but runs with the **Western**, not the **post-communist**,
  current: Bulgaria, Lithuania and Romania all moved their electoral systems *out*
  of the constitution and into ordinary law (§3c). The PR-vs-majoritarian *content*
  is uncoded by `LHELSYS`. The choice is principled (PLAN §7 PR floor) but the
  human should weigh the split trend in Hungary's closest cohort.
- **Article 42a breadth** — `SPECLEG_1` validates the cardinal-Act *category* (29%
  EUw, durable) but is **blind to the closed list** (§2g); unchanged from topic 04
  §6b.

### 6c. Coding gaps recorded (untestable in CCP v5)

Surfaced, not resolved — all governed by the first-pass qualitative file: the
**free legislative mandate** (Art 37), the **immunity waiver threshold** (Art 39 —
the genuine abuse-resistance lever; only the absolute/limited *type* is coded),
the **self-adopted rules of procedure** and **"majority of votes cast"** default
(Art 40), the **closed-list breadth** of cardinal Acts (Art 42a), the **budget
rollover** rule (Art 43), the **conditional / cooling-off limits on dissolution**
(Art 46), and the **constructive** variant of no-confidence (Art 45 → 56). CCP
codes legislative *machinery*, not these principles.

### 6d. Open questions for the reconciliation pass

1. **Article 39 waiver threshold** (the live one): pass-2 confirms the move to
   *limited / waivable* immunity is the 100%-EUw norm and corrects Hungary's 2011
   "Absolute" outlier — but CCP **cannot** test the threshold for *lifting*
   immunity. The first-pass file (§3g, §6) recommends a qualified threshold
   (Sweden/Finland 5/6) against politicised prosecution; the human should set the
   threshold explicitly, as it is the part of Art 39 the data cannot speak to.
2. **Article 42 citizen initiative**: retain the citizen-initiative limb (34% EUw,
   rising) tied to Art 77, or rely on government + member initiative alone (both
   ≥76% EUw)? Pass-2 adds only that the limb is a durable, growing minority, not a
   flip-flop.
3. **Article 38 electoral system in the constitution**: keep constitutionalising
   "proportional or mixed" (the 63%-EUw majority and the PLAN §7 PR floor) despite
   the split post-communist current (BG/LT/RO moved it to ordinary law)?
4. **Article 40 publicity of sessions** (the candidate addition, 6a/§5): add a
   one-clause public-sessions rule (`PUBMEET` 84% EUw) or confirm it is covered by
   the rules of procedure / a transparency article elsewhere?

Pass-2 research 05 complete: the-legislature

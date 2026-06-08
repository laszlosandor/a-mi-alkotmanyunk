# Topic 01 — Preamble and State Identity (pass 2)

*Quantitative complement to `research/topics/preamble-and-state-identity.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows, but 15 of these are **defunct systems** that retain
`c_inforce == 1` at their terminal year (Austria-Hungary 1918, Great Colombia
1830, Weimar Germany 1945, the pre-1871 German principalities, Republic of
Vietnam 1975, etc. — all with terminal `year < 1990`). Dropping those 15 leaves
**N = 200 in-force constitutions** (the 193 UN states plus a handful of
partially-recognised entities). N = 200 is the denominator for every "raw" rate
below.

Three pools are tracked, derived from `research/country-weights.md`:
**EU** (the 26 EU members = top-26 by composite score), **nonEU** (the 20 non-EU
democracies in ranks 27–50), **cand** (4 accession candidates in the top-50).
"**EUw**" is the composite-**score-weighted** rate within the EU-26 — this is the
metric the §4 verdict thresholds use. "**HU**" is the value coded for Hungary's
2011 Fundamental Law (the text this project replaces), shown for reference.

CCP encodes most of these variables as `1 = Yes / 2 = No` with `96 = other`,
`97 = unable to determine`, `98 = not specified`; richer schemes are noted per
variable. Rates count only the substantive "adopted" value(s); `96/97/98/NA`
fall into the denominator but not the numerator. **Coding caveat that recurs
below:** several variables record whether a word/concept *appears*, not whether
it is endorsed (e.g. `[SOCIALSM]` counts a constitution that merely *repudiates*
the socialist past as a "1").

---

## 1. Variables covered by this topic

All variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers).

| CCP variable | # | Codebook section (p.) | Range / values used |
|---|---|---|---|
| `[PREAMBLE]` | v29 | Constitutional Form & Structure (14) | 1 Yes / 2 No |
| `[PREAMBW]` | v30 | Constitutional Form & Structure (15) | word count (continuous; only if PREAMBLE=1) |
| `[MODEL]` | v14 | Constitutional Form & Structure (14) | 1 foreign-gov models / 2 former domestic / 3 No |
| `[PREVCOND]` | v48 | Basic Principles (16) | 1 Yes / 2 No — refers to conditions before the state / a former constitution |
| `[INDCON]` | v45 | Basic Principles (16) | 1 Yes / 2 No — refers to independence / decolonisation |
| `[REGION]` | v46 | Basic Principles (16) | 1 Yes / 2 No — names a broader regional group (incl. EU) |
| `[DEMOC]` | v51 | Basic Principles (17) | 1 Yes / 2 No — uses "democracy/democratic" |
| `[DIGNITY]` | v58 | Basic Principles (19) | 1 Yes / 2 No — "human dignity / dignity of man" |
| `[GOD]` | v59 | Basic Principles (19) | 1 Yes / 2 No — mentions "God" or any Deity |
| `[SOLID]` | v61 | Basic Principles (19) | 1 Yes / 2 No — "fraternity / solidarity" |
| `[FIGURES]` | v60 | Basic Principles (19) | 1 Yes / 2 No — names political figures/theorists |
| `[SOCIALSM]` | v54 | Basic Principles (18) | 1 Yes / 2 No — refers to "socialism/socialist" (mention, not stance) |
| `[MARKET]` | v55 | Basic Principles (18) | 1 Yes / 2 No — "free market/capitalism" |
| `[OVERTHRW]` | v63 | Basic Principles (20) | 1 Yes / 2 No — right to overthrow / resistance |
| `[RULELAW]` | v551 | Rights → Rule of Law Principles (129) | 1 Yes / 2 No — statement on rule of law / Rechtsstaat |
| `[TERR]` | v65 | State Definition & Symbols (20) | 1 Yes / 2 No — defines geographic borders/territory |
| `[FEDUNIT]` | v384 | Federalism → General Structure (97) | 1 Federal / 2 Confederal / 3 Unitary / 98 Not specified |
| `[OFFREL]` | v562 | Rights → Religion (131) | 1 nat. religion / 2 special treatment / **3 forbidden (= secular/separation)** / 90 left to law |
| `[SEPREL]` | v567 | Rights → Religion (132) | 1 Yes / 2 No — explicit church-state separation (a "secular state" reference suffices) |
| `[FREEREL]` | v564 | Rights → Religion (131) | 1 Yes / 2 No — freedom of religion |
| `[CAPITAL]` | v66 | State Definition & Symbols (20) | 1 Yes / 2 No — specifies the capital |
| `[FLAG]` | v68 | State Definition & Symbols (20) | 1 Yes / 2 No — provisions on the flag |
| `[ANTHEM]` | v67 | State Definition & Symbols (20) | 1 Yes / 2 No — provisions on the anthem |
| `[MOTTO]` | v69 | State Definition & Symbols (21) | 1 Yes / 2 No — national motto |
| `[LANG]` | v655 | Rights → (Language) (154) | 1 official only / 2 national only / 3 both / 4 govt-business only / 5 none / 90 left to law |
| `[LANGPROT]` | v658 | Rights → (Language) (154) | 1 protects different languages / 2 No / 3 requires neutrality toward languages |
| `[NAT]` | v538 | Duties → Citizens (118) | 1 Nationals / 2 Citizens / 3 Subjects / 4 Both / 5 None |

**Concepts in scope that CCP v5 does NOT code** (honest gaps — flagged again in §4):

- **Popular sovereignty / "source of authority"** (Article 2's core). There is
  no `[SOVEREIGNTY]`/"all power emanates from the people" variable; `[DEMOC]` and
  `[OVERTHRW]` are the only adjacent proxies, and the direct-democracy mechanics
  (referendum) belong to topic 09. Article 2's central choice is **not testable
  here.**
- **Form of state republic vs monarchy** as a clean field (only `[HOSNAME]`
  King/President, which is conditional and out of the topic-variable set).
- **Coat of arms / emblem** — only `[FLAG]`, `[ANTHEM]`, `[MOTTO]`, `[CAPITAL]`
  exist; there is no emblem variable.
- **National holidays** — not coded as a constitutional-content variable.
- **"Indivisibility" of the state** — no such code; `[FEDUNIT]` (unitary) and
  `[TERR]` are the nearest.
- **Sign-language recognition** — not in CCP v5.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = raw over the 26 EU members; `EUw` = composite-score-weighted within the
EU-26; `nonEU` (n = 20) and `cand` (n = 4) are raw. `HU` = 2011 Fundamental Law.

### 2a. Preamble and its contents

| Pattern (variable = value) | raw | EU | **EUw** | nonEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Has a preamble (`PREAMBLE`=1) | 83% | 58% | **57%** | 70% | 100% | yes |
| Refers to pre-state / former-constitution conditions (`PREVCOND`=1) | 26% | 12% | **12%** | 15% | 0% | yes |
| Refers to independence / decolonisation (`INDCON`=1) | 30% | 23% | **23%** | 5% | 0% | yes |
| Names a regional group, incl. EU (`REGION`=1) | 35% | 62% | **61%** | 15% | 25% | yes |
| Mentions democracy/democratic (`DEMOC`=1) | 90% | 85% | **85%** | 75% | 100% | yes |
| Human dignity (`DIGNITY`=1) | 75% | 73% | **72%** | 45% | 100% | yes |
| Mentions God/Deity (`GOD`=1) | 59% | 27% | **28%** | 55% | 25% | yes |
| Fraternity/solidarity (`SOLID`=1) | 43% | 27% | **26%** | 30% | 25% | other |
| Names political figures/theorists (`FIGURES`=1) | 14% | **0%** | **0%** | 15% | 0% | yes |
| Mentions socialism/socialist (`SOCIALSM`=1) | 10% | 12% | **12%** | 5% | 0% | yes¹ |
| Mentions free market/capitalism (`MARKET`=1) | 18% | 27% | **26%** | 5% | 75% | other |
| Right to overthrow / resistance (`OVERTHRW`=1) | 5% | 4% | **4%** | 0% | 0% | no |

Preamble length, in-force adopters: median **199 words** (N=153); **EU median 122
words**, range 19 (Greece) – 657 (Croatia). Reference points: Germany 87, Estonia
113, Ireland 122, Slovakia 132, Portugal 179, Poland 318, Croatia 657.

¹ `HU SOCIALSM=1` reflects the 2011 Avowal **repudiating** the communist past, not
an endorsement (see coding caveat in §0). Likewise `HU FIGURES=1` reflects the
Avowal naming King Saint Stephen.

### 2b. State definition and its form (Article 1)

| Pattern | raw | EU | **EUw** | nonEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Rule-of-law / Rechtsstaat statement (`RULELAW`=1) | 55% | 58% | **58%** | 30% | 100% | yes |
| Human dignity (`DIGNITY`=1) | 75% | 73% | **72%** | 45% | 100% | yes |
| Unitary (`FEDUNIT`=3) | 31% | 38% | **37%** | 10% | 25% | not spec. |
| Federal (`FEDUNIT`=1) | 12% | 12% | **12%** | 20% | 0% | not spec. |
| Defines territory/borders (`TERR`=1) | 19% | 4% | **4%** | 15% | 0% | no |
| **Religious neutrality** (`OFFREL`=3 **or** `SEPREL`=1) | 34% | 54% | **53%** | — | — | yes |
| └ No established church (`OFFREL`=3) | 27% | 31% | **32%** | 25% | 100% | yes |
| └ Explicit church-state separation (`SEPREL`=1) | 32% | 38% | **37%** | 35% | 100% | yes |
| Established / specially-treated religion (`OFFREL`=1/2) | 26% | 19% | **20%** | 30% | 0% | no |
| Freedom of religion (`FREEREL`=1) | 92% | 92% | **92%** | 85% | 100% | yes |

EU religious-neutrality states (`OFFREL`=3 or `SEPREL`=1, 14/26): Bulgaria,
Croatia, Estonia, France, Germany, Ireland, Italy, Latvia, Lithuania, Poland,
Portugal, Slovakia, Slovenia, Spain. EU established/specially-treated-religion
states: Malta, Sweden, Denmark, Greece, Italy.

### 2c. Symbols, capital (Article 4) and language (Article 5)

| Pattern | raw | EU | **EUw** | nonEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Provisions on the flag (`FLAG`=1) | 67% | 69% | **69%** | 35% | 100% | yes |
| Names the capital (`CAPITAL`=1) | 57% | 58% | **57%** | 30% | 100% | yes |
| Provisions on the anthem (`ANTHEM`=1) | 57% | 42% | **41%** | 20% | 100% | yes |
| National motto (`MOTTO`=1) | 18% | 8% | **7%** | 0% | 0% | no |
| Declares an official/national language (`LANG`∈{1,3}) | 60% | 62% | **61%** | 30% | 100% | yes |
| No language clause at all (`LANG`=5) | 22% | 27% | **27%** | 50% | 0% | no |
| Protects different/minority languages (`LANGPROT`=1) | 46% | 54% | **53%** | 40% | 75% | yes |
| Requires neutrality toward languages (`LANGPROT`=3) | 1% | 0% | **0%** | 0% | 0% | no |
| Uses the term "citizens" (`NAT`=2) | 70% | 77% | **77%** | 45% | 100% | citizens |

EU with no language clause (`LANG`=5): Germany, Sweden, Denmark, Greece,
Netherlands, Czech Republic, Italy (Luxembourg, Belgium, Finland use other
codes). EU with only a motto: France, Belgium. EU naming political figures
(`FIGURES`=1): **none.**

---

## 3. Provision durability (chronology evidence)

Method: for every `cowcode`, the variable's values were walked in `year` order
across all coded events (1789–2023); consecutive identical values collapsed; an
**adopt→drop transition counts as a repeal**. Transitions are tagged "within-system"
(W) when the `systid` is unchanged (a deliberate amendment of an ongoing
constitution) versus regime-replacement (a new `systid`). The decision-relevant
slices are (a) modern (post-1989) flips and (b) flips inside the weighted-50 peer
pool, because the bulk of all-time churn is 19th-century Latin-American and
interwar/communist regime replacement that says nothing about a 21st-century EU
member.

### 3a. Stability *within the currently-in-force constitution* (adopters only)

The strongest "durable under revision" signal: of the in-force constitutions that
adopt a provision, how many ever changed it across the amendments of their
*present* system.

| Provision | in-force adopters | changed within current system | note |
|---|---:|---:|---|
| No established church (`OFFREL`=3) | 52 | **0** | never reversed once adopted |
| Flag (`FLAG`=1) | 125 | 1 | Israel only |
| Capital (`CAPITAL`=1) | 106 | 5 | regime-era recodes |
| Anthem (`ANTHEM`=1) | 106 | 4 | |
| Rule of law (`RULELAW`=1) | 103 | 4 | |
| Human dignity (`DIGNITY`=1) | 139 | 7 | |
| God (`GOD`=1) | 109 | 4 | incl. modern removals (3b) |
| Official language (`LANG`∈{1,3}) | 111 | 3 | France, Portugal, Cape Verde |
| Minority-language protection (`LANGPROT`=1) | 87 | 7 | |
| Preamble (`PREAMBLE`=1) | 154 | 4 | absence is equally stable |
| Names a regional group (`REGION`=1) | 66 | **12** | EU-accession recoding churn (see 3c) |
| Socialism reference (`SOCIALSM`=1) | 19 | 1 | India |

Read-out: the **symbols, the secular-state status, dignity, rule of law and the
language provisions are durable** — once written into a constitution still in
force, they are almost never amended out. `OFFREL`=3 (no established church) has
**zero** reversals in the entire in-force pool.

### 3b. Modern within-still-in-force-system *removals* (citable, hostile-witness)

These are provisions a constitution **still in force today** deliberately deleted:

- **`GOD`** — Netherlands removed its deity reference in the **2002** revision
  (text in force since 1814); Luxembourg removed it in **1983** (in force since
  1868); France removed it via laïcité in **1884**. God is the single
  most-removed identity provision (next paragraph).
- **`SOCIALSM` and `REGION`** — Czech Republic dropped both in its **2002**
  amendment (1993 text still in force).
- **`PREVCOND`** — Estonia dropped its reference to pre-state conditions in
  **2003** (1992 text still in force).
- **`MARKET`** — Ireland dropped a market reference in **1999**.

### 3c. Contentious flip-flops (≥3 systems adopted-then-repealed)

| Provision | # countries with a repeal | post-1990 repeals | reading for Hungary |
|---|---:|---:|---|
| `GOD` | 47 (21 in peer pool) | 9 | **Strong secularising trend.** Removed by France, Italy 1947, Japan 1946, Austria 1945, Portugal 1976, Netherlands 2002, Luxembourg 1983, Lithuania 1992, Montenegro 2006. Adding a deity reference runs against the EU current. |
| `PREVCOND` (historical-conditions narrative) | 46 | 29 | The **most-shed preamble element** at transitions — Romania 1991, Poland 1992, Estonia 2003, plus a wave of post-communist and post-colonial drops. |
| `FIGURES` (named persons) | 39 | 24 | Post-communist removal of named ideologues; **EU prevalence is now 0%**. |
| `SOLID` | 34 | 15 | Churns with regime change. |
| `SOCIALSM` | 30 | 20 | Post-1989 shedding of "socialist" labels: Bulgaria 1990, Poland 1992, Russia 1993, Mongolia 1992, Ukraine 1996, Czech 2002. |
| `INDCON` | 36 | 20 | Independence narratives dropped once they age. |
| `MARKET` | 21 | 14 | Ideological economic labels are unstable in both directions. |

Conversely, **`OFFREL` (3 repeals ever, 0 in the peer pool), `FREEREL`, `FLAG`,
`ANTHEM`, `CAPITAL` and `LANG`** show no within-system repeal pattern — their
"flips" are wholesale regime replacements, not deliberate amendments.

### 3d. What is *spreading* (post-1990 net additions)

`RULELAW` +53 additions across 50 countries; `DIGNITY` +41/40; `LANGPROT`
+40/40; `ANTHEM` +32/32; `REGION` +32/31; `LANG` +31/31; `CAPITAL` +26/24;
`SEPREL` +23/22; `MARKET` +23/22. By contrast `SOCIALSM` added in only 3
countries (one of them **Hungary**, as a backward reference) and `MOTTO` in 6.
The modern drafting current is **more** rule-of-law, dignity, symbols and
minority-language protection; **less** ideology, deity and named-figure content.

---

## 4. SKELETON design check

Scope: the five articles tagged `preamble-and-state-identity` — **Preamble, 1, 2,
4, 5**. Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥50% EUw + stable;
**Defensible minority** 20–50% EUw + durable; **Outlier** <20% EUw OR repealed in
≥3 systems. Every cell points to a §2/§3 number.

### Preamble

| Design choice (SKELETON summary) | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Include a preamble | 57% EUw (2a) | durable; 154 adopters, 4 within-system flips; absence also stable | **Mainstream** (slim — 11/26 EU have none: AT, FI, SE, DK, NL, LU, MT, LV, CY, RO, BE) |
| Keep it short ("one page", 4–8 clauses) | EU median 122 words (2a) | — | **Well-supported**: matches the EU short cluster (DE 87, EE 113, IE 122, SK 132); Croatia 657 is the long outlier |
| Civic values: dignity, rule of law, **European cooperation**, peace, stewardship | `DIGNITY` 72% EUw, `RULELAW` 58% EUw, `REGION`/EU 61% EUw (2a/2b) | all durable & spreading (3a/3d) | **Mainstream** (peace, future-generations/stewardship not coded — gap) |
| "Acknowledges history, culture and people without ethno-religious essentialism" | `PREVCOND` 12% EUw; `FIGURES` 0% EU (2a) | `PREVCOND` and `FIGURES` are top flip-flops (3c) | **Defensible only if kept minimal.** *Hostile-witness flag:* any historical-conditions narrative is a 12%-EUw, high-churn choice; named figures are 0% in EU. The SKELETON's "without essentialism" intent is the empirically safe side — but the line between "acknowledge" and "narrate" is exactly where the comparative risk sits. |
| God "only via the Poland symmetric construction, or not at all" | `GOD` 28% EUw (2a) | most-removed identity provision (3b/3c) | **Mainstream to omit.** *Surface:* 7 EU still mention God (IE, MT, DE, DK, GR, PL, RO); omission is the trend-aligned and durability-safe choice, the "Polish bridge" a live 27%-EU minority. |

### Article 1 — The State and its form

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Democratic | `DEMOC` 85% EUw (2a) | stable | **Mainstream** |
| Founded on the rule of law | `RULELAW` 58% EUw (2b) | durable; +53 spreading (3a/3d) | **Mainstream** (and the explicit-statement norm of the post-1989 cluster Hungary belongs to: SI, SK, PL, LT, EE, CZ, HR, RO, BG all code 1) |
| Inviolable human dignity as foundation | `DIGNITY` 72% EUw (2b) | durable; +41 spreading | **Mainstream** |
| Not bound to any ideology **or religion** (Slovakia Art 1) | religious half 53% EUw and **0 reversals**; ideological half ≈ Slovakia alone (2b/3a) | perfectly durable (`OFFREL`=3) | **Mainstream (religious neutrality) / Defensible minority (ideological neutrality).** The DECISIONS 2026-05-28 adoption is well-founded on the religion side; the "ideology" half is rare verbatim — surface for human review. |
| Parliamentary **republic** | not cleanly coded (§1 gap) | — | **Not directly testable** (7 EU are monarchies; CCP has no republic/monarchy field in the topic set). `DEMOC` proxy is Mainstream. |
| Indivisibility of the State | no "indivisible" code; nearest `FEDUNIT`=3 unitary 37% EUw (2b) | unitary durable | **Defensible minority** as an *explicit* statement (10/26 EU say "unitary"; only DE, AT, BE are federal, so it is uncontroversial in substance). *Flag the coding gap.* |

### Article 2 — Sovereignty and source of authority

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Sovereignty belongs to the People; exercised directly (referendum) and through representatives; no appropriation of sovereign power | **no CCP variable** (§1 gap); `DEMOC` 85% EUw is the only proxy; `OVERTHRW` 4% EUw | — | **Not testable with topic-01 variables.** No outlier signal. Direct-democracy mechanics sit in topic 09; the source-of-authority clause itself is a comparative-text question (first-pass §6), not a CCP-coded one. Recorded as a known limitation. |

### Article 4 — National symbols, capital, and official holidays

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Names the flag | `FLAG` 69% EUw (2c) | durable (125/1) | **Mainstream** |
| Designates Budapest as capital | `CAPITAL` 57% EUw (2c) | durable | **Mainstream** |
| Names the national anthem | `ANTHEM` 41% EUw (2c) | durable | **Defensible minority** (durable where adopted) |
| Names the coat of arms | **no CCP code** (§1 gap) | — | **Not testable** (only flag/anthem/motto/capital are coded) |
| Lists principal national holidays | **no CCP code** (§1 gap) | — | **Not testable**, and uncommon in the qualitative pool — *flag for human review* whether to constitutionalise holidays at all |
| (Motto omitted) | `MOTTO` 7% EUw — only FR, BE (2c) | — | Omission **consistent** with the data (HU also has none) |
| Heraldic detail to a cardinal Act | delegation not separately coded | — | consistent with practice |

### Article 5 — Official and recognized languages

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungarian is the official language | `LANG`∈{1,3} 61% EUw (2c) | durable (111/3) | **Mainstream** (note 7 big EU states — DE, IT, SE, DK, GR, NL, CZ — say nothing, so it is not universal) |
| State recognises and protects nationalities' languages | `LANGPROT`=1 53% EUw (2c) | durable; **+40 fastest-spreading** (3d) | **Mainstream** and rising — the strongest-supported element in this topic |
| (uses protection, not "neutrality toward languages") | `LANGPROT`=3 is 0% EU (2c) | — | correct: the neutrality variant is essentially non-existent |
| Supports Hungarian Sign Language | **no CCP code** (§1 gap) | — | **Not testable**; a modern provision CCP v5 does not capture — no objection, simply unmeasurable |

**Overall:** no in-scope SKELETON choice is an **Outlier**. Every testable choice
is Mainstream or Defensible-minority and durable. The flip-flop-prone provisions
(`GOD`, `SOCIALSM`, `MARKET`, `PREVCOND`, `FIGURES`) are precisely the ones the
SKELETON and DECISIONS already exclude — pass-2 corroborates those exclusions
rather than contradicting them.

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. For topic 01:

| ≥66%-EU provision | EU | Already in SKELETON? |
|---|---:|---|
| Freedom of religion (`FREEREL`) | 92% | Yes — Article 13 |
| Democracy (`DEMOC`) | 85% | Yes — Article 1 |
| "Citizens" terminology (`NAT`=2) | 77% | Yes — Articles 2, 6, 33 |
| Human dignity (`DIGNITY`) | 73% | Yes — Articles 1, 7, Preamble |
| Flag (`FLAG`) | 69% | Yes — Article 4 |

**No candidate addition is recommended for topic 01.** Every provision clearing
the ≥66%-EU threshold is already placed. The next tier (`REGION`/EU 61%,
`LANG` 61%, `CAPITAL` 57%, `RULELAW` 58%, `PREAMBLE` 57%, `LANGPROT` 53%) is also
already covered by the in-scope articles. The topic is comprehensively addressed;
the open questions are about *restraint* (how much history, whether to keep
"ideology"/"indivisible"/holidays), not about omitted mainstream provisions.

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **Religious neutrality is mainstream and uniquely durable.** `OFFREL`=3 or
   `SEPREL`=1 covers 53% of the weighted-EU pool (§2b) with **zero** reversals in
   the in-force pool (§3a). This strengthens the existing 2026-05-28 Article 1
   decision on the Slovakia neutrality clause — on the *religion* side. The
   *ideological*-neutrality half ("not bound to any ideology") is near-unique to
   Slovakia and should be flagged as a deliberate minority choice, not a
   mainstream one.
2. **Omission of God / ideology / named figures / historical narrative is the
   trend-aligned, durability-safe choice.** `GOD` (§3b/3c), `SOCIALSM`,
   `FIGURES`, `PREVCOND` are the topic's flip-flops; `FIGURES` is 0% in the EU
   (§2a). Recording this makes explicit *why* the Preamble avoids them.
3. **Minority-language protection is the fastest-rising identity provision**
   (`LANGPROT` +40 post-1990, §3d) — Article 5's clause is on the leading edge.

### 6b. SKELETON items flagged for human review (not edits)

- **Preamble** — keep the "acknowledges history, culture and people" clause
  *minimal and present-tense*. A historical-conditions narrative maps to
  `PREVCOND` (12% EUw) and is the single most-repealed preamble element (§3c);
  this is the empirically riskiest sentence in the topic.
- **Article 1** — (i) "indivisibility" has no comparative code; decide whether to
  render it as the codeable "unitary" (37% EUw explicit) or keep "indivisible"
  (untestable). (ii) Reconsider whether the "not bound to any **ideology**" half
  is worth its near-uniqueness, or whether religious neutrality alone (53% EUw)
  carries the intent.
- **Article 2** — the core sovereignty clause is not testable against CCP; no
  action, recorded as a measurement limitation only.
- **Article 4** — "national holidays" and "coat of arms" are not coded by CCP,
  and constitutionalising holidays is uncommon in the qualitative pool; human
  review of whether holidays belong in the constitutional text.
- **Article 5** — "Hungarian Sign Language" recognition is uncodeable in CCP v5;
  no objection, but its comparative footing cannot be quantified here.

### 6c. Open questions for the reconciliation pass

1. Keep an explicit "indivisible/unitary" descriptor in Article 1, given only
   37% of weighted-EU states say "unitary" and CCP has no "indivisible" code?
2. Constitutionalise national holidays (Article 4) despite no comparative coding
   and low qualitative prevalence?
3. Retain the "ideology" limb of the Article 1 neutrality clause (near-unique to
   Slovakia) or rely on religious neutrality alone (Mainstream, 53% EUw)?

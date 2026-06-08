# Topic 14 — Ombudsman and Oversight Bodies (pass 2)

*Quantitative complement to `research/topics/ombudsman-and-oversight-bodies.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe — read this first

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw filter
returns 215 rows; the same **15 defunct systems** retained at a terminal `year < 1990`
(Austria-Hungary 1918, the historical-Germany `cowcode` 255 row, Great Colombia, Republic
of Vietnam, Orange Free State, Transvaal, etc.) are dropped, leaving **N = 200 in-force
constitutions** — the identical denominator topics 01, 03–06, 08–13 pass-2 use, computed
with the same reused walk (`logs/pass2_14_prevalence.py`, `logs/pass2_14_durability.py`).
Hungary is `cowcode` 310, latest in-force row coded `year` 2023, `systid` 998 (the 2011
Fundamental Law as amended).

Three pools, from `research/country-weights.md`: **EU** (26 members = top-26 by composite
score), **nEU** (20 non-EU democracies, ranks 27–50), **cand** (4 accession candidates in
the top-50). "**EUw**" is the composite-**score-weighted** rate within the EU-26 — the
metric the §4 verdict thresholds use. "**HU**" reports Hungary's coded value. About **14 of
the 200** systems carry NaN on the regulatory/oversight module (the usual ~7% missing-module
share); **the EU-26 is fully coded** on every variable used here (e.g. `ombuds` splits 14/12
with zero EU NaN), so EU and EUw run over the true base of 26.

### The four caveats that govern every reading below

This topic is, unusually, **well covered on existence and poorly covered on design.** CCP v5
has a dedicated "Regulatory and Oversight Bodies" module that codes whether the constitution
*provides for* an ombudsman, a human-rights commission, a counter-corruption commission, a
media regulator, a central bank, and "additional independent agencies" — so the headline
"does this body exist in the text?" question is answerable for almost every in-scope article.
What it does **not** code is how those bodies are appointed, for how long, by what majority,
or with what removal protection — which is precisely where the abuse-resistance action is.

1. **CCP codes existence, not design.** `OMBUDS`, `HR`, `CC`, `MEDCOM`, `BANK`, `EXINST` are
   all yes/no (1/2) existence flags with `_article`/`_comments` text fields. **There is no
   variable for an oversight body's term length, appointment majority, non-renewability,
   removal grounds, or independence guarantee.** So Article 82's *12-year non-renewable
   two-thirds* audit presidency, Article 83's *six-year non-renewable two-thirds* ombudsman,
   and Article 85's *co-option / staggered terms* are CCP-invisible at the design level. The
   first-pass file (§3b–§3e) and DECISIONS 2026-05-18 (two-thirds for key offices,
   non-renewable) govern those.

2. **No data-protection-authority variable exists.** A full-text codebook search for *data
   protection / personal data / privacy authority* returns no dedicated variable. The only EU
   constitution that names one is **Greece**, and only via the `EXINST1` free-text
   ("independent authority to protect personal data"). **Article 12's "supervision by an
   independent authority" and Article 84's data-protection commissioner are therefore almost
   entirely CCP-invisible** — and they are an EU-law *requirement* (GDPR Art 51, the
   independence the ECJ enforced against Hungary in C-288/12), not a discretionary comparative
   choice. First-pass §3i / hungarian-baseline §6f govern.

3. **No supreme-audit-institution variable exists — but `EXINST1` sees more of it than topic
   13 reported.** The audit office is not a standalone CCP variable; its only proxy is the
   catch-all `EXINST` (v479), "any additional central independent regulatory agency." Topic
   13 (public-finances pass-2, caveat 3) reported an audit body in **0 of 26** EU `EXINST1`
   texts. That undercounts: a broader read of the free text finds an audit/control body named
   in **8 of 26 EU** systems (§2f). The two are reconciled in §2f/§6 — topic 13's regex
   omitted the "chamber of control / state controller / control office" phrasings. Either way
   the audit office's *design* (Art 82's term and majority) stays uncoded.

4. **Article 75 (electoral oversight) is owned by topic 09 and Article 89 (emergency
   oversight) by topic 10.** `OVERSGHT` is reported here (§2g) for completeness, but
   `elections-and-referenda-pass2.md` carries its full treatment, including the
   CCP-invisible **Boundary Commission** (Art 75's second limb). Article 89's keystone — the
   **Constitutional Court continuing to sit during a state of exception** and **judicial
   review of emergency measures** — has **no CCP variable at all** (confirmed against the
   emergency module, vars `EM`/`EMDECL`/`EMRIGHTS`); `emergency-powers-pass2.md` (topic 10)
   governs, and reached the same "no variable" conclusion for Article 89.

The honest summary: **CCP can confirm whether each oversight body belongs in the
constitutional text at all — and on that question the news for SKELETON is good (the
ombudsman, central bank, and right of petition are mainstream and durable; a separate
human-rights commission and a counter-corruption commission are EU-absent, which vindicates
two SKELETON omissions). It is silent on every appointment, term, and removal rule, which is
where the post-2010 abuse-resistance design actually lives.**

---

## 1. Variables covered by this topic

Variable names quoted verbatim from `data/characteristics/codebook_v5.pdf` (page numbers are
the codebook's printed pages). Binaries code **1 = Yes, 2 = No**; residual codes 96 (other),
97 (unable to determine), 98 (not specified), 99 (NA) fall in the `raw` denominator but never
the numerator.

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[OMBUDS]` | v451 | Regulatory & Oversight Bodies → Ombudsman (110) | constitution provides for an **Ombudsman** (1 / 2) | **83** (12, 84 as distant proxies) |
| `[HR]` | v476 | Regulatory & Oversight Bodies → Human Rights (112) | provides for a **human-rights commission** (1 / 2) | **83, 84** |
| `[CC]` | v472 | Regulatory & Oversight Bodies → Corruption (111) | provides for a **counter-corruption commission** (1 / 2) | none (hostile-witness / §5 candidate test) |
| `[MEDCOM]` | v466 | Regulatory & Oversight Bodies → Media (111) | mentions a **media-market regulatory body** (1 / 2) | **85** |
| `[BANK]` | v457 | Regulatory & Oversight Bodies → Central Bank (110) | provides for a **central bank** (1 / 2) | **81** (shared w/ topic 13) |
| `[BANKGOAL]` | v464 | Regulatory & Oversight Bodies → Central Bank (110) | central-bank **goal** (gate `BANK`=1): 1 price-stability alone, 2 + compatible, 3 + conflicting, 90 left to law, 98 NS, 99 NA | **81** |
| `[EXINST]` | v479 | Regulatory & Oversight Bodies → Additional Independent Agencies (112) | any **additional central independent regulatory agency** (1 / 2) — *the only audit-office proxy* | **82, 85** |
| `[EXINST1]` | v480 | Regulatory & Oversight Bodies → Additional Independent Agencies (112) | open-ended **which** agency (free text) — searched for audit / data-protection bodies | 82, 84, 85 |
| `[OVERSGHT]` | v431 | Elections → Oversight (104) | **electoral** commission/court: 1 Commission, 2 Court, 3 Both, **4 Neither** | **75** (owned by topic 09) |
| `[PETITION]` | v612 | Citizen Rights → Petition (145) | constitution provides a **right of petition** (1 / 2) | **23** |
| `[INVEXE]` | v262 | Legislature → Oversight Powers (65) | legislature may **investigate the executive** (1 / 2 / 98 NS) | **41** (committees of inquiry) |
| `[JC]` | v469 | Regulatory & Oversight Bodies → Judicial Council (111) | provides for a **Judicial Council** (1 / 2) | (Art 62, topic 07 — convergence ref only) |
| `[CIVIL]` | v475 | Regulatory & Oversight Bodies → Corruption (111) | **meritocratic civil-service** recruitment (1 / 2) | (Art 58, topic 06 — context only) |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; the first-pass file governs
each, revisited in §4/§5):

- **Every oversight body's design** — appointment majority, term length, non-renewability,
  removal grounds, immunity, independence guarantee. No variable (caveat 1). → the load-bearing
  limbs of Articles 82, 83, 84, 85.
- **A data-protection authority** as such (Art 12, Art 84). Only Greece, via `EXINST1`
  (caveat 2). → Article 12's "independent authority"; Article 84's data-protection commissioner.
- **The supreme audit institution** as a named body (only the catch-all `EXINST`; caveat 3). →
  Article 82.
- **Specialised-ombudsperson architecture** — the "separate offices by law" (Slovenia/Croatia)
  vs "deputies within one office" (Romania) choice. No variable. → Article 84.
- **Media-authority composition** — co-option, proportional nomination, staggered terms. Only
  the bare existence flag `MEDCOM`. → Article 85.
- **Good administration** (Art 23's second limb). `PETITION` codes only the petition right; the
  EU-Charter-41 "impartial, fair, timely handling" principle is uncoded. → Article 23.
- **Court continuing during a state of exception / judicial review of emergency measures**
  (Art 89). No emergency-oversight variable (caveat 4). → Article 89; see topic 10.
- **The independent Boundary Commission** and electoral-law cycle lock (Art 75). `OVERSGHT`
  sees only the election-administration body's bare existence. → Article 75; see topic 09.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26 EU
members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies (`nEU`) and
the 4 candidates (`cand`). `HU` = Hungary's coded value.

### 2a. The ombudsman (Article 83)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Ombudsman** provided for (`OMBUDS`=1) | 34% | 54% | **55%** | 20% | 100% | **1** |

**A constitutional ombudsman is just past the majority line in the EU — `OMBUDS`=1 at 55%
EUw (14/26).** The 14 EU adopters are **Austria, Bulgaria, Croatia, Finland, Greece, Malta,
Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden**; the 12 coded
non-adopters are **Belgium, Cyprus, Czech Republic, Denmark, Estonia, France, Germany,
Ireland, Italy, Latvia, Lithuania, Luxembourg**. **55% EUw is a floor, not a ceiling**:
three of the twelve "non-adopters" run functional ombudsman-type offices that CCP's strict
`OMBUDS` definition does not capture — **France** (Défenseur des droits, constitutionalised
2008, Art 71-1), **Estonia** (Chancellor of Justice, Arts 139–146) and **Denmark** (§55's
one-sentence delegation). Counting those, the *functional* EU prevalence is well above 55%.
Hungary codes `OMBUDS`=1 (`ombuds_comments` = "Commissioner for Fundamental Rights"). Among
nEU only **Argentina, Mauritius, Norway, South Africa** code 1 (20%) — the institution is an
EU/European signature, sparse elsewhere.

### 2b. Human-rights commission, and the unified-vs-separate question (Articles 83, 84)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Human-rights commission** (`HR`=1) | 19% | **0%** | **0%** | 5% | 0% | **2** |
| **Any** rights body (`OMBUDS`=1 **or** `HR`=1) | 46% | 54% | **55%** | 20% | 100% | **1** |

**Not one of the 26 EU constitutions codes a *separate* human-rights commission (`HR`=1 at
0% EUw).** The 38 `HR`=1 systems worldwide are post-1990 Global-South and South-Africa-Chapter-9
texts; the entire EU pool folds the human-rights-monitoring function **into the ombudsman**
(Austria's Human Rights Council under the Ombudsman Board; Finland's and Sweden's express
human-rights mandate; Slovenia's Human Rights Ombudsman). Hungary codes `HR`=2 with the
revealing comment "Commissioner for Fundamental Rights coded as ombudsman" — i.e. CCP records
the Hungarian body once, as `OMBUDS`=1. **The "any rights body" rate is therefore identical to
the ombudsman rate (55% EUw), because in the EU the two are never separate.** This is a clean
positive signal for SKELETON's architecture: a single Commissioner (Art 83) plus specialised
commissioners (Art 84) is exactly the EU pattern; a free-standing South-Africa-style human-rights
commission would be an EU-pool outlier (§5).

### 2c. Media regulatory body (Article 85)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Media regulator** mentioned (`MEDCOM`=1) | 16% | 15% | **16%** | 20% | 25% | **1** |

**A constitutional media-regulatory body is a minority even in the EU — `MEDCOM`=1 at 16%
EUw (4/26: Greece, Malta, Poland, Portugal).** This matches the first-pass §3h finding that
Portugal (Art 39), Poland (Arts 213–215) and South Africa (§192) are the unusual ones and
that most EU peers carry no constitutional media-oversight article (Germany relies on
Federal-Constitutional-Court *Rundfunkfreiheit* doctrine). **Hungary codes `MEDCOM`=1** —
`medcom_comments` = "detailed rules for the organ supervising media services, press products
and the infocommunications market shall be regulated by a cardinal act," i.e. the 2010-era
NMHH/Media-Council reference. **This is the hostile-witness crux of the topic:** the variable
records only *that* a media body is named, not whether it is captured (the 2010 Media Council)
or pluralism-protecting (Portugal's co-option). SKELETON Article 85 re-enables such a body by
cardinal Act — the data can neither endorse nor warn against that, only locate it in a 16%-EUw
minority (§4, §5).

### 2d. Counter-corruption commission (hostile-witness / candidate test)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Counter-corruption commission** (`CC`=1) | 10% | **0%** | **0%** | 5% | 0% | **2** |

**Not one EU constitution codes a counter-corruption commission (`CC`=1 at 0% EUw).** This
positively confirms first-pass §4c ("no major peer constitutionalises an anti-corruption
commission"); the 21 `CC`=1 systems are Global-South. Hungary codes `CC`=2. SKELETON contains
no constitutional anti-corruption body — **the data vindicates that omission** (§5), and by
extension supports hungarian-baseline §6f's call to *discard* the Sovereignty Protection
Office rather than constitutionalise any such specialised enforcement organ.

### 2e. Central bank (Article 81 — shared with topic 13)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Central-bank** provision (`BANK`=1) | 41% | 50% | **50%** | 40% | 100% | **1** |
| central-bank goal **specified** (`BANKGOAL`∈{1,2,3}) | 12% | 12% | **11%** | 0% | 75% | 90 |
| └ **price stability alone** (`BANKGOAL`=1) | 4% | 8% | **8%** | 0% | 25% | 90 |
| └ goal **left to law** (`BANKGOAL`=90) | 4% | 4% | **4%** | 5% | 0% | **90** |

A constitutional central-bank clause is **exactly a coin-flip in the EU — `BANK`=1 at 50%
EUw (13/26)**: adopters **Bulgaria, Croatia, Cyprus, Czech Republic, Estonia, Finland,
Germany, Lithuania, Poland, Portugal, Slovakia, Slovenia, Sweden**; the other 13 (incl.
Austria, France, Italy, Spain, Netherlands) leave it to statute. An explicit goal is rare
(11% EUw); only **Czech Republic and Poland** specify "price stability alone" (8% EUw), and
Hungary codes `BANKGOAL`=90 ("monetary policy as set out by a cardinal act") — the modal
"left to law" choice, which SKELETON Article 81 ("mandate … set out in law in conformity with
EU law") maps to exactly. This row is reported here because Article 81 is dual-tagged; the
deep treatment is **topic 13** (`public-finances-and-fiscal-rules-pass2.md` §2b), with which
these numbers are identical.

### 2f. Additional independent agencies — and the audit office hiding inside (Articles 82, 85)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| any **additional independent regulatory agency** (`EXINST`=1) | 68% | 62% | **63%** | 55% | 75% | **1** |
| └ an **audit/control body** named in `EXINST1` text | — | 31% | — | — | — | — |
| └ a **data-protection authority** named in `EXINST1` text | — | 4% | — | — | — | — |

`EXINST`=1 (63% EUw, 16/26) is a catch-all and does not isolate any one body, but its
`EXINST1` free text is informative. **A supreme audit / control body is named by 8 of the 26
EU systems** — **Cyprus** (auditor general), **Czech Republic** (supreme auditing office),
**Estonia** (state audit office), **Ireland** (comptroller and auditor general), **Latvia**
(comptroller general), **Lithuania** (state controller), **Poland** (supreme chamber of
control), **Slovakia** (supreme control office). This **revises topic 13's reported "audit
body in 0 of 26 EU `EXINST1`"** (public-finances pass-2 caveat 3): topic 13's regex matched
only *audit/accounts/comptroller/Rechnungshof/cour des comptes/tribunal de cuentas* and so
missed the "chamber of control / state controller / control office" phrasings. The corrected
figure is **8/26 (31% EU)** — still a partial view (it omits the dozen EU systems that house
the audit office in a *dedicated* article CCP does not link to `EXINST`), but materially more
than zero. Separately, **Greece** is the **one** EU system whose `EXINST1` names a
**data-protection authority** ("independent authority to protect personal data … and secrecy
of … communication") — the sole EU constitutional anchor for Article 12/84's independent DPA
(caveat 2). Hungary codes `EXINST`=1.

### 2g. Electoral oversight body (Article 75 — owned by topic 09)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Electoral **Commission** only (`OVERSGHT`=1) | 42% | 19% | **20%** | 30% | 0% | **4** |
| **Any** constitutional electoral oversight body (`OVERSGHT`∈{1,2,3}) | 50% | 19% | **20%** | 55% | 0% | **4** |
| **Neither** (`OVERSGHT`=4) | 38% | 73% | **72%** | 45% | 100% | **4** |

Reproduced from `elections-and-referenda-pass2.md` §2c for cross-topic completeness: a
constitutional electoral-oversight body is a **20% EUw minority** (the EU norm, 72% EUw, is
"Neither" — election administration left to law, reflecting deep rule-of-law cultures), while
non-EU democracies constitutionalise it more (55%). Hungary codes `OVERSGHT`=4. SKELETON
Article 75 (independent National Election Commission **and** Boundary Commission) moves Hungary
*into* the minority on purpose, as a PLAN §7 abuse-resistance choice. **The full verdict,
including the CCP-invisible Boundary Commission and the electoral-law cycle lock, belongs to
topic 09**; §4 below states only the cross-reference.

### 2h. Right of petition (Article 23)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Right of petition** (`PETITION`=1) | 58% | 81% | **79%** | 60% | 100% | **1** |

**The right of petition is solidly Mainstream — `PETITION`=1 at 79% EUw (21/26).** The only
four EU non-adopters are **Finland, Ireland, Malta, Sweden** (where ombudsman/parliamentary
channels substitute). Hungary codes `PETITION`=1 (`petition_comments` notes it "can be
restricted during special legal order"). This is the coded backbone under Article 23's first
limb; the article's **good-administration** second limb (EU-Charter-41) is uncoded (caveat 1).

### 2i. Legislative investigation of the executive (Article 41)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| legislature may **investigate** the executive (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | 98 |

**Parliamentary investigation power is Mainstream — `INVEXE`=1 at 62% EUw.** This is the
coded proxy for Article 41's committees of inquiry "with the right to demand information,
documents, and testimony." Hungary codes `INVEXE`=98 (Not Specified — the 2011 text does not
flag the power on this variable; cf. §3d). Identical to the figure reported in topic 13 §2e;
the variable is fully developed in the legislature pass-2 file (topic 05). Reported here
because Article 41 is dual-tagged to this topic's oversight cluster.

### 2j. Adjacent, out-of-scope convergence references

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Judicial Council** (`JC`=1) — Art 62, topic 07 | 63% | 65% | **63%** | 30% | 100% | **2** |
| **Meritocratic civil service** (`CIVIL`=1) — Art 58, topic 06 | 30% | 19% | **19%** | 30% | 0% | **1** |

Logged once for orientation only. `JC`=1 (63% EUw) bears on Article 62 (topic 07): note
Hungary codes `JC`=2 (no constitutional judicial council — the OBH single-president model),
and SKELETON Article 62 *adds* a National Council of the Judiciary, i.e. moves Hungary from
`JC`=2 toward the 63%-EUw norm — but that verdict is topic 07's. `CIVIL` bears on Article 58
(topic 06). Neither is scored in §4.

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08–13): for every `cowcode`, each variable's values were walked
in `year` order across all coded country-years (1789–2023); residual codes (96/97/98/99) and
NaN skipped; consecutive identical states collapsed; an adopt → explicit-deny transition
counts as a repeal. Two refinements separate genuine repeals from coding churn and regime
replacement:

- A **within-system peer removal** is an adopt→deny transition inside the peer's *current*
  `systid`, in an EU ∪ nEU ∪ cand system.
- A **genuine current peer repeal** additionally requires the peer's **current in-force value
  to still be the denied value** — the honest flip-flop test.

| Variable (design unit) | all-time +/− | post-1990 +/− (net) | within-system peer removals | **genuine current peer repeals** |
|---|---|---|---|---|
| `OMBUDS` (ombudsman, Art 83) | +63 / −13 | +48 / −10 (**+38**) | none (1 non-peer: Armenia) | **none** |
| `HR` (human-rights commission) | +38 / −1 | +36 / −1 (**+35**) | none | **none** |
| `CC` (counter-corruption) | +23 / −9 | +17 / −7 (**+10**) | none (2 non-peer: Honduras) | **none** |
| `MEDCOM` (media regulator, Art 85) | +39 / −9 | +29 / −4 (**+25**) | none (2 non-peer: Gambia, Gabon) | **none** |
| `BANK` (central bank, Art 81) | +75 / −20 | +42 / −8 (**+34**) | none (1 non-peer: Rwanda) | **none** |
| `EXINST` (additional agencies, Art 82/85) | +117 / −64 | +45 / −12 (**+33**) | none (2 non-peer: Jordan, N. Korea) | **none** |
| `OVERSGHT` (electoral body, Art 75) | +76 / −20 | +35 / −6 (**+29**) | none | **none** |
| `PETITION` (right of petition, Art 23) | +71 / −40 | +32 / −13 (**+19**) | none (1 non-peer: Gabon) | **none** |
| `INVEXE` (investigate executive, Art 41) | +15 / −6 | +5 / −3 (**+2**) | **Netherlands** | **Netherlands** |

### 3a. The spreading clauses — rising fast, zero genuine peer repeals

- **`OMBUDS` (Art 83): net +38 post-1990 (+48 / −10), zero peer within-system removals.** The
  one within-system repeal anywhere is **Armenia** (2005→2015, a non-peer); the one peer repeal
  counting regime-replacement is Chile (across-system). **No EU or candidate system has ever
  removed an ombudsman from a living text.** The EU adoption timeline is the post-authoritarian
  wave the first-pass file describes: **Spain 1978, Portugal 1976, Austria 1945→(1977 amend.),
  Poland 1997, Croatia 1991, Slovenia 1991, Greece 2001, Romania 1991, Bulgaria 2006, Malta
  2020, Netherlands 2002** — exactly the democratic-renewal precedent Hungary's draft invokes.
  Strong durability backing for Article 83.
- **`HR` (human-rights commission): net +35, one all-time repeal, zero peer repeals.** Spreading
  fast worldwide and rock-solid where adopted — but at a **0% EU level** (§2b). Durable *and*
  EU-absent: the relevant fact for SKELETON is the level, not the durability.
- **`BANK` (Art 81): net +34 post-1990 (+42 / −8), zero genuine peer repeals.** The one
  within-system repeal is Rwanda (non-peer). Consistent with topic 13's headline that the
  central-bank clause is the most durable provision in its pool (topic 13's adopt count runs
  higher under a different founding-adoption convention; the −8 and the zero-peer-repeals
  finding are identical). Rock-solid where adopted.
- **`MEDCOM` (Art 85): net +25, zero peer repeals.** Durable where adopted — the two
  within-system repeals are Gambia and Gabon (non-peer). But a **16% EUw level** (§2c): again,
  durable yet rare.
- **`PETITION` (Art 23): net +19, zero genuine peer repeals.** Higher gross churn (+71/−40
  all-time) than its net suggests, but the removals are across-system regime replacements
  (France, Poland histories), none a genuine current peer repeal. Durable at a strong 79% EUw
  level.
- **`OVERSGHT` (Art 75): net +29, zero within-system repeals** — reproduced from topic 09.

### 3b. The catch-all churns, but not within living systems

- **`EXINST` (Art 82/85): net +33 post-1990, but the noisiest variable in the topic** (+117 /
  −64 all-time; 15 peer repeals once regime-replacement is counted — Austria, Brazil, Bulgaria,
  Chile, Denmark, France, Greece, Italy, Japan, Lithuania, Poland, South Africa, Ukraine). **All
  15 are across-system** (an old constitution coded `EXINST`=1, its replacement `EXINST`=2):
  the catch-all's membership shifts every time a constitution is rewritten and the coder's list
  of "miscellaneous agencies" changes. **Zero within-current-system repeals, zero genuine peer
  repeals.** Treat `EXINST` as a noisy proxy, not a clean signal — its 63%-EUw level (§2f) is
  the usable number, its churn is coding artefact.

### 3c. The one peer flip — a single Netherlands recoding, below the bar

- **`INVEXE` (Art 41): net +2 post-1990, one genuine current peer repeal — the Netherlands**
  (1887→2002, current value still denied). This is the **same single Netherlands flag topic 13
  found** on `INVEXE`: a checkbox/scope recoding in the Dutch 1983/2002 consolidation, one EU
  system, far below the ≥3-system contentious-flip-flop bar. Hungary already codes `INVEXE`=98,
  so it touches no SKELETON choice substantively; it bears only on Article 41's investigate
  limb (cross-topic with the legislature).

**No in-scope variable is a ≥3-system contentious flip-flop.** The only genuine current peer
repeal in the entire topic is the single Netherlands `INVEXE` recoding. Every body SKELETON
relies on — ombudsman, central bank, media regulator (where named), petition, additional
agencies — is **durable where adopted, with zero EU within-system genuine repeals.** The two
EU-absent bodies (`HR`, `CC`) are durable *and* absent; their relevance is the absence.

### 3d. The Hungarian trajectory

Across `systid` breaks (Horthy/interwar → 1946 republic → 1949 communist → **998 Fundamental
Law 2011**):

- **`OMBUDS`: 2 → 1, settled.** Coded 1 from the 1949-systid text (reflecting the post-1989
  amendment that created the ombudsman, fleshed out by Act LIX of 1993) and `OMBUDS`=1 in 2011.
  Hungary is a stable ombudsman adopter — the institution hungarian-baseline §5b marks "keep."
- **`HR`: 2 throughout / `CC`: 2 throughout.** Hungary has never coded a separate human-rights
  commission or a counter-corruption commission — consistent with the EU pool and with omitting
  both now.
- **`MEDCOM`: 2 → 1 (2011).** The constitutional media-body reference was *added* by the 2011
  Fundamental Law — i.e. Hungary's `MEDCOM`=1 is the captured 2010-era NMHH/Media-Council
  (hungarian-baseline §6f), not a pluralism guarantee. The durability data cannot see this; §4
  flags it.
- **`BANK`: 2 → 1 (1949), stable; `BANKGOAL`: 99 → 98 (1949) → 90 (2011)** — the 2011 text left
  the central-bank mandate to a cardinal Act, the formulation SKELETON Article 81 keeps.
- **`EXINST`: 2 → 1 (1946), stable.**
- **`OVERSGHT`: 1 (1919) → 4 (1920), settled at "Neither"** — electoral oversight left to law.
- **`PETITION`: 96 → 2 (1920) → 1 (1949), stable** — petition right present for 75 years.
- **`INVEXE`: 98 → 1 (1949) → 98 (2011)** — the 2011 text recoded the investigation power back
  to Not Specified (committees of inquiry now sit in SKELETON Article 41).

**Summary.** Every body SKELETON *includes* — ombudsman, central bank, the additional-agency
frame, the petition right — is durable where adopted, with **zero EU genuine repeals**. Every
body SKELETON *omits or folds in* — a separate human-rights commission, a counter-corruption
commission — is EU-absent (0% EUw), so the omission tracks the pool. The two flags are
benign: one non-peer ombudsman repeal (Armenia) and one Netherlands `INVEXE` recoding. **But
the topic's design substance — every term, majority, and removal rule in Articles 82–85 — is
uncoded, so durability is silent exactly where the abuse-resistance stakes are highest.**

---

## 4. SKELETON design check

Scope: the ten articles tagged `ombudsman-and-oversight-bodies` — **12** (Part II), **23**
(Part II), **41** (Part V), **75** (Part XI), **81, 82** (Part XII), **83, 84, 85** (Part XIII),
**89** (Part XIV). Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥ 50% EUw + stable;
**Defensible minority** 20–50% EUw + durable where adopted + a topic-file/DECISIONS argument;
**Outlier** < 20% EUw OR repealed in ≥ 3 systems. Every testable cell points to a §2/§3 number;
uncoded limbs are named explicitly.

### Article 12 — Protection of personal data (Part II)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Personal data processed only on a lawful basis, **subject to supervision by an independent authority** | DPA **uncoded**; the sole EU constitutional anchor is Greece via `EXINST1` (4% EU, §2f) | — | **Mainstream as an EU-law obligation; CCP-invisible as a comparative variable.** An independent DPA is *required* by GDPR Art 51, not chosen — the independence the ECJ enforced against Hungary in **C-288/12** (premature termination of the Data Protection Supervisor). First-pass §3i and hungarian-baseline §6f govern; CCP contributes only the Greek datapoint. |

### Article 23 — Right of petition and good administration (Part II)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Right of petition** with a reasoned reply | `PETITION`=1 **79% EUw**; `HU`=1 | net +19, zero genuine peer repeals (3a) | **Mainstream.** 21/26 EU; only FI, IE, MT, SE omit it. |
| **Right to good administration** (impartial, fair, timely handling) | **uncoded** (EU-Charter-41; not a CCP variable) | — | **Not testable; first-pass / CFR 41 govern.** A modern limb absent from the CCP scheme. |

### Article 41 — Committees and powers of inquiry (Part V)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Committees of inquiry with power to **demand information, documents, testimony** | `INVEXE`=1 **62% EUw**; `HU`=98 | net +2; **one** Netherlands genuine repeal (3c), below the ≥3 bar | **Mainstream.** Parliamentary investigation is the EU norm (62% EUw). The lone Netherlands recoding is not a flip-flop. Cross-topic with the legislature (topic 05); the cardinal-Act detail referral sits in Art 42a's closed list. |

### Article 75 — Electoral administration and constituency delimitation (Part XI)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Independent **National Election Commission** | `OVERSGHT`∈{1,2,3} **20% EUw**; `HU`=4 | net +29, zero within-system repeals (3a) | **Defensible minority (20% EUw), durable — owned by topic 09.** The EU norm is "Neither" (72% EUw), reflecting rule-of-law cultures Hungary lacks; nEU constitutionalises more (55%). The move into the minority is a deliberate PLAN §7 choice. |
| Independent **Boundary Commission** + electoral-law cycle lock | **uncoded** | — | **Not testable here; topic 09 + DECISIONS 2026-05-28 govern.** `OVERSGHT` sees only the bare administration body. |

### Article 81 — The National Bank of Hungary (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary has a **central bank**, **independent**, mandate **set out in law per EU law** | `BANK`=1 **50% EUw**; goal-to-law `BANKGOAL`=90 is HU's code; explicit goal only 11% EUw | net +34, zero peer removals (3a) | **Mainstream (on the 50% line), durable; shared with topic 13.** Half the EU constitutionalises the bank; leaving the mandate to law is the modal choice (even Germany codes `BANKGOAL`=98). Independence guarantee itself uncoded. Topic 13 owns the deep treatment. |

### Article 82 — The State Audit Office (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary has a **supreme audit office** answering to the National Assembly | catch-all `EXINST`=1 **63% EUw**; an audit/control body named in **8/26 EU** `EXINST1` (§2f); `HU`=1 | `EXINST` net +33, no within-system repeals (3b, noisy) | **Existence Mainstream; design uncoded.** First-pass §3.5: *every* peer has an SAI. CCP partially sees it (8/26 EU explicitly via `EXINST1` — **revising topic 13's 0/26**), but cannot reach the term or majority. |
| President elected by **two-thirds**, **non-renewable 12-year** term | **uncoded** (no SAI-term variable) | — | **Not testable; DECISIONS + first-pass govern.** Two-thirds election is DECISIONS 2026-05-18. *Hostile-witness:* first-pass §3b/§5b notes the 12-year term (Austria Art 122) is the longest in the EU pool, with Romania's 9-year and Germany's Art-114 judicial-independence analogue as alternatives — the same open question topic 13 §5 flags. |

### Article 83 — The Commissioner for Fundamental Rights (Part XIII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary has an **ombudsman** protecting fundamental rights | `OMBUDS`=1 **55% EUw** (a floor — FR/EE/DK functional offices coded 2, §2a); `HU`=1 | net +38, zero genuine peer repeals (3a) | **Mainstream and durable.** Just past the majority line, higher counting functional ombudsmen; the post-authoritarian-renewal precedent (3a) is the decisive one for Hungary. |
| Function **unified** in one Commissioner (not a separate human-rights commission) | `HR`=1 at **0% EUw** — every EU peer folds HR into the ombudsman (§2b) | `HR` net +35 but EU-absent | **Mainstream — the unified design is the EU-universal choice.** A separate HR commission would be the outlier (§5). |
| Elected by **two-thirds**, **non-renewable six-year** term, independent | **uncoded** (no term/majority variable) | — | **Not testable; DECISIONS + first-pass govern.** Two-thirds non-renewable is DECISIONS 2026-05-18; first-pass §3b prefers a non-renewable long term — SKELETON's six-year non-renewable aligns. |

### Article 84 — Specialized commissioners (Part XIII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Specialised commissioners (children, nationalities, **data protection**) may be **established by cardinal Act**, independent | no dedicated variable; `HR`=0% EUw; DPA only Greece via `EXINST1` (§2f) | — | **Not cleanly testable; first-pass governs.** The data-protection limb is an EU-law requirement (GDPR 51; C-288/12). The "separate offices by law" (Slovenia Art 159 / Croatia) vs "deputies in one office" (Romania) choice is uncoded; first-pass §3e prefers the Slovenian authorisation-by-law model. **Reconciliation flag (§6):** "by cardinal Act" is not in Art 42a's closed list. |

### Article 85 — Independent regulatory authorities (Part XIII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Independent **regulatory authorities** (media, competition, e-comms, financial supervision) may be **established by cardinal Act** | enabling frame `EXINST`=1 **63% EUw**; `HU`=1 | `EXINST` net +33, no within-system repeals (noisy, 3b) | **Mainstream as an enabling clause.** Two-thirds of the EU pool names some additional independent agency. |
| A **media-oversight body** among them | `MEDCOM`=1 **16% EUw** (GR, MT, PL, PT); `HU`=1 (the 2011 NMHH) | net +25, zero peer repeals (3a) | **Outlier on the strict threshold (16% EUw < 20%), but durable where adopted — flag for human review.** *Hostile-witness:* Hungary's `MEDCOM`=1 is the **captured 2010 Media Council** (hungarian-baseline §6f), and CCP cannot tell a captured body from a pluralism-protecting one. First-pass §3h/§5b recommends a *stronger* anti-capture anchor (Portugal Art 39 co-option + South Africa §192 substantive mandate + staggered terms), whereas SKELETON Article 85 is a thin enabling clause. §5/§6 surface the gap. **Reconciliation flag:** "by cardinal Act" not in Art 42a's closed list. |

### Article 89 — Limitations and oversight during a state of exception (Part XIV)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Constitutional Court continues full jurisdiction**; emergency measures **subject to judicial review** | **uncoded** — no emergency-oversight variable (caveat 4) | — | **Not testable here; topic 10 governs.** `emergency-powers-pass2.md` reached the same "no variable" finding for Article 89. DECISIONS 2026-05-18 ("Constitutional Court remains fully active") is the keystone safeguard; CCP contributes nothing. |

**Overall.** **No in-scope SKELETON choice is an Outlier on the evidence except the
media-body limb of Article 85 (16% EUw), and there is no contentious flip-flop anywhere.** The
coded backbones — the **ombudsman** (Art 83, 55% EUw and a floor, net +38, zero peer repeals),
the **right of petition** (Art 23, 79% EUw), the **central bank** (Art 81, 50% EUw, durable),
and **parliamentary investigation** (Art 41, 62% EUw) — are Mainstream and durable. The
**unified ombudsman** (no separate HR commission) matches **100% of the EU pool**. The
**electoral-oversight body** (Art 75, 20% EUw) is a deliberate Defensible minority owned by
topic 09. The genuinely uncoded heart of the topic — every **term, majority, and removal rule**
in Articles 82–85, the **data-protection authority** (Arts 12/84), and **emergency oversight**
(Art 89) — is where the first-pass file and DECISIONS must carry the weight, and where the
post-2010 abuse-resistance design actually lives.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article covers**.
Running the in-force EU pool against Articles 12, 23, 41, 75, 81–85, 89:

**Patterns ≥ 66% EUw already covered (no action):** the **right of petition** (`PETITION`
79% EUw → Art 23). **No other in-scope coded pattern reaches the 66% bar** — the ombudsman
(55%), additional agencies (63%), parliamentary investigation (62%), central bank (50%),
electoral body (20%), media regulator (16%), human-rights commission (0%) and
counter-corruption commission (0%) all sit below it. **There is no prevalence-driven
must-add.**

**Below the bar / uncoded, surfaced for the human reader (hostile-witness):**

1. **A separate human-rights commission — propose *not* adding.** `HR`=1 at **0% EUw**: every
   EU peer folds human-rights monitoring into the ombudsman (§2b). SKELETON's unified
   Commissioner (Art 83) + specialised commissioners (Art 84) is the EU-correct architecture;
   a free-standing South-Africa-Chapter-9 human-rights commission would be the EU-pool outlier.
   **Abuse-resistance (PLAN §7): neutral-to-favourable** — fewer separately-capturable offices.
   **Recommendation: do not add.**

2. **A counter-corruption commission — propose *not* adding.** `CC`=1 at **0% EUw** (§2d)
   positively vindicates first-pass §4c. No EU peer constitutionalises one. This also supports
   hungarian-baseline §6f's call to *discard* the Sovereignty Protection Office rather than
   entrench any specialised enforcement organ. **Recommendation: do not add** (let
   anti-corruption work happen within the audit office, prosecution, and ombudsman frame).

3. **A stronger media-authority anchor (Article 85) — defer to human.** The media body is a
   16%-EUw minority (§2c) and Hungary's `MEDCOM`=1 is the captured 2010 Media Council (§3d).
   First-pass §3h/§5b recommends *more* than SKELETON's thin enabling clause: Portugal Art 39
   **co-option** + South Africa §192 **substantive pluralism mandate** + **staggered terms** +
   supermajority appointment — an explicit anti-capture design directly answering PLAN §7's
   "public media" watchlist row. **Abuse-resistance: this is the single highest-stakes design
   gap in the topic.** CCP cannot adjudicate (it codes only existence). **Recommendation:
   defer to human** — keep the bare enabling clause, or write the anti-capture composition into
   Article 85 (or Article 14, freedom of the media). A genuine open question.

4. **An explicit data-protection-authority clause (Articles 12 / 84) — defer to human.** An
   independent DPA is an EU-law requirement (GDPR 51) and the locus of a lost Hungarian ECJ
   case (C-288/12); **Greece is the one EU peer that constitutionalises it explicitly** (§2f).
   SKELETON routes it through Article 12's "independent authority" + Article 84's cardinal-Act
   commissioners. **Recommendation: defer to human** — name the DPA's independence in the text
   (Greece model, hardening against a repeat of C-288/12) or leave it to Article 84. Low risk
   either way; the explicit route is more abuse-resistant.

5. **A shared independence clause for all oversight bodies (Part XIII) — defer to human.**
   First-pass §5a recommends a South-Africa-§181-style single clause (independence,
   anti-interference, protection duty on other organs, accountability to Parliament) governing
   Articles 82–85 at once. Uncoded by CCP; an architecture choice. **Recommendation: defer to
   human** — a textually efficient, doctrinally strong addition that costs nothing in
   prevalence terms.

**What SKELETON already does well and should not lose:** the **ombudsman** (Art 83, Mainstream
+ durable + post-authoritarian-renewal precedent), the **unified** rights body (matches 100%
of EU), the **right of petition** (Art 23, 79% EUw), and the two vindicated omissions — **no
separate human-rights commission** and **no counter-corruption commission** (both 0% EUw). The
provisions CCP cannot see — the appointment/term/removal rules, the data-protection authority,
the media-authority composition, and emergency oversight — are exactly where the first-pass
file, DECISIONS, and hungarian-baseline must carry the weight.

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or CROSS-REFS
(per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 83 — record the ombudsman as Mainstream/durable and the unified design as
  EU-universal.** `OMBUDS`=1 is 55% EUw (a floor — FR/EE/DK functional ombudsmen coded 2),
  net +38 post-1990 with zero genuine peer repeals; and **no EU constitution carries a separate
  human-rights commission** (`HR`=0% EUw), so the single-Commissioner-plus-specialised-deputies
  design is the EU-correct one. The two-thirds non-renewable six-year term is uncoded
  (DECISIONS 2026-05-18 governs).
- **Article 85 — record the media-body invisibility and the open anti-capture question.** A
  constitutional media regulator is a 16%-EUw minority (Outlier on the strict threshold), and
  CCP cannot distinguish Hungary's captured 2010 Media Council (`MEDCOM`=1) from a
  pluralism-protecting body. The live design choice is SKELETON's thin enabling clause vs the
  first-pass §3h anti-capture anchor (Portugal co-option + South Africa substantive mandate +
  staggered terms) — directly on the PLAN §7 "public media" watchlist.
- **Article 82 — refine topic 13's audit-office reading.** CCP has no SAI variable; the
  catch-all `EXINST`=1 is 63% EUw, and an audit/control body is named in **8 of 26 EU**
  `EXINST1` texts (Cyprus, Czech Republic, Estonia, Ireland, Latvia, Lithuania, Poland,
  Slovakia) — **correcting public-finances pass-2 caveat 3's "0 of 26."** Existence is in fact
  universal (first-pass §3.5); the 12-year / two-thirds design stays uncoded and remains the
  open question topic 13 §5 flags (12-year Austria vs 9-year Romania + German Art-114
  judicial-independence analogue).
- **Articles 12 / 84 — record the data-protection-authority blind spot.** No CCP DPA variable;
  **Greece alone** anchors one constitutionally (via `EXINST1`). An independent DPA is an
  EU-law requirement (GDPR 51) and the subject of the lost Hungarian case **C-288/12**; the
  reader should not read CCP silence as weak support.
- **Vindicated omissions — record.** `HR` (0% EUw) and `CC` (0% EUw) confirm that SKELETON
  correctly omits both a separate human-rights commission and a counter-corruption commission,
  and supports discarding the Sovereignty Protection Office (hungarian-baseline §6f).

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for Articles 12, 23, 41, 75, 81,
  82, 83, or 84. Every coded choice is Mainstream or a durable Defensible minority; the only
  Outlier is the media-body limb of Article 85 (16% EUw), and it is durable where adopted and
  backed by a strong abuse-resistance argument — so it is **flagged for human review, not
  recommended for removal**.
- **One genuine open design question (Article 85):** thin enabling clause vs an explicit
  anti-capture media-authority design (co-option / staggered terms / substantive pluralism
  mandate). The highest-stakes item in the topic; surfaced not decided (§5.3).
- **Reconciliation flag (consistency / cross-reference workflow):** Articles **84 and 85**
  both provide for bodies "established by **cardinal Act**," but the DECISIONS 2026-05-28
  **closed list of cardinal Acts (Art 42a)** lists only the electoral system (38), committees
  of inquiry (41), Constitutional Court procedure (68), electoral administration (75), states
  of exception (87–90), and EU participation (93) — **not** specialised commissioners or
  independent regulatory authorities. This is the **same drafting tension topic 13 flagged for
  Articles 79–80**: the drafter should reconcile whether "cardinal Act" in Articles 84–85 means
  a true two-thirds cardinal Act (requiring an Art 42a list entry) or an ordinary detailed Act.
  Surfaced only.
- **Cross-reference note:** Article 12 `cross_refs_out: [84]`, Article 23 `cross_refs_out: [83]`,
  Article 84 `cross_refs_in: [12]`, Article 83 `cross_refs_in: [23]` are internally consistent
  with the §4 dependency chain. A job for the cross-reference-audit workflow.

**No contentious flip-flop exists** in the in-scope variables: the only genuine current peer
repeal is the single Netherlands `INVEXE` checkbox recoding (Art 41, §3c), well below the
≥3-system bar, touching no substantive SKELETON choice.

---

*Pass-2 session 14. This is one of the better-coded topics on the **existence** question and
one of the worst on **design**. The confirmatory news is real: the **ombudsman** is Mainstream
and durable (55% EUw, a floor; net +38; zero peer repeals; the post-authoritarian-renewal
adoption pattern Hungary's draft invokes); the **right of petition** is solidly Mainstream
(79% EUw); the **unified** rights body matches 100% of the EU; and SKELETON's two omissions —
**a separate human-rights commission** and **a counter-corruption commission** — are positively
vindicated (both 0% EUw). The corrective news is also real: the **audit office** is more
visible in `EXINST1` (8/26 EU) than topic 13 reported (0/26). But CCP v5 is **structurally
blind to design**: it codes that a body exists, never how it is appointed, for how long, by
what majority, or how hard it is to remove — so the **12-year/two-thirds audit presidency
(Art 82)**, the **six-year/two-thirds ombudsman (Art 83)**, the **specialised-commissioner and
data-protection architecture (Arts 12, 84)**, and above all the **anti-capture media-authority
design (Art 85)** are testable only at, or below, the level of "a body of this kind exists."
For those — and they are the heart of the first-pass file's recommendations and the PLAN §7
abuse-resistance watchlist — the weight of evidence remains in
`research/topics/ombudsman-and-oversight-bodies.md`, DECISIONS, and hungarian-baseline.*

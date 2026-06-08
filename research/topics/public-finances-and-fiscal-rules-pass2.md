# Topic 13 — Public Finances and Fiscal Rules (pass 2)

*Quantitative complement to `research/topics/public-finances-and-fiscal-rules.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe — read this first

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw filter
returns 215 rows; the same **15 defunct systems** retained at a terminal `year < 1990`
(Austria-Hungary 1918, the historical-Germany `cowcode` 255 row, pre-1871 German
principalities, Great Colombia 1830, Republic of Vietnam 1975, Orange Free State,
Transvaal, etc.) are dropped, leaving **N = 200 in-force constitutions** — the identical
denominator topics 01, 03, 04, 05, 06, 08, 09, 10, 11 and 12 pass-2 use. Hungary is
`cowcode` 310, latest in-force row coded `year` 2023, `systid` 998 (the 2011 Fundamental
Law as amended).

Three pools, from `research/country-weights.md`: **EU** (26 members = top-26 by composite
score), **nEU** (20 non-EU democracies, ranks 27–50), **cand** (4 accession candidates in
the top-50). "**EUw**" is the composite-**score-weighted** rate within the EU-26 — the
metric the §4 verdict thresholds use. "**HU**" reports Hungary's coded value (raw, not a
boolean, because three of the relevant Hungarian cells carry residual codes that carry the
story — `taxes`=96, `bankgoal`=90, `invexe`=98). About **14 of the 200** systems carry NaN
on the legislature/regulatory modules (≈7%, the usual missing-module share); **the EU-26 is
fully coded** on every variable used here (e.g. `bank` splits 13/13 with zero EU NaN), so
EU and EUw rates run over the true base of 26.

### The five caveats that govern every reading below

**This topic is the most CCP-blind of the sixteen. The single biggest finding of the
first-pass file — the 2009–2013 constitutional debt-brake cluster (first-pass §3.3) — has
no variable at all.** Read these five caveats before any number.

1. **CCP v5 codes NO fiscal rule of any kind.** A full-text search of
   `codebook_v5.pdf` for *balanced budget, debt brake, debt ceiling, debt limit, deficit,
   public/sovereign borrowing, fiscal rule, golden rule* returns **zero** hits. There is no
   variable for a balanced-budget requirement, a structural-deficit cap, a stock-debt
   ceiling, a borrowing limit, an escape clause, a control account, or an amortisation
   rule. **Article 80 (Public debt) — the article that operationalises the first-pass file's
   central recommendation (prefer the Swiss/German *flow* rule to the Hungarian/Polish
   *stock* ceiling) — is therefore entirely untestable on prevalence.** For Article 80 the
   first-pass §3.3 verbatim survey and the **DECISIONS "Reserved for later sessions" item
   ("Concrete numeric debt rule … defer to cardinal Act per Art. 80")** are the governing
   evidence; §2/§3 can say nothing.

2. **The codebook's "Debt" section is a rights provision, not a fiscal one.** The TOC entry
   "Debt … 126" sits under *Duties → Criminal Procedures*, and its sole variable is
   **`[DEBTORS]` (v536) — "Does the constitution forbid the detention of debtors?"** This is
   the debtors'-prison clause, unrelated to public finance. It is reported once in §2g only
   to document that the entry-point hint "Criminal Procedures → Debt" leads here, **not** to
   fiscal debt; it bears on no in-scope article.

3. **No dedicated supreme-audit-institution variable exists.** The "State audit body"
   entry-point is **not** a standalone CCP variable. The closest proxy is **`[EXINST]`
   (v479) — "any additional central independent regulatory agencies (not including a
   counter-corruption commission, human rights commission, central bank, or election
   commission)"** — an explicit catch-all that lumps the audit office (if coded at all) with
   every other miscellaneous agency, and a free-text follow-up `[EXINST1]` (v480). A
   regex over `exinst1`/`exinst_comments` for *audit / court of accounts / comptroller /
   Rechnungshof / cour des comptes / tribunal de cuentas* finds an audit body in **0 of 26
   EU** systems (Hungary's own `exinst1` text is about cardinal-Act regulatory bodies, not
   the Állami Számvevőszék). **Article 82 (State Audit Office) is thus CCP-invisible beyond
   the generic `EXINST`=1; its 12-year term, two-thirds election and independence design are
   uncoded.** First-pass §3.5 and DECISIONS 2026-05-18 govern.

4. **No independent-fiscal-council / budget-council variable exists.** The first-pass §3.6
   headline — that Hungary's 2011 Art 44 Budget Council with a *binding veto over the
   budget* is an EU-wide outlier — cannot be tested either way: CCP codes neither fiscal
   councils nor their powers. (SKELETON has **dropped** the veto: Articles 78–82 contain no
   fiscal-council article at all. The drop is sound on first-pass grounds; CCP simply cannot
   corroborate it.)

5. **What CCP *does* code is the budget *as a legislative process*, the central bank's
   *existence and goal*, the *tax duty*, and *economic plans* — plus standard residual
   handling.** The fiscal questions CCP can see are narrow: (a) whether budget/tax/finance/
   spending bills get a *special legislative process* (`SPECLEG_*`, a checkbox: 1 = present,
   0 = absent); (b) whether a central bank is provided for and with what goal (`BANK`,
   `BANKGOAL`); (c) whether a *duty to pay taxes* is stated (`TAXES`); (d) whether *national
   economic plans* are mentioned (`ECONPLAN`). Binaries code 1 = Yes, 2 = No; residual codes
   90 (left to law), 96/97/98 (other / undetermined / not specified), 99 (NA) fall in the
   `raw` denominator but never the numerator. `SPECLEG_*` and `BANKGOAL` are **gated**
   (asked only where `LEGISL`=1 / `BANK`=1); in the EU pool both gates hold for all 26.

The honest summary: **CCP can test the *budget-procedure frame* and the *central-bank
clause* of this topic well, and is silent on its *substance* — fiscal rules, the audit
office's design, the fiscal council, the legality-of-taxation principle, and local fiscal
adequacy.** The decision-relevant facts for the human reader are mostly in the parts CCP
cannot see.

---

## 1. Variables covered by this topic

Variable names quoted verbatim from `data/characteristics/codebook_v5.pdf` (page numbers
are the codebook's printed pages).

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[SPECLEG_2]` | v276 | Legislature → Special Legislation (69) | **Budget Bills** have a special legislative process (checkbox: 1 present / 0 absent; gate `LEGISL`=1) | **43, 79** |
| `[SPECLEG_3]` | v276 | Legislature → Special Legislation (69) | **Tax Bills** special process (1 / 0) | **78** |
| `[SPECLEG_4]` | v276 | Legislature → Special Legislation (69) | **Finance Bills** special process (1 / 0) | 43, 79, 80 |
| `[SPECLEG_5]` | v276 | Legislature → Special Legislation (69) | **Spending Bills** special process (1 / 0) | 43, 79 |
| `[SPECLEG_1]` | v276 | Legislature → Special Legislation (69) | **Organic Law** special process (1 / 0) — the cardinal-Act device | **79, 80** (cross-ref 42a) |
| `[BANK]` | v457 | Regulatory & Oversight Bodies → Central Bank (110) | constitution provides for a **central bank** (1 Yes / 2 No) | **81** |
| `[BANKGOAL]` | v464 | Regulatory & Oversight Bodies → Central Bank (110) | central-bank **policy goal** (gate `BANK`=1): **1 price stability alone, 2 + compatible objectives, 3 + conflicting objectives (e.g. full employment)**, 90 left to law, 98 Not Specified, 99 NA | **81** |
| `[TAXES]` | v504 | Duties → Citizens (118) | constitution states a **duty to pay taxes** (1 Yes / 2 No / 96 other) | **78** |
| `[ECONPLAN]` | v647 | Special Issue Domains → Economic Legislation (153) | constitution mentions adoption of **national economic plans** (1 / 2) | 78 (hostile-witness) |
| `[EXINST]` | v479 | Regulatory & Oversight Bodies → Additional Independent Agencies (112) | any **additional central independent regulatory agency** (1 / 2) — *the only audit-office proxy* | **82** |
| `[EXINST1]` | v480 | Regulatory & Oversight Bodies → Additional Independent Agencies (112) | open-ended *which* agency (free text) — searched for an audit body | 82 |
| `[INTEXEC]` | v261 | Legislature → Oversight Powers (65) | legislature may **interpellate / executive must report**: 1 call as it sees fit, 2 report at intervals, 3 both, 4 neither | 81, 82 (reporting limb) |
| `[INVEXE]` | v262 | Legislature → Oversight Powers (65) | legislature may **investigate the executive** (1 Yes / 2 No / 98 NS) | 82 (audit/inquiry limb) |
| `[DEBTORS]` | v536 | Duties → Criminal Procedures → Debt (126) | forbids **detention of debtors** (1 / 2) — *the codebook "Debt" red herring; not fiscal* | none |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; the first-pass file governs
each, revisited in §4/§5):

- **Every fiscal rule** — balanced-budget requirement, structural-deficit cap, stock-debt
  ceiling, borrowing limit, escape clause, control account, amortisation rule. **No
  variable** (caveat 1). → Article 80 in full; Article 78's "sustainability" limb.
- **The supreme audit institution's design** — existence as such, term length, the
  two-thirds election, non-renewability, judicial-independence analogue. Only the catch-all
  `EXINST` (caveat 3). → Article 82.
- **The independent fiscal council** and its powers (advisory vs the rejected binding veto).
  No variable (caveat 4).
- **The legality-of-taxation principle** (*nullum tributum sine lege*) and the
  **ability-to-pay / progressivity** principle. `TAXES` codes only whether a *duty* to pay
  is stated, not the legality or equity principle (first-pass §3.1 calls legality
  "universal"). → Article 78.
- **Budget-cycle mechanics** — Government initiative monopoly, submission deadline, the
  continuing-appropriation fallback (Estonia 1/12), supplementary budgets. `SPECLEG_2` codes
  only that *a special budget process exists*, not its design. → Articles 43, 79.
- **Local-government financial adequacy** (the Poland Art 167 "funds adequate for assigned
  tasks" model). No public-finance variable; the federalism/local module has no fiscal cell
  (REGION/REGIONS are geographic, TRANSFER is property). → Article 73; see
  `local-government-pass2.md` (topic 08).
- **The funding-identification rule** (Italy 81 "any law with new expenditure shall provide
  its cover"), **executive consent for expenditure-increasing amendments** (France 40),
  **single-fund / secret-funds ban** (Ireland 11 / Portugal 105). All uncoded (first-pass
  §3.9, §3.10).

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26 EU
members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies (`nEU`) and
the 4 candidates (`cand`). `HU` = Hungary's coded value.

### 2a. The budget as a special legislative process (Articles 43, 79)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Budget Bills** special process (`SPECLEG_2`=1) | 79% | 92% | **92%** | 65% | 100% | **1** |
| **Any** fiscal special process (`SPECLEG_2/3/4/5`=1) | 90% | 96% | **97%** | 65% | 100% | **1** |
| **Tax Bills** special process (`SPECLEG_3`=1) | 41% | 42% | **43%** | 70% | 0% | 0 |
| **Finance Bills** special process (`SPECLEG_4`=1) | 28% | 38% | **39%** | 40% | 0% | 0 |
| **Spending Bills** special process (`SPECLEG_5`=1) | 29% | 15% | **16%** | 40% | 0% | 0 |
| **Organic-law** special process (`SPECLEG_1`=1) | 24% | 31% | **29%** | 5% | 0% | **1** |

**A special process for the budget bill is all but universal in the EU — `SPECLEG_2`=1 at
92% EUw (24/26).** The only two EU systems that do *not* flag the budget as special are
**Croatia and Ireland**; the "any fiscal special process" rate is **97% EUw**. This is the
single strongest coded result in the topic and the backbone under Articles 43 and 79.
Hungary codes `SPECLEG_2`=1. The narrower bill-type cells are mixed: tax bills 43% EUw,
finance bills 39%, spending bills only 16% — Hungary, like most EU systems, folds these into
the single budget process rather than coding each separately (HU codes `SPECLEG_3/4/5`=0).
**The organic-law special process (`SPECLEG_1`=1) is 29% EUw** — the cardinal/organic-Act
device that Articles 79 and 80 invoke ("detailed rules … in a cardinal Act"); Hungary codes
it 1 (added in the 2011 text, §3d), the FR/ES/PT organic-law family.

### 2b. The central bank (Article 81)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Central-bank** provision (`BANK`=1) | 41% | 50% | **50%** | 40% | 100% | **1** |
| central-bank goal **specified** (`BANKGOAL`∈{1,2,3}) | 12% | 12% | **11%** | 0% | 75% | 90 |
| └ **price stability alone** (`BANKGOAL`=1) | 4% | 8% | **8%** | 0% | 25% | 90 |
| └ goal **left to law** (`BANKGOAL`=90) | 4% | 4% | **4%** | 5% | 0% | **90** |
| └ goal **Not Specified** (`BANKGOAL`=98) | — | 35% | — | — | — | — |

**A constitutional central-bank clause is exactly a coin-flip in the EU — `BANK`=1 at 50%
EUw (13/26).** The 13 EU adopters are **Bulgaria, Croatia, Cyprus, Czech Republic, Estonia,
Finland, Germany, Lithuania, Poland, Portugal, Slovak Republic, Slovenia, Sweden**; the 13
EU non-adopters (**Austria, Belgium, Denmark, France, Greece, Ireland, Italy, Latvia,
Luxembourg, Malta, Netherlands, Romania, Spain**) leave the central bank to statute. This is
a sharper split than first-pass §3.4 implied ("every peer except some older texts and
Ireland") — CCP's `BANK` requires actual *provisions for* a central bank, which the
statute-only systems lack. Hungary codes `BANK`=1. **An explicit constitutional goal is
rare: only 11% EUw specify any goal, only 8% EUw (Czech Republic, Poland) say "price
stability alone".** Among the 13 EU `BANK`=1 systems, ten leave the goal Not Specified
(98) or to law (90) — including **Germany** (`BANKGOAL`=98), whose Art 88 the first-pass
treats as the price-stability template — and only three (Czech Republic, Poland, Estonia)
specify a concrete goal. Hungary codes `BANKGOAL`=90 (left to law), the
modal choice; SKELETON Article 81's "mandate … set out in law in conformity with EU law"
maps to exactly that.

### 2c. The audit office and additional agencies (Article 82)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| any **additional independent regulatory agency** (`EXINST`=1) | 68% | 62% | **63%** | 55% | 75% | **1** |
| an **audit body** named in `EXINST1`/comments (text search) | 2% | 0% | **0%** | — | — | — |

**There is no clean read on the audit office.** `EXINST`=1 (63% EUw) is a catch-all for
*any* miscellaneous independent agency and does not isolate the supreme audit institution;
a free-text search of `EXINST1` and its comments for an audit/accounts/comptroller body
returns **0 of 26 EU** — the audit office, where coded at all, is not captured here.
(First-pass §3.5 documents that *every* peer constitution establishes an SAI; CCP simply has
no variable for it.) **So Article 82's existence, its 12-year non-renewable term, and its
two-thirds election are all CCP-invisible** (caveat 3). Hungary codes `EXINST`=1, but its
`EXINST1` text is about cardinal-Act regulatory bodies, not the Állami Számvevőszék.

### 2d. Taxation duty and economic plans (Article 78)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **duty to pay taxes** stated (`TAXES`=1) | 37% | 27% | **25%** | 20% | 100% | 96 |
| **national economic plans** mentioned (`ECONPLAN`=1) | 22% | 12% | **12%** | 10% | 0% | **2** |

**The coded "duty to pay taxes" is a minority and understates Article 78.** `TAXES`=1 is
25% EUw (7 EU: **Bulgaria, Croatia, Cyprus, Italy, Poland, Romania, Spain**); Hungary codes
`TAXES`=96 ("other") — its "contribute to common needs according to capacity" wording does
not fit the clean *duty* binary. But the variable codes only the *duty* form, **not** the
legality-of-taxation principle (*nullum tributum sine lege*, first-pass §3.1 "universal")
or the ability-to-pay/progressivity principle — which is Article 78's actual content and
which CCP does not code. So 25% EUw is a floor on Article 78's real prevalence, not a
measure of it. **`ECONPLAN`=1 (national economic plans) is 12% EUw — and SKELETON correctly
contains no such clause.** The 3 EU adopters (**Greece, Portugal, Spain**) are the older
1970s social-democratic texts; Hungary codes `ECONPLAN`=2 (no), and §3 shows this is the one
*fading* provision in the topic.

### 2e. Legislative oversight — the reporting/inquiry limbs (Articles 81, 82)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| interpellation / executive must report (`INTEXEC`∈{1,2,3}) | 64% | 81% | **80%** | 70% | 100% | **1** |
| legislature may **investigate** the executive (`INVEXE`=1) | 40% | 62% | **62%** | 55% | 50% | 98 |

**Parliamentary oversight of the executive is Mainstream** — `INTEXEC` (call-to-report /
regular-reporting) 80% EUw, `INVEXE` (investigate) 62% EUw. These bear only indirectly on
the topic: they are the generic backbone under the central bank's annual report to
Parliament (Article 81) and the audit office's reporting to the National Assembly
(Article 82). Hungary codes `INTEXEC`=1 (can call the executive to report) and `INVEXE`=98
(investigation power not specified on the executive-oversight variable — committees of
inquiry sit in SKELETON Article 41, cross-topic). These are fully developed in the
legislature/executive pass-2 files (topics 05, 06); reported here only as context.

### 2f. The "Debt" red herring (NOT Article 80)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| forbids **detention of debtors** (`DEBTORS`=1) | 15% | 8% | **8%** | 15% | 0% | **2** |

`DEBTORS` is the only variable in the codebook's "Debt" section (p126, under Criminal
Procedures). It is a debtors'-prison rights provision (8% EUw), unrelated to public/fiscal
debt, and bears on no in-scope article. Logged once so a future reader following the
"Criminal Procedures → Debt" entry-point hint does not mistake it for a fiscal-debt
variable (caveat 2). Hungary codes `DEBTORS`=2.

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08–12): for every `cowcode`, each variable's values were walked
in `year` order across all coded country-years (1789–2023); residual codes (96/97/98/99) and
NaN skipped; consecutive identical states collapsed; an adopt → explicit-deny transition
counts as a repeal. For checkbox variables (`SPECLEG_*`) the denied value is 0 (unchecked);
for binaries it is 2 (No). Two refinements separate genuine repeals from coding churn:

- A **within-system peer removal** is an adopt→deny transition inside the peer's *current*
  `systid`, in an EU ∪ nEU ∪ cand system.
- A **genuine current peer repeal** additionally requires the peer's **current in-force
  value to still be the denied value** — the honest flip-flop test.

| Variable (design unit) | all-time +/− | post-1990 +/− (net) | within-system peer removals | **genuine current peer repeals** |
|---|---|---|---|---|
| `SPECLEG_2` (budget special process) | +215 / −44 | +43 / −16 (**+27**) | none | **none** |
| `SPECLEG_1` (organic-law process) | +85 / −34 | +35 / −9 (**+26**) | none | **none** |
| `SPECLEG_3` (tax special process) | +173 / −85 | +32 / −20 (**+12**) | **Netherlands** | **Netherlands** |
| `BANK` (central-bank clause) | +106 / −20 | +60 / −8 (**+52**) | none | **none** |
| `TAXES` (duty to pay taxes) | +136 / −47 | +40 / −12 (**+28**) | none | **none** |
| `ECONPLAN` (national economic plans) | +89 / −40 | +24 / −32 (**−8**) | none | **none** |
| `EXINST` (additional indep. agency) | +210 / −64 | +55 / −12 (**+43**) | none | **none** |
| `INTEXEC` (interpellation/report) | +182 / −42 | +47 / −14 (**+33**) | none | **none** |
| `INVEXE` (investigate executive) | +112 / −6 | +28 / −3 (**+25**) | **Netherlands** | **Netherlands** |

### 3a. The spreading clauses — fast-rising, zero genuine peer repeals

- **`BANK` (central-bank clause): net +52 post-1990 (+60 / −8), zero within-system peer
  removals.** The fastest-rising clause in the topic, driven by the ECB-accession wave —
  every post-1990 EU adopter added it at founding or by amendment, and **no peer has ever
  removed a central-bank clause from a living text**. So although `BANK`=1 is only a 50%-EUw
  *level* (§2b), where it is adopted it is rock-solid. Strong durability backing for
  Article 81's *existence*.
- **`SPECLEG_2` (special budget process): net +27 post-1990, zero genuine peer repeals.**
  The −16 post-1990 removals are checkbox recoding (a system shifting how it flags the budget
  bill across a replacement), not living-text repeals — none survives the genuine-repeal
  test. The budget-as-special-process design is durable and near-universal (92% EUw).
- **`SPECLEG_1` (organic-law process): net +26, zero peer removals.** The organic/cardinal
  special-Act device is durable where adopted — backing for the "cardinal Act" referrals in
  Articles 79–80 (cross-ref Art 42a).
- **`TAXES` (duty to pay taxes): net +28, zero peer removals.** Durable where adopted,
  though a low *level* (25% EUw); note this is the narrow duty form, not Article 78's
  legality/ability principle (caveat in §2d).
- **`EXINST` / `INTEXEC` / `INVEXE`: net +43 / +33 / +25, all with zero genuine peer
  repeals** (the two single Netherlands flags on `SPECLEG_3` and `INVEXE` are discussed in
  3c). Independent-agency and oversight provisions are proliferating across the pool.

### 3b. The one *fading* clause — and why SKELETON's omission is vindicated

- **`ECONPLAN` (national economic plans) is the only net-negative cell in the topic: −8
  post-1990 (+24 / −32).** National-economic-plan clauses are being *dropped* on net since
  1990 — the post-communist transition removed planned-economy language across the former
  Eastern bloc (the removals are across-system, communist-text → post-communist-text, so
  none registers as a within-current-system repeal). This is the textbook "Adopted and
  repealed / problematic" bucket of `PLAN.md` §3b. **SKELETON contains no economic-plan
  clause and Hungary codes `ECONPLAN`=2; the data positively vindicates that omission** —
  surfaced here under the hostile-witness rule as a case where the SKELETON choice is *for*
  omitting, and the evidence agrees.

### 3c. The checkbox/single-system flags — not flip-flops

- **`SPECLEG_3` (tax-bill special process): net +12, but one genuine current peer repeal —
  the Netherlands.** In its consolidation the Netherlands stopped coding tax bills as a
  *separate* special process. One EU system, far below the ≥3-system contentious-flip-flop
  bar, and a checkbox/procedural recoding rather than a substantive repudiation. Hungary
  already codes `SPECLEG_3`=0, so this does not touch any SKELETON choice.
- **`INVEXE` (investigate the executive): net +25, one genuine peer repeal — the
  Netherlands** (again a single system, well below the bar). Bears only on the
  cross-topic oversight limb, not on an in-scope fiscal article.
- **`SPECLEG_2` −16 post-1990** dissolves to **zero** genuine repeals on inspection — pure
  checkbox recoding (§3a), the same artefact as `AMNDAPCT` (topic 11) and `TREATAP_4`
  (topic 12).

**No in-scope variable is a ≥3-system contentious flip-flop.** The only genuine current
peer repeals anywhere in the topic are two single-system Netherlands checkbox recodings
(`SPECLEG_3`, `INVEXE`), neither touching a fiscal SKELETON choice. The one substantively
net-negative provision (`ECONPLAN`) is one SKELETON deliberately omits.

### 3d. The Hungarian trajectory

Across `systid` breaks (419 Horthy 1920 → 420 republic 1946 → 421 communist 1949 → **998
Fundamental Law 2011**):

- **`BANK`: 2 → 1 (1949) → 1 (2011), stable.** The central-bank clause entered with the
  1949 text and persists; Hungary is a settled `BANK`=1 adopter.
- **`BANKGOAL`: 99 → 98 (1949) → 90 (2011).** The 2011 Fundamental Law explicitly *left the
  central-bank mandate to law* (`BANKGOAL`=90) — exactly the formulation SKELETON Article 81
  keeps ("mandate … set out in law").
- **`SPECLEG_2`: 1 (1919) → 0 (1920) → 1 (1949) → 1 (2011), stable since 1949.** A special
  budget process has been continuous for 75 years.
- **`SPECLEG_1`: 0 → 1 (2011).** The organic/cardinal special-Act process is coded only from
  the 2011 text — the coded trace of Hungary's cardinal-law turn (cross-ref Art 42a, the
  closed-list reform).
- **`TAXES`: 2 (1919) → 1 (1949) → 96 (2011).** The 2011 text recoded the tax duty to
  "other" — the "contribute according to capacity" framing — which is the ability-to-pay
  formulation SKELETON Article 78 carries ("every person contributes according to ability").
- **`ECONPLAN`: 2 throughout.** Hungary never coded a national-economic-plan clause, even
  under the 1949 communist text — consistent with omitting one now.

**Summary.** Every provision SKELETON *relies on* — a special budget process, an
organic-law process, a central-bank clause, and (in substance) an ability-to-pay tax
principle — is **durable where adopted, with zero EU within-system genuine repeals**. The
two single-system Netherlands flags are checkbox recoding. **No in-scope choice is a
≥3-system contentious flip-flop.** The one net-negative provision (`ECONPLAN`) is one
SKELETON correctly omits. **But the topic's substance — fiscal rules (Art 80), the audit
office's design (Art 82), the legality principle and sustainability (Art 78) — is uncoded,
so durability is silent there.**

---

## 4. SKELETON design check

Scope: the seven articles tagged `public-finances-and-fiscal-rules` — **43** (Part V), **73**
(Part X), **78, 79, 80, 81, 82** (Part XII). Verdict scale (per `_TEMPLATE.md` §5):
**Mainstream** ≥ 50% EUw + stable; **Defensible minority** 20–50% EUw + durable where
adopted + a topic-file/DECISIONS argument; **Outlier** < 20% EUw OR repealed in ≥ 3 systems.
Every testable cell points to a §2/§3 number; uncoded limbs are named explicitly. All seven
articles carry `hungarian_baseline: yes` except Articles 73 and 80 (`partial`).

### Article 43 — Adoption of the state budget (Part V)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| The budget is adopted **annually, on Government proposal**, by the National Assembly | special-budget-process `SPECLEG_2`=1 **92% EUw**; any-fiscal **97% EUw**; `HU`=1 | net +27, zero genuine repeals (3a) | **Mainstream.** The budget-as-special-process frame is near-universal (only HR, IE diverge). The **Government-initiative monopoly** itself (first-pass §3.2(a), universal in the verbatim pool) is uncoded — `SPECLEG_2` sees only that the process is special. |
| If not adopted by the financial year, **expenditures continue under the previous budget, scaled monthly** | **uncoded** — no budget-fallback variable | — | **Not testable; first-pass governs.** This is the **Estonia Art 118 "one-twelfth per month"** continuing-appropriation model, which first-pass §3.2(c) and §7(K) single out as the cleanest design — preferred over the Polish Art 225 dissolution trigger. Durable in kind (multiple stable implementations: ES rollover, EE 1/12, DE, IS). |

### Article 73 — Local finances and supervision (Part X)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Local governments dispose of own revenues **plus transfers sufficient to perform their tasks**; supervision limited to legality | **uncoded in the fiscal module** — no local-finance variable (REGION/REGIONS geographic; TRANSFER = property) | — | **Not testable here; see `local-government-pass2.md` (topic 08).** The financial-adequacy limb is the **Poland Art 167** "funds adequate for assigned tasks" model (first-pass §3.7, §7(H)); a deliberate hedge against post-2010 task-reassignment-without-funding. CCP's fiscal module is silent; topic 08 carries the local-government cells. |

### Article 78 — Principles of public finance (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Public finance rests on **legality, equity, transparency, sustainability** | legality/equity **uncoded** (first-pass §3.1 "universal"); sustainability **uncoded** (= the fiscal-rule gap, caveat 1) | — | **Not testable; first-pass governs.** Legality of taxation is universal in the verbatim pool; transparency/sustainability are the modern principles CCP does not code. |
| **Taxation set by law; everyone contributes according to ability** | proxy `TAXES`=1 **25% EUw** (narrow duty form only); `HU`=96 (ability-to-pay wording) | net +28, zero peer repeals (3a) | **Mainstream in substance / Defensible minority on the coded proxy.** The ability-to-pay principle is the **IT 53 / ES 31** model (first-pass §3.1); CCP codes only the *duty* form (25% EUw, durable). Hungary's `TAXES`=96 *is* the ability-to-pay framing, not an absence. Not an outlier. |
| (No national economic plan) | `ECONPLAN`=1 only **12% EUw**, **net −8 post-1990** (3b); `HU`=2 | fading (3b) | **Correctly omitted.** SKELETON has no economic-plan clause; the data shows such clauses are a fading post-communist relic — the omission is positively vindicated. |

### Article 79 — The state budget (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Government **prepares the draft budget and final accounts**; adoption per Art 43 | `SPECLEG_2`=1 **92% EUw**; `HU`=1 | net +27, zero genuine repeals (3a) | **Mainstream.** Same backbone as Art 43. |
| **Detailed rules in a cardinal Act** | organic-law process `SPECLEG_1`=1 **29% EUw**; `HU`=1 | net +26, zero peer removals (3a) | **Defensible minority — durable.** The FR/ES/PT organic-law device (29% EUw), durable where adopted; consistent with DECISIONS 2026-05-28 Art 42a closed-list (budget is *not* on the cardinal list, so "cardinal Act" here = the detailed budget-procedure Act, a drafting point for the human to reconcile — see §6). |

### Article 80 — Public debt (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Public debt kept **sustainable and consistent with EU-law obligations** | **uncoded — no fiscal-rule variable** (caveat 1) | — | **Not testable; first-pass + DECISIONS govern.** First-pass §3.3/§7(B) is decisive: prefer the **Swiss Art 126 / German Art 115 structural-deficit *flow* rule** to the Hungarian 50%/Polish 60% *stock* ceiling (Hungary's stock ceiling has been in continuous escape-mode since 2011). The EU-law reference is the **Spain Art 135** template. |
| **Exceptions for extraordinary circumstances** in a cardinal Act, by qualified majority | **uncoded** (escape-clause + supermajority not coded) | — | **Not testable; first-pass governs.** The escape-clause-plus-qualified-majority design is the post-2009 cluster norm (DE absolute majority + amortisation; IT two-thirds). |
| **Numeric rule deferred to cardinal Act** (no figure in the text) | **uncoded** | — | **Consistent with DECISIONS** "Reserved for later sessions" ("Concrete numeric debt rule … defer to cardinal Act per Art. 80"). The deliberate omission of a constitutional *number* tracks first-pass §7(B): a hard stock figure "is doomed to be repeatedly suspended". |

> **Article 80 is the single most CCP-invisible article in the entire SKELETON for this
> topic.** Not one of its design choices has a variable. The reader must weigh it on the
> first-pass file and DECISIONS alone; §2/§3 contribute nothing.

### Article 81 — The National Bank of Hungary (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary has a **central bank** | `BANK`=1 **50% EUw** (13/26); `HU`=1 | **net +52, zero peer removals** (3a) | **Mainstream (on the 50% line) and the topic's most durable clause.** Exactly half the EU constitutionalizes the central bank; the other half (incl. AT, FR, IT, ES, NL) leave it to statute. Where adopted it is never removed. Backed by primary source **DE 88**. |
| **Independent**, mandate **set out in law per EU law** | independence **uncoded**; goal-to-law `BANKGOAL`=90 is HU's code; explicit goal only **11% EUw** | goal cells tiny-n, no flip-flop | **Mainstream/uncoded mix.** Leaving the mandate to law is the **modal** EU approach (10/13 `BANK`=1 systems specify no constitutional goal; even DE codes `BANKGOAL`=98). *Hostile-witness:* first-pass §7(D) recommends an **explicit price-stability mandate** (CZ/PL, only 8% EUw) — SKELETON's "mandate in law" follows the majority, not that recommendation (§5). The **2011 Budget-Council binding veto** (first-pass §3.6 outlier) is **dropped** from SKELETON — sound, though CCP cannot corroborate (caveat 4). |

### Article 82 — The State Audit Office (Part XII)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Hungary has a **supreme audit office** answering to the National Assembly | only catch-all `EXINST`=1 **63% EUw** (does not isolate the SAI; audit body in **0/26** `EXINST1` texts); `HU`=1 | `EXINST` net +43, no peer removals | **Existence not cleanly testable; first-pass governs.** First-pass §3.5: *every* peer constitution has an SAI — so existence is in fact universal, just uncoded by CCP. |
| President elected by **two-thirds**, **non-renewable 12-year** term | **uncoded** (no SAI-term variable) | — | **Not testable; DECISIONS + first-pass govern.** The two-thirds election is DECISIONS 2026-05-18 ("two-thirds for key offices … non-renewable"). *Hostile-witness:* first-pass §7(E) argues the **12-year term is longer than any peer and disproportionate**, recommending **9 years (Romania Art 140)** plus a **judicial-independence analogue (Germany Art 114)**; SKELETON keeps 12, now justified by **Austria Art 122** (`primary_sources`). The reader should weigh the first-pass's shorter-term recommendation against the Austrian precedent (§5, §6). |

**Overall.** **No in-scope SKELETON choice is an Outlier on the evidence, and there is no
contentious flip-flop.** The two coded backbones — the **special budget process** (Art 43/79,
92–97% EUw) and the **central-bank clause** (Art 81, 50% EUw but net +52 and never removed) —
are **Mainstream and durable**. The **organic-law/cardinal-Act device** (Art 79/80, 29% EUw)
is a **durable Defensible minority**. The **ability-to-pay tax principle** (Art 78) is
Mainstream in substance though CCP proxies it only at 25% EUw, and Hungary's `TAXES`=96 *is*
that principle, not an absence. **SKELETON's omission of an economic-plan clause is positively
vindicated** (`ECONPLAN` net −8). But **the substance of the topic — Article 80 in full, the
design of Article 82, and the legality/sustainability principles of Article 78 — is
CCP-invisible** (caveats 1, 3); for those, `research/topics/public-finances-and-fiscal-rules.md`
and DECISIONS are the governing evidence, and the decision-relevant facts are the parts CCP
cannot see.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article covers**.
Running the in-force EU pool against Articles 43, 73, 78–82:

**Patterns ≥ 66% EUw that ARE already covered (no action):** a special budget process
(`SPECLEG_2` 92% EUw → Art 43/79); the any-fiscal-special-process backbone (97% EUw);
parliamentary oversight/reporting (`INTEXEC` 80% EUw → the reporting limbs of Art 81/82,
plus the legislature/executive articles). **CCP surfaces no ≥ 66%-EUw coded pattern that
SKELETON omits** — the central-bank clause (50%), additional agencies (63%), tax-bill
process (43%), organic-law process (29%), tax duty (25%) and economic plans (12%) all sit
below the bar. **There is no prevalence-driven must-add.**

**Below the bar / uncoded, but surfaced for the human reader (hostile-witness):**

1. **The funding-identification rule and expenditure-amendment discipline — uncoded, but
   first-pass-recommended.** First-pass §3.10 and §7(G) recommend the **Italy Art 81 /
   Croatia / Romania 138(5) / Latvia** rule ("any law with new expenditure shall identify
   its cover") and the **France Art 40** rule (no amendment increasing expenditure /
   reducing revenue without compensation). Both are durable in the verbatim pool and absent
   from the current Hungarian text. **CCP codes neither.** **Abuse-resistance (PLAN §7):
   favourable** — both are anti-populist fiscal-discipline devices that bind majorities, not
   minorities. **Recommendation: *defer to human* —** whether to add a funding-identification
   sentence to Article 78 or 79. Not prevalence-driven (uncoded), but low-risk and
   first-pass-endorsed.

2. **Central-bank explicit price-stability mandate (`BANKGOAL`=1, 8% EUw; `HU`=90).**
   First-pass §7(D) recommends an explicit price-stability mandate (CZ/PL model); SKELETON
   Article 81 leaves the mandate to law, the modal EU choice (even Germany codes
   `BANKGOAL`=98). A 8%-EUw minority. **Recommendation: *defer to human*** — keep the
   mandate in law (majority practice, EU-flexible) or constitutionalize price stability
   (first-pass preference). Either is defensible; neither is prevalence-driven.

3. **State Audit Office term length (uncoded; first-pass contests the 12-year choice).**
   SKELETON Article 82 keeps the 12-year non-renewable term (now sourced to Austria Art 122);
   first-pass §7(E) recommends **9 years (Romania)** plus a **judicial-independence analogue
   (Germany Art 114)** as a stronger, more proportionate design. CCP cannot adjudicate
   (caveat 3). **Recommendation: *defer to human*** — 12 years (Austrian precedent, current
   draft) vs 9 years + judicial-independence clause (first-pass recommendation). A genuine
   open design question, surfaced not decided.

4. **A constitutional fiscal council, advisory not vetoing (uncoded).** First-pass §3.6/§7(C)
   recommends an **advisory** fiscal council (Spain AIReF / Germany Stability Council Art
   109a model) with standing to apply to the Constitutional Court, explicitly **not** the
   2011 binding veto. SKELETON currently has **no fiscal-council article** (the veto having
   been dropped). Whether to add an advisory body is a live question; CCP cannot help
   (caveat 4), and most EU peers anchor it at statute, not in the constitution.
   **Recommendation: *defer to human*** — add a short advisory-fiscal-council clause, or
   leave it to the cardinal/ordinary Act per Article 80.

**What SKELETON already does well and should not lose:** the **special budget process**
backbone (Art 43/79, the topic's strongest coded result), the **central-bank clause**
(durable where adopted), the **ability-to-pay tax principle** (Art 78), the **deliberate
deferral of a numeric debt figure to a cardinal Act** (Art 80, tracking first-pass §7(B)
against the doomed hard stock ceiling), the **omission of an economic-plan clause**
(vindicated by `ECONPLAN` net −8), and the **dropping of the 2011 Budget-Council binding
veto** (first-pass §5 outlier). The provisions CCP *cannot* see — the fiscal rule, the audit
office's design, the legality/sustainability principles — are exactly where the first-pass
file and DECISIONS must carry the weight.

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or CROSS-REFS
(per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 80 — record the total CCP blind spot on fiscal rules.** Note that CCP v5 has
  **no variable for any fiscal rule** (balanced budget, deficit cap, debt ceiling, escape
  clause — caveat 1); Article 80 is untestable on prevalence, and its design rests entirely
  on first-pass §3.3/§7(B) (prefer the Swiss/German structural-deficit *flow* rule and the
  Spain-135 EU-law reference over a hard stock figure) and the existing "Reserved for later
  sessions" decision to defer the numeric rule to a cardinal Act. So a future reader does
  not mistake CCP silence for weak support.
- **Article 82 — record both the CCP invisibility and the open term-length question.** Note
  that CCP has **no supreme-audit-institution variable** (only the catch-all `EXINST`=1 63%
  EUw, with an audit body in 0/26 `EXINST1` texts — caveat 3), that *every* peer in fact has
  an SAI (first-pass §3.5), and that the **12-year term is a live design choice**: SKELETON
  keeps it on Austria Art 122 precedent, while first-pass §7(E) recommends 9 years (Romania)
  plus a German-Art-114 judicial-independence analogue.
- **Article 81 — record the mandate-in-law choice and the dropped veto.** Note that leaving
  the central-bank mandate to law (`BANKGOAL`=90, HU's code) is the **modal** EU approach
  (explicit constitutional goal only 11% EUw; even DE codes 98), that the central-bank clause
  is the topic's most durable provision (`BANK` net +52, zero peer removals), and that
  SKELETON has **dropped the 2011 Art 44 Budget-Council binding veto** (first-pass §5 outlier;
  CCP cannot corroborate, caveat 4).
- **Article 78 — record that the tax-duty cell understates the article.** Note that `TAXES`=1
  is only 25% EUw and codes the *duty* form, **not** the legality-of-taxation principle
  (first-pass §3.1 "universal") or the ability-to-pay principle that Article 78 actually
  states; Hungary's `TAXES`=96 *is* the ability-to-pay framing, not an absence. And that
  `ECONPLAN` (net −8 post-1990) confirms the economic-plan omission is correct.

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for the substance of Articles
  43, 73, 78, 79, 80, 81 or 82. Every coded choice is Mainstream or a durable Defensible
  minority; nothing is an Outlier or a flip-flop, and the one fading provision (`ECONPLAN`)
  is already omitted.
- **Four genuine open questions for the human reader, none prevalence-driven** (all from §5):
  (i) add a **funding-identification rule** (Italy 81) to Article 78/79; (ii) **explicit
  price-stability mandate** (Art 81) vs mandate-in-law; (iii) **State Audit Office term** —
  12 years (Austria, current) vs 9 years + judicial-independence clause (first-pass §7(E));
  (iv) whether to add a short **advisory fiscal-council** clause (first-pass §7(C)).
- **Drafting reconciliation note (not a substantive edit):** Articles 79 and 80 refer detail
  to "a cardinal Act", but the DECISIONS 2026-05-28 Art 42a **closed list of cardinal Acts**
  does **not** include public finance / the budget. The drafter should reconcile whether
  "cardinal Act" in Articles 79–80 means a true two-thirds cardinal Act (requiring an Art 42a
  list entry) or an ordinary detailed Act — a consistency item for the
  cross-reference/consistency workflow, surfaced only.
- **Cross-reference note:** Article 43 `cross_refs_out: [79]` / Article 79 `cross_refs_in:
  [43, 78]`, and Articles 80/81/82 `cross_refs_in: [78]` with Article 78 `cross_refs_out:
  [79, 80, 81, 82]`, are internally consistent with the §4 dependency chain. A job for the
  cross-reference-audit workflow.

**No contentious flip-flop exists** in the in-scope variables: the only genuine current peer
repeals are two single-system Netherlands checkbox recodings (`SPECLEG_3`, `INVEXE`, §3c),
neither touching a fiscal SKELETON choice, and the one net-negative provision (`ECONPLAN`) is
one SKELETON omits.

---

*Pass-2 session 13. The coded surface is strong on the topic's **frame** — that the budget
is a special legislative process (92% EUw, the topic's most robust result), that a
central-bank clause exists and, where adopted, is the most durable provision in the pool
(`BANK` net +52, zero peer removals), and that the ability-to-pay tax principle and
parliamentary oversight are in place. On the hostile-witness ledger the data is, unusually,
**confirmatory**: SKELETON's omission of an economic-plan clause is positively vindicated
(`ECONPLAN` net −8), and there is no flip-flop. But CCP v5 is **structurally blind to the
substance of this topic**: there is no fiscal-rule variable of any kind, no supreme-audit
variable, and no fiscal-council variable — so **Article 80 (Public debt) in full, the design
of Article 82 (State Audit Office), and the legality/sustainability principles of Article 78
are testable only at, or below, the level of "a related clause exists".** For those — and
they are the heart of the first-pass file's recommendations (the flow-not-stock debt rule, the
shorter audit term, the advisory-not-vetoing fiscal council) — the weight of evidence remains
in `research/topics/public-finances-and-fiscal-rules.md` and DECISIONS.*

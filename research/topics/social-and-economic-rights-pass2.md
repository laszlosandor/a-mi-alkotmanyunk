# Topic 03 — Social and Economic Rights (pass 2)

*Quantitative complement to `research/topics/social-and-economic-rights.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** that retain `c_inforce == 1`
at a terminal `year < 1990` (Austria-Hungary 1918, Weimar Germany 1945, the
pre-1871 German principalities, Great Colombia 1830, Republic of Vietnam 1975,
etc.). Dropping those 15 leaves **N = 200 in-force constitutions** — the same
denominator the topic-01 pass-2 file uses.

Three pools are tracked, derived from `research/country-weights.md`: **EU** (the
26 members = top-26 by composite score), **nonEU** (the 20 non-EU democracies in
ranks 27–50), **cand** (4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

Most variables here are `1 = Yes / 2 = No` with `90 = left to ordinary law`,
`96 = other`, `97 = unable to determine`, `98 = not specified`; richer schemes
are noted per variable. Rates count only the substantive "adopted" value(s);
`90/96/97/98/NA` fall into the denominator but not the numerator.

**The coding caveat that dominates this topic.** CCP codes most of these
variables in the *subjective-right* register ("does the constitution provide a
**right** to X?"). Where a constitution frames the same content as a **state
duty or objective** — the Nordic and German register, and much of Hungary's own
2011 text — CCP records `96 = other`, not `1`. So the subjective-right rates
below **systematically understate** how many constitutions address each topic,
and they cannot distinguish "silent" from "framed as a programmatic duty." This
matters acutely for health, social security, family, child protection, housing,
and natural resources, where Hungary itself is coded `96`. Verdicts in §4 read
the rates together with this caveat; they never rest on a bare number.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). Sections used: **Rights
→ Economic Rights** (133–140), **Rights → Social and Family** (140–142), **Rights
→ Civil and Political** (143, for forced labour), **Special Issue Domains →
Environment** (149–151), **Special Issue Domains → Education** (155–156).

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[PROPRGHT]` | v587 | Economic Rights (138) | 1 Yes / 2 No / 90 left to law | 18 |
| `[EXPROP]` | v569 | Economic Rights (133) | 1 Yes / 2 No | 18 |
| `[EXPRCOMP]` | v570 | Economic Rights (133) | 1 fair/just / 2 full / 3 appropriate / 4 adequate / 90 (cond. EXPROP=1) | 18 |
| `[EXPLIM_4]` | v572 | Economic Rights (134) | checkbox: expropriation only via legal process/court | 18 |
| `[INHERIT]` | v581 | Economic Rights (137) | 1 Yes / 2 No | 18 |
| `[TESTATE]` | v580 | Economic Rights (137) | 1 Yes / 2 No | 18 |
| `[TRANSFER]` | v579 | Economic Rights (136) | 1 Yes / 2 No | 18 |
| `[OCCUPATE]` | v590 | Economic Rights (139) | 1 Yes / 2 No | 19, 27 |
| `[BUSINES]` | v583 | Economic Rights (137) | 1 Yes / 2 No | 19 |
| `[FREECOMP]` | v588 | Economic Rights (139) | 1 Yes / 2 No | 19 |
| `[SLAVE]` | v605 | Civil and Political (143) | 1 univ. prohibited / 2 except war / 3 other exceptions / 4 allowed | 19 |
| `[REMUNER]` | v574 | Economic Rights (135) | 1 Yes / 2 No | 27 |
| `[JOINTRDE]` | v575 | Economic Rights (135) | 1 Yes / 2 No / 90 | 27 |
| `[STRIKE]` | v576 | Economic Rights (136) | 1 Yes / 2 Yes-with-limitations / 3 No / 90 | 27 |
| `[LEISURE]` | v577 | Economic Rights (136) | 1 Yes / 2 No | 27 |
| `[SAFEWORK]` | v591 | Economic Rights (139) | 1 right / 2 No / 3 state duty / 90 | 27 |
| `[CHILDWRK]` | v592 | Economic Rights (140) | 1 Yes (limits) / 2 No / 90 | 27, 30 |
| `[SOCECON]` | v573 | Economic Rights (135) | 1 Yes / 2 No (uses the term "socio-economic rights") | 27 |
| `[SOCSEC]` | v585 | Economic Rights (138) | 1 Yes / 2 No (security of *society*, not a pension scheme) | 28 |
| `[STANDLIV]` | v578 | Economic Rights (136) | 1 Yes / 2 No (adequate standard of living) | 28 |
| `[FINSUP_1/2/3/4]` | v586 | Economic Rights (138) | checkboxes: elderly / unemployed / disabled / children-orphans | 28, 31 |
| `[HEALTHR]` | v602 | Social and Family (142) | 1 Yes / 2 No (right to health care) | 26 |
| `[HEALTHF]` | v603 | Social and Family (142) | 1 Yes / 2 No (free of charge; cond. HEALTHR=1) | 26 |
| `[MARRIAGE]` | v594 | Social and Family (140) | 1 general right / 2 man-and-woman / 3 No / 90 | 29 |
| `[SAMESEXM]` | v595 | Social and Family (140) | 1 Yes / 2 No | 29 |
| `[FNDFAM]` | v596 | Social and Family (141) | 1 Yes / 2 No (right to found a family) | 29 |
| `[MATEQUAL]` | v598 | Social and Family (141) | 1 Yes / 2 No (matrimonial equality) | 29 |
| `[CIVMAR]` | v600 | Social and Family (141) | 1 Yes / 2 No (civil marriage) | 29 |
| `[CHILDPRO]` | v599 | Social and Family (141) | 1 Yes / 2 No (guarantees rights of children) | 30 |
| `[ENV]` | v626 | Environment (149) | 1 Yes / 2 No (protection/preservation) | 32 |
| `[ENVREF_1/2/3/4]` | v627 | Environment (149) | checkboxes: state duty / people duty / right to enjoy / general | 32 |
| `[ENVPART_11]` | v628 | Environment (150) | checkbox: biodiversity/ecosystem named | 32 |
| `[RESRCE]` | v629 | Environment (150) | 1 Yes / 2 No (ownership of natural resources) | 32 |
| `[EDUCATE]` | v659 | Education (155) | 1 Yes / 2 No (education provisions) | 25 |
| `[EDCOMP]` | v660 | Education (155) | 1 Yes / 2 No (compulsory) | 25 |
| `[EDFREE]` | v662 | Education (156) | 1 Yes / 2 No (free, some level) | 25 |
| `[EDFREEL]` | v663 | Education (156) | 1 primary / 2 secondary / 3 all levels (cond. EDFREE=1) | 25 |
| `[ACFREE]` | v664 | Education (156) | 1 Yes / 2 No (academic freedom) | 25 |
| `[ACHIGHED]` | v665 | Education (156) | 1 Yes / 2 Yes-qualified / 3 No (equal access to higher ed) | 25 |
| `[SCIFREE]` | v589 | Economic Rights (139) | 1 Yes / 2 No (benefits of scientific progress) | 25 |
| `[SHELTER]` | v593 | Economic Rights (140) | 1 Yes / 2 No (right to shelter/housing) | candidate |
| `[CONRIGHT]` | v584 | Economic Rights (138) | 1 Yes / 2 No (consumer protection) | candidate |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; revisited in §4/§6):

- **The "social-function" / "social-obligations" qualifier on property** (Art 18's
  second sentence; the modern consensus identified in first-pass §3a). CCP codes
  *whether* property and expropriation exist, not the Germany-Art-14(2) social-
  obligation clause. **Not testable.**
- **A "right to work" / "duty to promote full employment"** as distinct from
  freedom of occupation. `OCCUPATE` is the classical-liberal limb only; the
  state-employment-policy limb of Art 27 has **no variable.**
- **"Solidarity and personal contribution"** as social-security principles
  (Art 28) — not coded.
- **The marriage/family *definition* question** (Art 29; the central abuse-
  resistance item of first-pass §4e and PLAN §7). The CCP marriage variables
  measure the *right to marry* and its gendering *as a right*; a constitution
  that "protects the institution of marriage" (Germany Art 6, Poland Art 18,
  Hungary's own clause) is coded `96`, not `2`. **The design choice Art 29 turns
  on is essentially invisible to CCP** (see §2d and §4).
- **The "best interests of the child" standard** (Art 30) — `CHILDPRO` is the
  only proxy and codes the bare existence of children's rights.
- **The autonomy / social-participation / inclusion framing** for disability and
  the elderly (Art 31, the CRPD social-model register). CCP codes only *financial
  or general support* (`FINSUP_*`), not the inclusion framing.
- **"Cultural heritage" and the inter-generational ("future generations")
  formulation** (Art 32; first-pass §4g flagged Hungary's "common heritage" as a
  keeper). No heritage or future-generations variable exists.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the EU-26;
`nEU` (n = 20) and `cand` (n = 4) are raw. `HU` = Hungary's coded value (raw
code; `96` = "other", typically a state-duty framing — see §0).

### 2a. Property and expropriation (Article 18)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to own property (`PROPRGHT`=1) | 78% | 88% | **88%** | 70% | 100% | 1 |
| Government may expropriate (`EXPROP`=1) | 83% | 88% | **88%** | 85% | 100% | 1 |
| └ any compensation standard set (`EXPRCOMP`∈1–4) | 61% | 58% | **57%** | 60% | 75% | — |
| └ "fair/just" (`EXPRCOMP`=1) | 36% | 27% | **26%** | 35% | 0% | — |
| └ "full" (`EXPRCOMP`=2) | 12% | 19% | **19%** | 20% | 75% | — |
| └ "adequate" (`EXPRCOMP`=4) | 8% | 8% | **8%** | 5% | 0% | — |
| └ only via legal process / court (`EXPLIM_4`=1) | 38% | 46% | **45%** | 25% | 75% | 1 |
| Inheritance rights (`INHERIT`=1) | 28% | 42% | **42%** | 15% | 50% | 1 |
| Right of testate / bequest (`TESTATE`=1) | 8% | 8% | **8%** | 0% | 25% | 2 |
| Free transfer of property (`TRANSFER`=1) | 16% | 12% | **12%** | 5% | 25% | 2 |

EU states **not** explicitly coding a right to own property (`PROPRGHT`≠1):
Netherlands, France, Sweden (property handled via expropriation/other clauses).
Compensation wording: the EU norm is **"fair/just"** (7 states) over **"full"**
(5); "adequate" — the SKELETON's word — is used by only 2 EU states (§4 note).

### 2b. Occupation, enterprise, forced labour (Article 19)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to choose occupation (`OCCUPATE`=1) | 52% | 65% | **64%** | 60% | 100% | 1 |
| Right to conduct/establish a business (`BUSINES`=1) | 36% | 50% | **50%** | 35% | 75% | 1 |
| Free / competitive market (`FREECOMP`=1) | 20% | 35% | **34%** | 15% | 100% | 1 |
| Forced labour prohibited — any (`SLAVE`∈1–3) | 64% | 58% | **56%** | 55% | 100% | 2* |
| └ universally prohibited (`SLAVE`=1) | 32% | 27% | **25%** | 35% | 50% | — |

\* `HU SLAVE=2` = "prohibited except in case of war" — Hungary **does** prohibit
forced labour; it is an adopter under the "any" reading.

### 2c. Work, labour, social security (Articles 27, 28)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Trade-union freedom (`JOINTRDE`=1) | 70% | 77% | **77%** | 65% | 100% | 1 |
| Right to strike — any (`STRIKE`∈1,2) | 45% | 62% | **60%** | 40% | 100% | 1 |
| └ unconditional (`STRIKE`=1) | 36% | 58% | **56%** | 30% | 75% | 1 |
| └ with limitations (`STRIKE`=2) | 10% | 4% | **3%** | 10% | 25% | — |
| Just remuneration / fair pay (`REMUNER`=1) | 43% | 50% | **48%** | 30% | 75% | 2 |
| Right of rest and leisure (`LEISURE`=1) | 36% | 42% | **41%** | 20% | 75% | 1 |
| Safe working conditions — right or duty (`SAFEWORK`∈1,3) | 38% | 35% | **33%** | 30% | 75% | 1 |
| Limits on child employment (`CHILDWRK`=1) | 36% | 27% | **27%** | 40% | 100% | 1 |
| Uses the term "(socio-)economic rights" (`SOCECON`=1) | 28% | 38% | **38%** | 10% | 75% | 2 |
| Social security of *society* (`SOCSEC`=1) | 46% | 46% | **46%** | 50% | 50% | 1 |
| Financial support — disabled (`FINSUP_3`=1) | 62% | 62% | **61%** | 55% | 100% | 1 |
| Financial support — elderly (`FINSUP_1`=1) | 57% | 58% | **58%** | 55% | 50% | 1 |
| Financial support — children/orphans (`FINSUP_4`=1) | 54% | 54% | **53%** | 55% | 75% | 1 |
| Financial support — unemployed (`FINSUP_2`=1) | 33% | 50% | **50%** | 40% | 100% | 1 |
| Adequate standard of living (`STANDLIV`=1) | 20% | 31% | **30%** | 15% | 50% | 96 |

EU coding **no explicit right to strike** (`STRIKE`=3): Austria, Belgium,
Germany, Denmark, Finland, France, Ireland, Malta, Netherlands, Sweden — i.e.
the older / Nordic / German cluster (which relies on the social-state principle
and ordinary labour law). The post-1989 Central-European cluster codes strike
and unions explicitly.

### 2d. Family and marriage (Article 29) — **see the coding caveat**

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to marry — any framing (`MARRIAGE`∈1,2) | 18% | 19% | **19%** | 10% | 50% | 96 |
| └ general / gender-neutral (`MARRIAGE`=1) | 8% | 12% | **12%** | 10% | 0% | — |
| └ "man and woman" (`MARRIAGE`=2) | 10% | 8% | **7%** | 0% | 50% | — |
| Same-sex marriage right (`SAMESEXM`=1) | 0% | 4% | **5%** | 0% | 0% | 2 |
| Right to found a family (`FNDFAM`=1) | 29% | 27% | **27%** | 10% | 50% | 96 |
| Matrimonial equality (`MATEQUAL`=1) | 32% | 35% | **33%** | 25% | 75% | 96 |
| Civil-marriage provision (`CIVMAR`=1) | 8% | 19% | **18%** | 5% | 0% | 2 |

**Only two EU states code marriage as a "man and woman" right** (`MARRIAGE`=2):
Bulgaria, Spain — and Spain's text ("man and woman … with full legal equality")
coexists with statutory same-sex marriage, showing the variable tracks *wording*,
not legal reality. **Only Ireland** codes `SAMESEXM`=1. Crucially, the gendered
*definitions* that drive the Art 29 debate (Hungary, Poland, Croatia, Latvia,
Lithuania) are coded **`96`** — Hungary's own clause ("Hungary shall protect the
institution of marriage as the union of a man and a woman") is `MARRIAGE=96`,
*not* `=2`. The CCP marriage variables therefore **do not measure** the design
question Art 29 turns on (see §4, §6).

### 2e. Health, children, environment, education (Articles 26, 30, 32, 25)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to health care (`HEALTHR`=1) | 48% | 50% | **48%** | 20% | 100% | 1 |
| └ free of charge (`HEALTHF`=1) | 20% | 19% | **20%** | 10% | 25% | 2 |
| Guarantees rights of children (`CHILDPRO`=1) | 44% | 42% | **41%** | 40% | 75% | 96 |
| Environmental protection (`ENV`=1) | 74% | 88% | **88%** | 55% | 100% | 1 |
| └ duty of the State to protect (`ENVREF_1`=1) | 64% | 77% | **77%** | 55% | 100% | 1 |
| └ right of the people to enjoy (`ENVREF_3`=1) | 36% | 42% | **41%** | 35% | 100% | 1 |
| └ duty of the people to protect (`ENVREF_2`=1) | 38% | 42% | **41%** | 20% | 75% | 1 |
| └ biodiversity/ecosystem named (`ENVPART_11`=1) | 10% | 8% | **7%** | 20% | 0% | 1 |
| Ownership of natural resources (`RESRCE`=1) | 59% | 50% | **50%** | 45% | 100% | 96 |
| Education provisions (`EDUCATE`=1) | 86% | 96% | **96%** | 70% | 100% | 1 |
| Compulsory education (`EDCOMP`=1) | 58% | 77% | **77%** | 45% | 100% | 1 |
| Free education, some level (`EDFREE`=1) | 61% | 77% | **77%** | 55% | 100% | 1 |
| └ free to primary only (`EDFREEL`=1) | 20% | 42% | **43%** | 10% | 50% | — |
| └ free at all levels (`EDFREEL`=3) | 10% | 8% | **8%** | 10% | 25% | — |
| Academic freedom (`ACFREE`=1) | 40% | 65% | **64%** | 50% | 75% | 1 |
| Equal access to higher ed — qualified (`ACHIGHED`=2) | 18% | 27% | **27%** | 25% | 25% | 2 |
| Benefits of scientific progress (`SCIFREE`=1) | 10% | 8% | **8%** | 0% | 0% | 96 |

`HEALTHR`=1 is a strict reading: **13 EU states code the right** (BE, BG, CZ, EE,
ES, HR, IT, LT, PL, PT, RO, SI, SK) and **13 do not** (AT, DE, DK, FI, FR, GR, IE,
LU, LV, MT, NL, SE) — but several of the "no" group (Finland, Greece,
Netherlands, Germany) provide health protection as a **state objective** coded
`96`, so 48% EUw understates the substantive prevalence. `ENV`=1 is the broadest
non-property provision in the topic: only **Cyprus, Denmark, Ireland** lack it.

### 2f. Housing and consumer protection (candidate provisions; SKELETON omits)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to shelter or housing (`SHELTER`=1) | 28% | 19% | **19%** | 25% | 25% | 96 |
| Consumer rights / protection (`CONRIGHT`=1) | 24% | 19% | **19%** | 10% | 75% | — |

EU housing adopters (`SHELTER`=1, 5/26): Belgium, Spain, Finland, Portugal,
Sweden. EU consumer-protection adopters (`CONRIGHT`=1, 5/26): Bulgaria, Spain,
Lithuania, Poland, Portugal. `HU SHELTER=96`: "Hungary shall strive to provide
every person with decent housing" — Hungary already has a **housing state-aim**
at the Spanish pitch, coded `96`.

---

## 3. Provision durability (chronology evidence)

Method: for every `cowcode`, each variable's values were walked in `year` order
across all coded country-years (1789–2023); rows coded `90/96/97/98/NA` were
treated as "unknown" and skipped to avoid spurious flips; consecutive identical
states were collapsed; an **adopt→explicit-deny transition counts as a repeal**.
Transitions are tagged **(W)** when they occur inside the *same* `systid` as the
country's currently-in-force constitution — a genuine within-system amendment-out,
the strongest fragility signal. As topic-01 found, raw all-time repeal counts are
dominated by 19th-century Latin-American and interwar/communist regime
replacement; the decision-relevant slices are (a) within-current-system stability,
(b) modern (W) removals, and (d) what is spreading now.

### 3a. Stability within the currently-in-force constitution (adopters only)

Of the in-force constitutions that adopt a provision, how many ever changed it
across amendments of their *present* system:

| Provision | in-force adopters | changed within current system |
|---|---:|---:|
| Education provisions (`EDUCATE`) | 173 | 2 |
| Government may expropriate (`EXPROP`) | 166 | 2 |
| Right to own property (`PROPRGHT`) | 158 | 3 |
| Environmental protection (`ENV`) | 149 | 8 |
| Trade-union freedom (`JOINTRDE`) | 141 | 6 |
| Forced labour prohibited (`SLAVE`) | 127 | 2 |
| Disabled support (`FINSUP_3`) | 124 | 2 |
| Env. — state duty (`ENVREF_1`) | 128 | 4 |
| Elderly support (`FINSUP_1`) | 114 | 2 |
| Compulsory education (`EDCOMP`) | 117 | 6 |
| Free education (`EDFREE`) | 122 | 3 |
| Right to health care (`HEALTHR`) | 95 | 1 |
| Social security of society (`SOCSEC`) | 91 | 4 |
| Right to strike (`STRIKE`) | 90 | 2 |
| Academic freedom (`ACFREE`) | 81 | 4 |
| Children's rights (`CHILDPRO`) | 89 | 3 |
| Right to marry (`MARRIAGE`) | 36 | 0 |
| Adequate standard of living (`STANDLIV`) | 41 | 0 |
| Right to shelter/housing (`SHELTER`) | 57 | 2 |

Read-out: **expropriation, property, education, the forced-labour prohibition,
and the environment are durable** — once written, almost never amended out.
`EXPROP` and `SLAVE` are near-immovable (3 and 1 lifetime repeals respectively,
**zero** post-1990).

### 3b. Modern within-still-in-force-system removals (citable, hostile-witness)

Provisions a constitution **still in force today** deliberately deleted inside its
current system (post-1990). Peer- and EEA-relevant cases first:

- **`OCCUPATE` — Norway 2014 (W).** The 2014 rights-chapter revision recodes
  freedom of occupation from Yes to No (within the 1814 system). It coincided
  with a *net expansion* of the rights chapter, so this most likely reflects
  reframing/reclassification, not a withdrawal of occupational freedom — but it
  is a genuine within-system flip and is surfaced as such.
- **`RESRCE` — France 1995 (W), Netherlands 2002 (W).** Natural-resource-
  ownership coding dropped within both current systems.
- **`SOCSEC` — France 2000 (W).** Societal social-security reference dropped.
- **`FINSUP_2` (unemployed) — Romania 2003 (W)**, while `FINSUP_1` (elderly) was
  *re-added* in the same 2003 revision — two-way churn inside one system.
- **`CHILDPRO`, `ENVREF_3`, `EDUCATE`, `EDFREE`, `ACHIGHED` — Czech Republic 2002
  (W).** A single 2002 event flips five of our variables at once. This is almost
  certainly a **coding-scope artifact**: the Czech Charter of Fundamental Rights
  is formally separate from the Constitution, and CCP's treatment of the two
  documents shifts at 2002 (the topic-01 file noted the same Czech-2002 recode
  for `SOCIALSM`/`REGION`). Treat as low-signal.

Total-rewrite reframings (new `systid`, not (W), but worth naming):

- **`REMUNER`, `HEALTHR`, `EDCOMP` — Finland 1999.** The 1999 Constitution — the
  first-pass file's **#1 priority model** for social rights — recodes
  just-remuneration, the health right, *and* compulsory education from Yes (in
  the pre-1999 text) to No. Finland frames these as **state duties**, not
  subjective rights, which is exactly why it falls in the "no" column for health
  and remuneration in §2c/§2e. A pointed hostile-witness fact (see §6).
- **`REMUNER` — Hungary 2011.** The socialist 1949 text coded a just-remuneration
  right (`=1`); the 2011 Fundamental Law dropped it (`=2`). Hungary's current
  text has **no explicit just-remuneration right.**

Non-peer (W) removals, for completeness: Armenia 2005 (`INHERIT`), 2015
(`REMUNER`, `ENVREF_3`); Jamaica 2011 (`JOINTRDE`); Cape Verde 1992 (`SOCSEC`),
1995 (`ACHIGHED`); Panama 1993 (`SOCSEC`), 1994 (`ACHIGHED`); Trinidad and
Tobago 2006 (`FINSUP_4`); Laos 2003 (`HEALTHR`); Barbados 2005 (`ENV`);
Nicaragua 1995 (`ENVREF_3`); Thailand 2017, Vietnam 1992 (`SHELTER`).

### 3c. All-time repeal counts (context, not verdict)

No topic-03 provision is a **contentious flip-flop in the decision-relevant
sense** (≥3 within-current-system modern removals among peer democracies). The
highest within-system modern (W) count for any single variable is the Czech-2002
artifact cluster; among genuine peer cases the maximum is 1–2 per variable. The
large all-time repeal totals — `FINSUP_4` 46, `SOCSEC` 37, `RESRCE` 37, `REMUNER`
33, `JOINTRDE` 33, `OCCUPATE` 33 — are overwhelmingly 19th-century and
post-communist *regime replacements*, and the post-communist share reflects the
**shedding of socialist welfare wording**, not abandonment of the underlying
guarantees. Surfaced here so the reader can weigh it; not treated as a flip-flop
bar under STYLE.

### 3d. What is spreading (post-1990 net additions)

| Provision | countries adding post-1990 |
|---|---:|
| Environmental protection (`ENV`) | **+63** |
| Children/orphan support (`FINSUP_4`) | +53 |
| Children's rights (`CHILDPRO`) | +45 |
| Limits on child employment (`CHILDWRK`) | +44 |
| Disabled support (`FINSUP_3`) | +43 |
| Right to strike (`STRIKE`) | +39 |
| Just remuneration (`REMUNER`) | +39 |
| Trade unions (`JOINTRDE`) | +38 |
| Right to health care (`HEALTHR`) | +38 |
| Elderly support (`FINSUP_1`) | +38 |
| Free education (`EDFREE`) | +35 |
| Academic freedom (`ACFREE`) | +35 |
| Right to establish a business (`BUSINES`) | +35 |
| Consumer protection (`CONRIGHT`) | +34 |
| Environment — right to enjoy (`ENVREF_3`) | +34 |
| Right to shelter/housing (`SHELTER`) | +29 |

`ENV` is **the single fastest-spreading provision in the entire topic** (+63
countries since 1990) and one of the fastest in the whole dataset. Children's,
disability, and labour provisions are all on strong upward trajectories.
`EXPROP` (+2) and `SLAVE` (+2) appear flat only because they are already
near-universal (166 and 127 adopters).

---

## 4. SKELETON design check

Scope: the ten articles tagged `social-and-economic-rights` — **18, 19** (Part II,
shared with topic 02) and **25, 26, 27, 28, 29, 30, 31, 32** (Part III). Verdict
scale (per `_TEMPLATE.md` §5): **Mainstream** ≥50% EUw + stable; **Defensible
minority** 20–50% EUw + durable where adopted; **Outlier** <20% EUw OR repealed
in ≥3 peer systems. Every cell points to a §2/§3 number.

### Article 18 — Right to property

| Design choice (SKELETON summary) | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| "The right to property is guaranteed" | `PROPRGHT` 88% EUw (2a) | 158 adopters / 3 changed; rock-stable (3a) | **Mainstream** |
| "Property entails social obligations" | **no CCP code** (§1 gap) | — | **Not testable** — but first-pass §3a documents the social-function clause as the durable EU consensus (DE 14(2), IT 42, ES 33, PT 62). Use that, not CCP. |
| Expropriation only in the public interest, on the basis of law, with compensation | `EXPROP` 88% EUw; any-compensation 57% EUw; legal-process limit (`EXPLIM_4`) 45% EUw (2a) | `EXPROP` near-immovable — 3 lifetime repeals, **0 post-1990** (3a) | **Mainstream** |
| Compensation that is "prompt and **adequate**" | "adequate" (`EXPRCOMP`=4) only 8% EUw; EU norm is "fair/just" 26% then "full" 19% (2a) | stable | **Mainstream framework, minority wording.** *Surface:* "adequate" is the least-used of the coded standards; "fair/just" (or "full", per first-pass §3a on FI §15/GR Art 17) is the EU-modal word. A drafting-register point, not a substantive outlier. |
| Right of inheritance guaranteed | `INHERIT` 42% EUw (2a) | 55 adopters / 1 changed; durable where adopted (3a) | **Defensible minority** — under half of EU constitutions state inheritance *explicitly* (many fold it into the property guarantee), but it is durable and Hungary already codes it (`HU INHERIT=1`). |

### Article 19 — Freedom of occupation and enterprise

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Right to choose an occupation | `OCCUPATE` 64% EUw (2b) | 104 adopters / 5 changed; **Norway 2014 (W)** reframing (3b) | **Mainstream** (note the lone within-system peer flip in 3b). |
| Right to pursue economic activity freely | `BUSINES` 50% EUw; `FREECOMP` 34% EUw (2b) | spreading +35 (3d) | **Mainstream** on the enterprise reading (`BUSINES` 50%); **Defensible minority** if read as a free-market guarantee (`FREECOMP` 34%). "Subject to conditions set by law" matches the IT-Art-41 social-purpose qualifier (first-pass §3b). |
| Forced labour is prohibited | `SLAVE` any-prohibition 56% EUw (2b) | **rock-stable: 1 lifetime repeal, 0 post-1990** (3a) | **Mainstream** and among the most durable provisions in the topic. |

### Article 25 — Right to education

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Every person has the right to education | `EDUCATE` 96% EUw (2e) | 173 adopters / 2 changed — the single most stable provision (3a) | **Mainstream** (near-universal). |
| Primary education free and compulsory | `EDFREE` 77% EUw, `EDCOMP` 77% EUw (2e) | durable; +35/+31 spreading (3d) | **Mainstream.** Free-to-primary (`EDFREEL`=1, 43% EUw) is the modal scope; free-at-all-levels (8% EUw) is rare — SKELETON's "primary free" matches the EU mode. |
| Conditions for accessible secondary and higher education | `ACHIGHED` qualified 27% EUw (2e) | — | **Defensible minority.** Explicit "equal access to higher education" is a minority clause; SKELETON's softer "provide the conditions for accessible" formulation is *more* cautious than the coded right, so the verdict is conservative. |
| Academic freedom is guaranteed | `ACFREE` 64% EUw (2e) | 81 adopters / 4 changed; +35 spreading (3d) | **Mainstream** (17/26 EU; the post-war + post-1989 cluster). |

### Article 26 — Right to health protection

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Every person has the right to the protection of their health | `HEALTHR` 48% EUw — **understated**; 13 EU code the right, several more frame it as a `96` state duty (2e) | +38 spreading; only Laos 2003 (W) + Finland-1999 reframing (3b/3d) | **Mainstream (substantive) / Defensible minority (strict-right reading).** The state-organised-system framing of Art 26 is squarely within the IT-Art-32 / PT-Art-64 model the first-pass file recommends. |
| State organises a health-care system accessible to all | maps to the state-duty framings CCP codes `96` (§0) | — | **Not cleanly testable**, but the EU practice (first-pass §3d) is near-universal. SKELETON wisely promises **access**, not free care: `HEALTHF` (free of charge) is only 20% EUw (2e), and Hungary itself codes `HEALTHF=2`. |

### Article 27 — Right to work and fair working conditions

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| "Right to work" + State promotes full and productive employment | **no CCP variable** for a right-to-work / employment-policy duty (§1 gap) | — | **Not testable.** First-pass §3b/§4c: this is the state-objective limb (FR 1946, ES Art 40, PT Art 58); modern drafting keeps it at *objective* pitch. SKELETON's "shall promote" wording matches that. |
| Freely chosen occupation | `OCCUPATE` 64% EUw (2b) | see Art 19 | **Mainstream** (overlaps Art 19; cross-ref `cross_refs_out: [19]` is sound). |
| Fair and safe working conditions | `REMUNER` 48% EUw; `LEISURE` 41% EUw; `SAFEWORK` 33% EUw (2c) | spreading (3d); **Hungary 2011 dropped `REMUNER`**, Finland 1999 reframed it (3b) | **Defensible minority.** Each sub-element is a 33–48% EUw provision. *Hostile-witness:* Hungary's current text has no explicit just-remuneration right, and the strongest welfare states code these as duties — a register choice for the human (see §6). |
| Right to organise and bargain collectively | `JOINTRDE` 77% EUw (2c); collective bargaining not separately coded | 141 adopters / 6 changed; +38 (3a/3d) | **Mainstream** (trade-union freedom is one of the best-supported provisions). |
| Right to take industrial action under conditions set by law | `STRIKE` any 60% EUw (2c) | 90 adopters / 2 changed; +39 spreading (3a/3d) | **Mainstream.** "Under conditions set by law" matches the dominant qualified form; note 10 older/Nordic/German EU states code **no explicit** strike right (2c) and rely on labour law instead. |

### Article 28 — Right to social security

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A social-security system covering **old age** | `FINSUP_1` 58% EUw (2c) | +38 spreading (3d) | **Mainstream.** |
| … **disability** | `FINSUP_3` 61% EUw (2c) | 124 adopters / 2 changed; +43 (3a/3d) | **Mainstream** (best-supported contingency). |
| … **unemployment** | `FINSUP_2` 50% EUw (2c) | +26; Romania 2003 (W) dropped it (3b/3d) | **Mainstream / Defensible** (50% is the threshold; durable where adopted). |
| … **parenthood** (children/orphans) | `FINSUP_4` 53% EUw (2c) | **highest two-way churn**: 22 post-1990 repeals *and* +53 additions (3c/3d) | **Defensible minority.** Widely adopted but the churniest welfare clause; the churn is post-communist re-wording, not abandonment (3c). |
| … **sickness** | maps to health (Art 26) | — | covered by Art 26. |
| "Solidarity and personal contribution" principles | **no CCP code** (§1 gap) | — | **Not testable.** A modern German/Bismarckian framing; defensible on first-pass §3c grounds. |
| `SOCSEC` (societal social-security reference) | 46% EUw (2c) | 91 adopters / 4 changed; 19 post-1990 repeals (3c) | context only — this variable means "security of society", not a benefit system (codebook p.138); the `FINSUP_*` contingencies above are the better measure. |

### Article 29 — Protection of marriage, family, and parenthood

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Marriage and family enjoy the protection of the State | the **protection** framing is coded `96`, not captured by `MARRIAGE` (§2d, §0) | `MARRIAGE` as a right: 36 adopters / **0 changed**; 4 lifetime repeals (3a) | **Not cleanly testable.** Germany Art 6 / Poland Art 18 "protection" framing — which SKELETON follows — is invisible to the CCP marriage variables. |
| Detailed legal forms left to ordinary law (no constitutional definition) | gendered *definitions* are coded `96`, incl. Hungary's own (§2d) | "right to marry" is stable but rarely codified (3a) | **Empirically the safe side, but uncoded.** First-pass §4e and PLAN §7 (and DECISIONS 2026-05-18 "avoid contentious flip-flop … specific definitions of marriage") make the case; CCP can neither confirm nor refute it. *Surface:* the abuse-resistance-critical choice of Art 29 rests on the qualitative record, not on these numbers. |
| Parents' right and duty to raise children | `FNDFAM` 27% EUw, `MATEQUAL` 33% EUw (2d) | `FNDFAM` 60 adopters / 0 changed (3a) | **Defensible minority** where coded; durable. |

### Article 30 — Rights of the child

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Every child has the right to care and protection | `CHILDPRO` 41% EUw (2e) | 89 adopters / 3 changed (Czech 2002 artifact, 3b); **+45 spreading** (3d) | **Defensible minority, strongly rising.** Hungary codes its child clause `96` (state-protection framing). |
| Best interests of the child a primary consideration | **no CCP code** (§1 gap) | — | **Not testable.** Derives from CRC Art 3 (common-ancestor signal); first-pass priority source FI 6(3). |
| (Protection against child labour, cross-ref Art 27) | `CHILDWRK` 27% EUw (2c) | +44 spreading (3d) | **Defensible minority, rising.** |

### Article 31 — Rights of persons with disabilities and the elderly

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| State promotes the inclusion of persons with disabilities | support dimension: `FINSUP_3` 61% EUw (2c) | 124 adopters / 2 changed; +43 (3a/3d) | **Mainstream** on the *support* dimension. |
| … and of the elderly | `FINSUP_1` 58% EUw (2c) | +38 (3d) | **Mainstream** on the *support* dimension. |
| "Autonomy, social participation, inclusion … dignity" framing | **no CCP code** (§1 gap) | — | **Not testable.** The CRPD social-model register (ES Art 49, PT Art 71–72, the SKELETON's sources) is a modern refinement CCP measures only as financial support. The substance is mainstream; the framing is uncoded. |

### Article 32 — Environmental protection and sustainability

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| State protects the natural environment | `ENV` 88% EUw; state-duty `ENVREF_1` 77% EUw (2e) | 149 adopters; **+63, fastest-spreading in the topic** (3a/3d) | **Mainstream** — the strongest-supported, fastest-rising provision in topic 03. |
| Every person has the right to a healthy environment | `ENVREF_3` (right to enjoy) 41% EUw (2e) | +34 spreading (3d) | **Defensible minority** — the "right" limb is less common than the "duty" limb, but rising and durable. |
| … and shares responsibility for its protection | `ENVREF_2` (duty of people) 41% EUw (2e) | (3a) | **Defensible minority.** The tripartite state-duty + individual-right + individual-duty structure matches the modal `ENVREF` pattern. |
| Protects biodiversity | `ENVPART_11` only 7% EUw (2e) | — | **Minority wording** — most texts say "environment" generically; explicit "biodiversity" is rare but harmless and modern. |
| Protects cultural heritage; for present and future generations | **no CCP code** (§1 gap) | — | **Not testable.** First-pass §4g flags Hungary's "common heritage … for future generations" (Art P) as a keeper; uncodeable here. |

**Overall:** no in-scope SKELETON choice is an **Outlier**. Every *testable* choice
is Mainstream or Defensible-minority and durable; the environment clause is on the
strongest trajectory in the dataset. The most important finding is **negative**:
the choices that matter most for abuse-resistance (Art 29 marriage/family
neutrality; Art 18 social-function of property; Art 27 right-to-work pitch; Art 32
heritage/future-generations) are **not coded by CCP** and must continue to rest on
the first-pass qualitative record and PLAN §7.

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. The provisions clearing ≥66% EUw in topic 03 are:

| ≥66%-EU provision | EUw | Already in SKELETON? |
|---|---:|---|
| Education provisions (`EDUCATE`) | 96% | Yes — Article 25 |
| Right to own property (`PROPRGHT`) | 88% | Yes — Article 18 |
| Government may expropriate (`EXPROP`) | 88% | Yes — Article 18 |
| Environmental protection (`ENV`) | 88% | Yes — Article 32 |
| Compulsory education (`EDCOMP`) | 77% | Yes — Article 25 |
| Free education (`EDFREE`) | 77% | Yes — Article 25 |
| Environment — state duty (`ENVREF_1`) | 77% | Yes — Article 32 |
| Trade-union freedom (`JOINTRDE`) | 77% | Yes — Article 27 |

**No candidate addition is recommended for topic 03.** Every provision clearing
the ≥66%-EU threshold is already placed. The next tier (50–65%: `OCCUPATE`,
`ACFREE`, `STRIKE`, `FINSUP_3`, `FINSUP_1`, `EXPRCOMP`-any, `BUSINES`, `FINSUP_2`,
`RESRCE`, `HEALTHR`) is likewise covered by Articles 18, 19, 25, 26, 27, 28, 31, 32.

The two provisions the SKELETON deliberately omits — **housing** (`SHELTER` 19%
EUw) and **consumer protection** (`CONRIGHT` 19% EUw) — are **far below the 66%
bar**, so the data does **not** support adding either on prevalence grounds. Both
are nonetheless spreading (housing +29, consumer +34 since 1990) and both pass the
PLAN §7 abuse-resistance test (neither can be weaponised by a majority; a
housing *state-aim* is benign). They are already logged as open questions in
DECISIONS and HANDOFF, and Hungary already carries a housing state-aim (coded
`96`). **Recommendation: defer to human decision** — the existing open question
stands, and pass-2 adds only that, quantitatively, neither is a "must-add"
mainstream provision; both would be *minority* (≈19% EUw) inclusions justified by
trajectory and first-pass reasoning, not by prevalence.

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **The environment clause is the safest bet in the topic.** `ENV` is 88% EUw
   and the **single fastest-spreading provision** (+63 countries since 1990, §3d).
   The state-duty + individual-right + individual-responsibility structure of
   Art 32 matches the modal `ENVREF` pattern. This strengthens the 2026-05-18
   "social rights as obligations and individual rights" decision specifically for
   Art 32.
2. **The enumerated-contingency design of Art 28 is well-founded.** Disability
   (61% EUw), old age (58%), parenthood (53%), and unemployment (50%) all clear or
   reach the Mainstream threshold (§2c). Listing contingencies is the EU-modal
   approach; the open-ended `SOCSEC` reference is a weaker, lower-signal variable.
3. **Trade-union freedom and education are anchor-grade.** `JOINTRDE` 77% EUw and
   `EDUCATE` 96% EUw with near-zero within-system churn (§3a) — among the most
   durable provisions in the dataset.

### 6b. SKELETON items flagged for human review (not edits)

- **Article 18** — the compensation adjective. SKELETON says "prompt and
  **adequate**"; "adequate" is the least-used coded standard (8% EUw), while the
  EU mode is **"fair/just"** then "full" (§2a). Consider aligning the word with
  EU practice (and first-pass §3a, which records FI §15 / GR Art 17 "full"). A
  register point, not a substantive defect.
- **Article 27** — the labour register. *Hostile-witness:* (i) Hungary's 2011
  text **dropped** the explicit just-remuneration right that the 1949 text had
  (§3b); (ii) the strongest welfare states — Finland's 1999 Constitution above all
  — code health, remuneration, and even compulsory education as **state duties,
  not subjective rights** (§3b). This sits in mild tension with the 2026-05-18
  decision to state social rights as *individual rights and* state obligations.
  Not a defect — the Portuguese/Italian subjective register the SKELETON follows
  is also well-attested — but the human should weigh whether the strongest
  comparators argue for a duty-pitched limb for the harder-to-justiciate elements
  (full employment, fair pay).
- **Article 28** — `FINSUP_4` (parenthood/children support) is the **churniest**
  welfare clause (22 post-1990 repeals alongside +53 additions, §3c/§3d). The
  churn is post-communist re-wording, not abandonment, but it argues for keeping
  the contingency list at principle level and the benefit *details* in ordinary
  law (consistent with PLAN §7 and hungarian-baseline §6f on cardinal-law
  entrenchment of pensions/family policy).
- **Article 29** — the marriage/family clause. The abuse-resistance-critical
  choice (protect marriage/family **without** a constitutional definition, forms
  to ordinary law) is **not measurable** in CCP: gendered definitions, including
  Hungary's own, are coded `96`, and only 2 EU states code a "man-and-woman"
  *right* (§2d). The choice must continue to rest on first-pass §4e, PLAN §7, and
  the DECISIONS flip-flop principle — pass-2 can neither corroborate nor rebut it.

### 6c. Coding gaps recorded (untestable in CCP v5)

Surfaced, not resolved: the **social-obligation/social-function qualifier on
property** (Art 18); a **right to work / full-employment duty** (Art 27);
**"solidarity and personal contribution"** (Art 28); the **marriage/family
definition** question (Art 29); the **"best interests of the child"** standard
(Art 30); the **autonomy/inclusion** framing for disability and the elderly
(Art 31); and **cultural heritage** and the **future-generations** formulation
(Art 32). For all of these, the first-pass qualitative file is the governing
evidence.

### 6d. Open questions for the reconciliation pass

1. **Housing** (`SHELTER` 19% EUw, +29 since 1990): add a state-objective clause
   (Spanish Art 47 / Portuguese Art 65 pitch — and Hungary already codes a housing
   aim at `96`) or keep it out? Below the candidate-addition bar; a trajectory-and-
   first-pass call, not a prevalence one.
2. **Consumer protection** (`CONRIGHT` 19% EUw, +34 since 1990): add as a short
   state objective (ES Art 51 / PT Art 60) or rely on EU secondary law? Likewise
   below the bar.
3. **Article 27 register**: subjective-right pitch (current SKELETON) versus a
   duty-pitched limb for the non-justiciable elements (full employment, fair pay),
   given that the highest-quality welfare comparators use the duty register (§3b).

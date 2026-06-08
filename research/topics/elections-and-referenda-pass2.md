# Topic 09 — Elections and Referenda (pass 2)

*Quantitative complement to `research/topics/elections-and-referenda.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, the 1945 Weimar/historical-Germany
`cowcode` 255 row, the pre-1871 German principalities, Great Colombia 1830,
Republic of Vietnam 1975, Orange Free State, Transvaal, etc.). Dropping those 15
leaves **N = 200 in-force constitutions** — the identical denominator topics 01,
03, 04, 05, 06 and 08 pass-2 use. Modern Germany is `cowcode` 260 (Basic Law,
in-force row 2023) and is correctly retained; the one residual oddity shared with
the other sessions is the German Democratic Republic's terminal 1990 row, a
non-peer that touches only the `raw` column.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

**Three coding caveats that shape every reading below — read first.**

1. **CCP codes the constitutional *text*, not the electoral apparatus.** Unlike
   topic 08, this topic has a genuine module — **Elections** (codebook pp. 99–110)
   plus the **First Chamber** electoral variables (pp. 54–57) — so the *principles*
   (suffrage, secret ballot, direct election, referendum, parties) are well
   covered. But the **abuse-resistance machinery of Articles 75–77 is almost
   entirely uncoded**: there is no variable for an *independent* boundary
   commission, none for an electoral-law **cycle lock**, none for referendum
   **subject-matter exclusions**, none for a **turnout/validity quorum**, and none
   for **signature thresholds**. For all of these the first-pass qualitative file
   remains the governing evidence.
2. **`OVERSGHT` uses a strict definition.** The codebook (p. 105) counts only "a
   special body tasked *only* with elections oversight, not a constitutional
   court, Supreme Court or any other already established body." Functional
   commissions routed through other organs therefore code as **"Neither"** — which
   is why CCP records Portugal (`oversght`=4) and Greece (`oversght`=96, "other")
   as *not* having a constitutional electoral commission even though the first-pass
   file (§5a) names them as models. Only **Spain** of that trio codes `oversght`=1.
   **Hungary itself codes `oversght`=4** — the 2011 Fundamental Law leaves the
   National Election Commission to a cardinal Act.
3. **`REFEREN` and `INITIAT` split the referendum question.** `REFEREN` (v423) is
   "ability to propose a referendum (or plebiscite)"; its proposer list
   (`REFERENP_*`, v424) contains **no "voters/citizens" option**. A *popular*
   (bottom-up) trigger is coded under `INITIAT` (v421), "referenda from below."
   So SKELETON Article 76's three triggers map to *two* variables: the National
   Assembly and Government triggers to `REFERENP_3`/`REFERENP_6`, and the
   200,000-voter trigger to `INITIAT`. Article 77's citizens' initiative also maps
   to `INITIAT`. The two articles therefore share one prevalence cell.

Binary variables code 1 = "Yes/in the constitution" and 2 = "No"; residual codes
96 (other), 97 (undetermined), 98 (not specified), 99 (N/A) fall into the `raw`
denominator but not the numerator, as in topics 04–06 and 08.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). The **Elections** section
(pp. 99–110) supplies most; the **First Chamber** section (pp. 53–57) supplies the
term-length, direct-election, and electoral-formula variables that Article 38
turns on.

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[VOTEUN]` | v430 | Elections → Suffrage (104) | claim to **universal adult suffrage** (1 Yes / 2 No); must be explicit, "general" ≠ yes | **22, 38, 74** |
| `[VOTERES]` | v426 | Elections → Suffrage (102) | constitution places **any restriction** on the vote (1 / 2) | 22 |
| `[VOTEMIN]` | v427 | Elections → Suffrage (103) | min voting age: **1 = 18** / 2 = 20 / 3 = 21 / 4 = adult-majority / 90 left to law | 22, 38 |
| `[VOTELIM_1..15]` | v429 | Elections → Suffrage (103) | checkboxes: _5 must be **citizen**, _2 **conviction**, _1 **incapacity**, _3 **must be a man** | 22 (neg. check) |
| `[FREEELEC]` | v445 | Elections → Characteristics (108) | ballots **secret** (1 / 2) | **38, 74** |
| `[COMPVOTE]` | v444 | Elections → Characteristics (108) | **compulsory voting** (1 / 2) | (neg. check) |
| `[PART]` | v413 | Elections → Political Parties (99) | constitution **refers to political parties** (1 / 2) | 22 (context) |
| `[PARTRGHT]` | v414 | Elections → Political Parties (100) | explicit **right to form parties** (1 / …); asked only if `PART`=1 | 22 (context) |
| `[LHSELECT_1..3]` | v202 | Legislature → First Chamber (54) | _3 = first chamber **elected by citizens** (direct) / _1 appointed / _2 elite | **38, 74** |
| `[LHELSYS]` | v204 | Legislature → First Chamber (54) | electoral system specified: 1 one method / **2 mixed** / 3 yes-no-detail / 4 No / 90 left to law | **38** |
| `[LHTERM]` | v222 | Legislature → First Chamber (56) | first-chamber **term length** in years (1–7); **4** = four-year | **38** |
| `[OVERSGHT]` | v431 | Elections → Oversight (104) | 1 **Electoral Commission** / 2 Electoral Court / 3 Both / **4 Neither** | **75** |
| `[REFEREN]` | v423 | Elections → Referenda & Initiatives (102) | ability to **propose a referendum / plebiscite** (1 / 2) | **76** |
| `[REFERENP_1..9]` | v424 | Elections → Referenda & Initiatives (102) | who proposes: _1 Head of State, _3 First Chamber, _6 Government — **no voter option** | 76 |
| `[INITIAT]` | v421 | Elections → Referenda & Initiatives (101) | **individuals may propose legislative initiatives ("referenda from below")** (1 / 2) | **76, 77** |
| `[INITIATP_1..3]` | v422 | Elections → Referenda & Initiatives (101) | prerequisites: _1 **signatures**, _2 legislature sponsorship, _3 party support | 76, 77 |
| `[CAMPPUBF]` | v447 | Elections → Characteristics (109) | **public financing** of campaigns (1 / 2) | (cand. add. check) |
| `[ELECTFIN]` | v448 | Elections → Characteristics (109) | **limits on campaign money** (1 / 2) | (cand. add. check) |
| `[ELECTSCH]` | v446 | Elections → Characteristics (108) | scheduling of elections (holiday / weekend / weekday / law) | (context) |
| `[ELECTSAM]` | v449 | Elections → Characteristics (109) | exec & legislative elections same day (1 / 2 / 3 exec-not-elected) | (context) |
| `[CENSUS]` | v450 | Elections → Characteristics (110) | constitution **specifies a census** (1 / 2) | 75 (loose proxy) |

**Concepts in scope that CCP v5 does NOT code** (honest gaps, revisited in §4/§5;
the first-pass file is the governing evidence for each):

- **Independence of the electoral / boundary commission** — `OVERSGHT` records
  only *existence*, not the appointment-majority or independence guarantees that
  are the whole point of Article 75 (first-pass §5a).
- **Constituency-revision cadence and the gerrymander time-lock** (Article 75;
  first-pass §4a — Ireland Art 16.2). `CENSUS` is about population counts, not
  redistricting, and is only a loose proxy.
- **Electoral-law cycle lock** — Article 75's "no amendment within twelve months
  before a general election" and one-year delayed effect (first-pass §3b — the
  Greek Art 54 functional device; DECISIONS 2026-05-28). No variable.
- **Referendum subject-matter exclusions** — Article 76's budget/tax/treaty/
  personal-status carve-outs (first-pass §6e — Denmark §42(6), Italy Art 75). No
  variable.
- **Referendum turnout / validity quorum** — Article 76's "majority of valid votes
  and ≥ one-third of the electorate" (first-pass §6b, §11). No variable.
- **Signature thresholds** — Article 76 (200,000) and Article 77 (100,000);
  `INITIATP_1` codes only the *existence* of a signature requirement, not its
  level (first-pass §11, the explicit open question).
- **"Equal" and "free" limbs** of the six-element formula (Article 74) — `VOTEUN`
  (universal) and `FREEELEC` (secret) and `LHSELECT_3` (direct) are coded;
  equality and freedom of the vote are not separately coded.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the
26 EU members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU
democracies (`nEU`) and the 4 candidates (`cand`). `HU` = Hungary's coded value.

### 2a. Suffrage and electoral principles (Articles 22, 38, 74)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Universal** adult suffrage claimed (`VOTEUN`=1) | 62% | 77% | **76%** | 55% | 100% | **1** |
| **Secret** ballot prescribed (`FREEELEC`=1) | 74% | 88% | **87%** | 75% | 100% | **1** |
| First chamber **elected by citizens** = direct (`LHSELECT_3`=1) | 88% | 100% | **100%** | 95% | 100% | **1** |
| Some restriction on the vote (`VOTERES`=1) | 83% | 100% | **100%** | 85% | 100% | **1** |
| └ must be a **citizen** to vote (`VOTELIM_5`=1) | 70% | 85% | **83%** | — | — | **1** |
| Refers to **political parties** (`PART`=1) | 78% | 85% | **84%** | 75% | 100% | **1** |
| Explicit **right to form parties** (`PARTRGHT`=1) | 56% | 54% | **53%** | 30% | 100% | **1** |
| **Compulsory voting** (`COMPVOTE`=1) | 8% | 15% | **15%** | 20% | 0% | **2** |

**Voting age (`VOTEMIN`).** Age **18** (`VOTEMIN`=1) is **73% EUw** (19 of 26 EU:
AT, BE, BG, HR, CY, CZ, EE, FI, DE, IE, LV, LT, LU, NL, PL, PT, RO, SI, SE);
"adult/majority" (value 4) is **7% EUw** (2 EU). **Hungary codes `VOTEMIN`=4**
(adult/age of majority), not the explicit 18. No EU peer codes an age above 18
(among non-EU peers, only Taiwan, at 20, does); the 21-year code is entirely
non-peer. The franchise-narrowing checkboxes are
extinct in the pool — **`VOTELIM_3` ("must be a man") has zero adopters anywhere
in N**, and citizenship (`VOTELIM_5`, 83% EUw), incapacity (`VOTELIM_1`, 9 EU) and
criminal conviction (`VOTELIM_2`, 9 EU) are the only live restriction types.

The three coded limbs of the six-element formula are all strong and Hungary
already carries them: **universal 76% EUw, secret 87% EUw, direct 100% EUw, all
`HU`=1.** Compulsory voting is a **15% EUw minority** that Hungary correctly
rejects (`HU`=2); see §3 for its contraction.

### 2b. Term and electoral formula (Article 38)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Four-year** first-chamber term (`LHTERM`=4) | 33% | 69% | **69%** | 55% | 75% | **4** |
| (five-year term `LHTERM`=5, for contrast) | 45% | 19% | **19%** | 25% | 25% | — |
| Electoral system specified at constitutional rank (`LHELSYS`∈{1,2,3}) | 43% | 62% | **63%** | 60% | 0% | **90** |
| └ **one method** in the text (`LHELSYS`=1) | 24% | 50% | **52%** | — | — | — |
| └ **mixed** system named in the text (`LHELSYS`=2) | 13% | 0% | **0%** | 30% | 0% | — |
| Electoral formula **left to non-constitutional law** (`LHELSYS`=90) | 28% | 15% | **16%** | — | — | **90** |

**The four-year term is Mainstream — 69% EUw (18 of 26), `HU`=4** — with five years
the only real alternative (19% EUw: BE, CY, IT, LU, MT). On the **formula**, a
63%-EUw majority of EU constitutions name *something* at constitutional rank, but
**no EU constitution names a "mixed" system in the text (`LHELSYS`=2 = 0% EUw)** —
mixed systems are a non-EU pattern (30% nEU). **Hungary leaves the formula to
non-constitutional law (`LHELSYS`=90, 16% EUw)**, clustering with the German
"delegate to the *Bundeswahlgesetz*" approach (value 90/3). SKELETON Article 38
sits *between* these: it does not name a formula in the text but constrains the
cardinal Act to "proportional or mixed." See §4.

### 2c. Electoral oversight (Article 75)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Electoral Commission** only (`OVERSGHT`=1) | 42% | 19% | **20%** | 30% | 0% | **4** |
| Electoral **Court** only (`OVERSGHT`=2) | 6% | 0% | **0%** | 25% | 0% | **4** |
| **Both** (`OVERSGHT`=3) | 2% | 0% | **0%** | 0% | 0% | **4** |
| **Any** constitutional oversight body (`OVERSGHT`∈{1,2,3}) | 50% | 19% | **20%** | 55% | 0% | **4** |
| **Neither** (`OVERSGHT`=4) | 38% | 73% | **72%** | 45% | 100% | **4** |

**This is the decisive cell of the topic. A 72%-EUw *majority* of EU
constitutions establish *neither* an electoral commission nor an electoral court
at constitutional rank — and Hungary is among them (`HU`=4).** Only **20% EUw**
constitutionalise a commission: per CCP's strict definition the five EU adopters
are **Austria, Lithuania, Malta, Spain, Sweden**. The first-pass file's other two
named models do **not** register — **Portugal codes `OVERSGHT`=4** and **Greece
codes `OVERSGHT`=96 (other)** — because their bodies are coded as not-dedicated or
routed through other organs (§0 caveat 2). The old-EU norm is to leave the
commission to organic law and convention; the post-authoritarian and non-EU pools
constitutionalise it more often (nEU 55%). SKELETON Article 75 moves Hungary
**4 → 1**, into the 20%-EUw minority. The durability of that minority (§3) and its
Hungary-specific justification (§4) are what carry it.

### 2d. Referendum and citizens' initiative (Articles 76, 77)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Referendum / plebiscite** provided (`REFEREN`=1) | 65% | 85% | **85%** | 45% | 100% | **1** |
| **No** referendum mechanism (`REFEREN`=2) | 26% | 12% | **12%** | 55% | 0% | — |
| **Citizen initiative / "referenda from below"** (`INITIAT`=1) | 21% | 46% | **46%** | 25% | 75% | **1** |
| └ signature prerequisite (`INITIATP_1`=1, among `INITIAT`=1) | 16% | 38% | — | — | — | **1** |

**The referendum mechanism itself is Mainstream — 85% EUw, `HU`=1** — with only
three EU non-adopters (**Cyprus, Malta, Netherlands**). Among the 22 EU adopters,
the proposers CCP records are the **First Chamber** (`REFERENP_3`, 17 of 22), the
**Head of State** (`REFERENP_1`, 7) and the **Government** (`REFERENP_6`, 2). The
**popular** trigger lives in `INITIAT` instead (§0 caveat 3): **citizen
initiative is a 46% EUw cell** (12 EU adopters: AT, FI, FR, IT, LV, LT, PL, PT,
RO, SK, SI, ES), of which 10 require signatures. **Hungary already codes both
(`REFEREN`=1, `INITIAT`=1)**, with `REFERENP_*` = Head of State + First Chamber +
Government and `INITIATP_*` = signatures + legislature sponsorship — the
proposer profile SKELETON Articles 76–77 carry forward.

### 2e. Candidate-addition negative checks

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Public **campaign financing** (`CAMPPUBF`=1) | 16% | 8% | **8%** | 25% | 0% | **2** |
| **Campaign-money limits** (`ELECTFIN`=1) | 9% | 12% | **12%** | 10% | 0% | **2** |
| **Census** specified (`CENSUS`=1) | 23% | 23% | **24%** | 35% | 0% | **2** |
| Exec & legislative elections same day (`ELECTSAM`=1) | 5% | 0% | **0%** | 5% | 0% | **3** |

All four are **low-prevalence** in the EU pool and all four are correctly absent
from SKELETON Part XI (Hungary codes the "no/parliamentary" value on each).
Campaign finance (8%/12% EUw) is the first-pass file's "lives in organic law
everywhere" finding (§5c, §8) confirmed quantitatively.

---

## 3. Provision durability (chronology evidence)

Method (identical to topics 04–06 and 08): for every `cowcode`, each variable's
values were walked in `year` order across all coded country-years (1789–2023);
residual codes (96/97/98/99) skipped; consecutive identical states collapsed; an
**adopt → explicit-deny transition counts as a repeal**. A transition is
**within-system (W)** only when **both endpoints share the country's
currently-in-force `systid`** — a genuine within-system amendment-out, as distinct
from a regime-replacement recode at a new constitution's first year. The
decision-relevant slices: (a) net direction post-1990, (b) within-current-system
repeals, (c) **modern (≥1990) within-system removals among peers** (EU ∪ nEU ∪
cand).

### 3a. The anchors — durable, spreading, zero modern peer removals

- **`REFEREN` (Art 76): net +33 post-1990; zero modern within-system peer
  removals.** The single all-time within-system repeal is **Australia
  1901→1985**, a coding artefact in a system that plainly has referenda; the six
  "peer repeals" (Brazil, France, Ireland, Lithuania, Portugal, Serbia) are all
  regime-replacement recodes. No EU/nEU/candidate has amended the referendum
  mechanism out of its current constitution. Anchor profile.
- **`FREEELEC` (secret ballot, Arts 38/74): net +23; zero within-system repeals
  ever.** Durable everywhere it is adopted.
- **`VOTEUN` (universal-suffrage claim, Arts 22/38/74): net +15; zero
  within-system repeals.** The 18 "peer repeals" are all regime-replacement
  recodes (older EU constitutions → current texts). Durable.
- **`LHSELECT_3` / direct election and `PART` (parties): net +16 for `PART`; zero
  within-system repeals.** Both are anchor-grade.
- **`OVERSGHT` any-body (Art 75): net +29 post-1990; zero within-system repeals
  ever; zero modern peer removals.** The five peer "repeals" (Brazil, Bulgaria,
  Estonia, Greece, Ukraine) are regime-replacement recodes. **The crucial
  durability finding for Article 75: although constitutionalising an electoral
  commission is a 20%-EUw *minority* (§2c), no system that adopted one has ever
  amended it out within the same constitution, and the pattern is spreading
  (+29).** This is the "durable where adopted, widely spreading" profile of
  `PLAN.md` §3b — the bucket that supports adoption *with explicit reasoning*.

### 3b. The one net-contracting provision, and the one modern peer removal

- **`COMPVOTE` (compulsory voting): net −3 post-1990 (6 adopts, 9 repeals) — the
  only in-scope provision contracting in the modern era — with a modern
  within-system peer removal, Chile 1980→2009.** This corroborates the first-pass
  file's §10 "avoid" note (Netherlands, Italy de facto, Brazil partial) with a
  live data signal. **SKELETON does not adopt compulsory voting (`HU`=2,
  unchanged), so the contraction confirms a correct omission**, not a problem.
- **`INITIAT` (citizen initiative, Arts 76/77): net +21 post-1990 (spreading), but
  one modern within-system peer removal — Ukraine 1996→2004.** The other two
  all-time within-system repeals are non-modern or non-peer (South Korea
  1954→1962; Belarus 1994→1996). One removal is **below the ≥3-system
  flip-flop threshold**, so the initiative is not a contentious flip-flop — but
  per the hostile-witness rule it is surfaced: Ukraine's removal of the popular
  initiative accompanied its 2004 constitutional crisis, an abuse-of-direct-
  democracy context the Hungarian drafter should read before relying on the
  mechanism.
- **`LHELSYS` (electoral system specified): net +9 (counting only the {1,2,3}↔4
  contrast, with "left to law"=90 treated as skip); the one within-system repeal
  is Gambia (non-peer); zero modern peer removals.** Mildly spreading, durable
  where kept. Leaving the formula to law (Hungary's `LHELSYS`=90) is a stable
  structural choice, not a trend in either direction.

**Summary.** Every principle SKELETON relies on — referendum, secret ballot,
universal and direct suffrage, parties, and even the minority electoral-commission
choice — is **durable where adopted with zero modern within-system peer
removals**. The only contracting provision in the topic is **compulsory voting**,
which SKELETON does not use. There is **no ≥3-system within-system flip-flop**
anywhere in the in-scope variables; the one modern peer removal to flag is
Ukraine's 2004 repeal of the citizen initiative.

---

## 4. SKELETON design check

Scope: the six articles tagged `elections-and-referenda` — **22, 38, 74, 75, 76,
77**. Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥ 50% EUw + stable;
**Defensible minority** 20–50% EUw + durable where adopted + a topic-file/DECISIONS
argument; **Outlier** < 20% EUw OR repealed in ≥ 3 systems. Every testable cell
points to a §2/§3 number; uncoded limbs are named explicitly.

### Article 22 — Political rights of citizens

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Citizen of voting age has the right to **vote and to stand**, under conditions set by law | `VOTEUN`=1 **76% EUw**; `VOTERES`=1 **100% EUw**; `HU`=1 | `VOTEUN` net +15, zero within-system repeals (3a) | **Mainstream.** Universal, durable, already Hungary's coding. The franchise-restriction checkboxes that survive are benign (citizenship 83% EUw); the abusive ones are extinct (`VOTELIM_3`="must be a man" = 0 adopters). |
| **Equal access to public office**; participation **directly or through representatives** | direct participation = `REFEREN` 85% EUw + `INITIAT` 46% EUw (2d) | referendum durable (3a) | **Mainstream**, via Arts 76–77 for the "directly" limb. Equal-access-to-office is uncoded; rests on first-pass §2. |

**Hostile-witness note for Art 22:** the article leaves the **voting age** to "of
voting age … conditions set by law," and Hungary's baseline codes `VOTEMIN`=4
(adult/majority). But **explicit age 18 is a 73%-EUw norm** (§2a). Pinning the age
in the text is the abuse-resistant choice (a majority then cannot narrow the
franchise by ordinary law — the first-pass §2b point, Denmark Art 29(2)). Surfaced
as a candidate addition in §5.

### Article 38 — Election and term of the National Assembly

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Four-year** term | `LHTERM`=4 **69% EUw** (18/26); `HU`=4 | structural, stable | **Mainstream.** Five years is the only alternative (19% EUw). |
| **Universal, equal, direct, secret** suffrage | `VOTEUN` 76% EUw, `LHSELECT_3` (direct) **100% EUw**, `FREEELEC` 87% EUw; `HU`=1 on each | all anchor-grade, zero within-system repeals (3a) | **Mainstream.** "Equal" and "free" are uncoded but uncontroversial (first-pass §2a). |
| Electoral system **proportional or mixed, set out in a cardinal Act** | `LHELSYS`=90 (left to law) **16% EUw** is `HU`'s code; 63% EUw name *something* at constitutional rank, but **"mixed" in the text = 0% EUw** | `LHELSYS` net +6, no modern peer removal (3b) | **Defensible minority — the German delegation model.** Naming the formula in the text is the EU majority (63% EUw), so reserving it to a cardinal Act is a minority position; but it is the German/`LHELSYS`=90 approach, durable, and Article 38 *constrains* the delegation ("proportional or mixed") rather than leaving it open. The abuse-resistance that a bare delegation would lose is supplied by the **Article 75 cycle-lock** (DECISIONS 2026-05-28). No EU text names a "mixed" system (0% EUw), so authorising mixed *only in the cardinal Act* — not the constitution — is the correct altitude. |

### Article 74 — Electoral principles

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Elections **universal, equal, direct, free, secret** | `VOTEUN` 76% EUw, `LHSELECT_3` 100% EUw, `FREEELEC` 87% EUw; `HU`=1 | zero within-system repeals on all three (3a) | **Mainstream.** The three coded limbs of the six-element formula are each ≥ 76% EUw and durable; the "equal/free" limbs are uncoded but are the universal first-pass §2a baseline. |

### Article 75 — Electoral administration and constituency delimitation

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Independent National Election Commission** at constitutional rank | `OVERSGHT`=1 **20% EUw** (AT, LT, MT, ES, SE); 72% EUw code **"Neither"**; `HU`=4 → Art 75 moves it to 1 | `OVERSGHT` net +29 post-1990; **zero within-system repeals ever** (3a) | **Defensible minority — at the 20% threshold, but durable and Hungary-justified.** A 20%-EUw choice would be an Outlier but for two facts: (i) it is **durable where adopted with zero modern peer removals and spreading (+29)**, the `PLAN.md` §3b "adopt with explicit reasoning" bucket; (ii) it is the direct answer to the `PLAN.md` §7 electoral-system watchlist (gerrymandering, franchise manipulation) and is on record in DECISIONS (2026-05-28) and first-pass §5a, which argues that *because* old-EU reliance on convention has failed in Hungary since 2010, the commission must be anchored in the text. **Hostile-witness:** this is the single closest-to-Outlier choice in the topic, and the EU precedent is *thinner than the first-pass file implies* — only Spain of the PT/GR/ES trio actually codes `OVERSGHT`=1 (§2c). The human reader should weigh the 20%-EUw rarity against the Hungary-specific abuse case. |
| **Independent Boundary Commission**; constituency criteria fixed in the Constitution | **uncoded** — `OVERSGHT` records existence, not independence; `CENSUS` (24% EUw) is about population counts, not redistricting | — | **Not testable.** First-pass §4a (Ireland Art 16.2: revision cadence + mid-term time-lock) is the governing evidence. A named Hungarian abuse vector (post-2010 boundary redraw by simple majority). |
| **Electoral-law cycle lock** — ≥ 1 year delayed effect; no amendment within 12 months before a general election | **uncoded** — no electoral-law-timing variable | — | **Not testable, and high-value.** The functional analogue is the Greek Art 54 two-thirds/next-cycle device (first-pass §3b). DECISIONS 2026-05-28 records it as a direct PLAN §7 implementation. CCP can neither confirm nor rebut prevalence. |

### Article 76 — Referendum

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Referendum **initiated by the National Assembly, the Government, or 200,000 voters** | `REFEREN`=1 **85% EUw** (NA = `REFERENP_3`, 17/22 EU; Gov = `REFERENP_6`, 2 EU); the 200k-voter trigger = `INITIAT`=1 **46% EUw**; `HU`=1 on both | `REFEREN` net +33, zero modern peer removals (3a) | **Mainstream.** The mechanism is near-universal in the EU pool and durable; Hungary already carries it with the same proposer profile (Head of State + Parliament + Government + popular). |
| **Subject-matter exclusions** (budget, taxes, ratified treaties, personal status) | **uncoded** | — | **Not testable.** First-pass §6e (Denmark §42(6), Italy Art 75) is the model; the exclusion list is standard practice CCP does not capture. |
| **Validity quorum** — majority of valid votes **and ≥ one-third of the electorate** | **uncoded** | — | **Not testable.** First-pass §6b, §11 flag turnout floors as contested; the one-third floor is a drafting judgement, not a prevalence finding. |

### Article 77 — Citizens' initiative

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **100,000 voters** submit a **legislative initiative**; the National Assembly **considers and replies with reasons** (agenda-setting, non-binding) | `INITIAT`=1 **46% EUw** (12 EU; signatures in 10); `HU`=1 | net +21 post-1990 (spreading); **one modern within-system peer removal — Ukraine 1996→2004** (3b) | **Defensible minority.** A 46%-EUw choice, durable/spreading, already in the Hungarian baseline, matching the agenda-setting AT-Art-41(2)/FI-§53 model the article adopts (non-binding "consider and reply"). **Hostile-witness:** Ukraine repealed its citizen initiative in 2004 amid a constitutional crisis — below the ≥3-system flip-flop bar, but the one modern peer removal worth reading before relying on the device. The **signature threshold (100,000)** is uncoded (`INITIATP_1` flags only that signatures are required); first-pass §11 leaves calibration open. |

**Overall.** **No in-scope SKELETON choice is an Outlier.** Four articles are
**Mainstream** (22, 38 on term/principles, 74, 76 on the referendum mechanism).
**Two design choices are Defensible minorities** that the data support *with
explicit reasoning*: the **electoral-formula delegation** in Article 38 (German
`LHELSYS`=90 model) and the **citizens' initiative** in Article 77 (46% EUw,
spreading, one Ukraine removal to note). **The one choice to put squarely before
the human reader is Article 75's constitutional electoral commission** — a
20%-EUw minority (the topic's closest-to-Outlier cell) that is nonetheless
durable where adopted (zero within-system repeals, +29) and is the explicit
PLAN §7 / DECISIONS abuse-resistance fix; the §2c coding nuance (only Spain of the
first-pass trio registers) should be read alongside it. The **abuse-resistance
limbs of Articles 75–76 — boundary-commission independence, the electoral-law
cycle lock, referendum exclusions and the turnout quorum — are uncoded by CCP**
and continue to rest on the first-pass file, which rates them among the
highest-value clauses in the corpus.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON
article covers**. Running the in-force EU pool against Part XI:

**Patterns ≥ 66% EUw that ARE already covered (no action):** secret ballot
(`FREEELEC` 87% EUw → Arts 38/74); direct election (`LHSELECT_3` 100% → Arts
38/74); universal suffrage (`VOTEUN` 76% → Arts 22/74); referendum (`REFEREN` 85%
→ Art 76); four-year term (`LHTERM`=4 69% → Art 38); reference to political
parties (`PART` 84% → covered by Arts 16 and 22); restrictions-by-law
(`VOTERES` 100% → Art 22). CCP surfaces **one** ≥ 66%-EUw pattern that SKELETON
leaves under-specified:

1. **Constitutional voting age of eighteen (`VOTEMIN`=1, 73% EUw).** SKELETON
   Article 22 says "citizen of **voting age** … under the conditions set by law"
   and Article 38 "universal … suffrage"; neither pins the age. Hungary's baseline
   codes `VOTEMIN`=4 (adult/majority), not 18. Nineteen of 26 EU constitutions fix
   18 in the text. **Abuse-resistance test (PLAN §7):** constitutionalising the age
   **passes** — it removes franchise-age from the reach of a simple majority, the
   first-pass §2b argument (Denmark Art 29(2) shields the age from majoritarian
   narrowing). **Recommendation: *defer to human* —** propose adding "who has
   attained the age of eighteen" to Article 22, or record a deliberate decision to
   keep "voting age" open. This is the only quantitatively-qualifying omission in
   the topic.

**Below the bar, but surfaced as deliberate (correct) omissions, not additions:**

- **Compulsory voting** (`COMPVOTE` 15% EUw and **net −3 post-1990**, §3b) — a
  minority *and* contracting; the first-pass §10 "avoid" provision. Do **not** add.
- **Campaign finance** — public financing (`CAMPPUBF` 8% EUw) and money limits
  (`ELECTFIN` 12% EUw) are both low-prevalence; first-pass §5c/§8 keeps them in
  organic law. SKELETON's silence is correct; a one-line *principle* clause
  (transparency/equality of conditions) remains a drafting option, not a
  prevalence-driven requirement. *Defer to human* if a principle clause is wanted.
- **Census/redistricting periodicity** (`CENSUS` 24% EUw) — a federal-systems
  variable (first-pass §4c); the substantive need (constituency-revision cadence)
  is better met by the uncoded Irish Art 16.2 model already behind Article 75.

**What SKELETON already does well and should not lose:** the **electoral-law cycle
lock and independent boundary commission** in Article 75 and the **referendum
exclusions and turnout quorum** in Article 76 are the corpus's strongest
abuse-resistance clauses (PLAN §7), and they are **CCP-invisible** — their absence
from §2/§3 is a coding gap, not evidence against them.

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or
CROSS-REFS (per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 75 — constitutional electoral commission vs. the EU mainstream.**
  Record explicitly that SKELETON departs from the 72%-EUw "leave it to organic
  law" majority and constitutionalises the National Election Commission (20% EUw),
  on the durability evidence (zero within-system repeals, +29) and the PLAN §7 /
  first-pass §5a Hungary-specific abuse case — noting that of the first-pass
  models only Spain codes `OVERSGHT`=1 (§2c). This is the topic's closest-to-
  Outlier choice and deserves a logged rationale.
- **Article 22 — voting age.** Record the choice between constitutionalising
  "eighteen" (73% EUw, abuse-resistant per §5.1) and leaving "voting age" to law
  (Hungary's `VOTEMIN`=4 baseline).
- **Article 77 — citizens' initiative, Ukraine flag.** Note the one modern peer
  removal (Ukraine 1996→2004, §3b) in the durability record for the agenda-setting
  initiative; below the flip-flop threshold but worth a sentence.

**Possible SKELETON.md edits to propose (do not apply):**

- Consider adding **"eighteen years"** to Article 22 (the §5.1 candidate).
- Optionally consider a one-line **campaign-finance principle** clause (Art 75 or
  Art 22), recognising it is *below* the prevalence bar and would be a deliberate
  Hungary-specific addition, not a peer-driven one.

**No edit is warranted on prevalence/durability grounds for Articles 38, 74, 76,
or the core of 22.** Article 75's electoral commission and Article 77's initiative
are **Defensible minorities** the data support with explicit reasoning, not
Outliers. The topic contains **no contentious flip-flop**; the one net-contracting
provision (compulsory voting) is already correctly excluded.

---

*Pass-2 session 09. The coded surface is rich on principles (suffrage, secret
ballot, direct election, referendum, parties) but thin on exactly the
abuse-resistance machinery — boundary-commission independence, electoral-law cycle
lock, referendum exclusions and quorum, signature thresholds — that the first-pass
file and PLAN §7 treat as the heart of Articles 75–77. For those, the weight of
evidence remains in `research/topics/elections-and-referenda.md`. The next phase
in `PLAN.md` §8 that touches this material is Article 38's electoral-system
cardinal Act and its cross-reference to the Article 95 amendment lock.*

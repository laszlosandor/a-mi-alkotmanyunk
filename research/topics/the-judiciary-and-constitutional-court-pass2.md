# Topic 07 — The Judiciary and Constitutional Court (pass 2)

*Quantitative complement to `research/topics/the-judiciary-and-constitutional-court.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP v5, Nov 2025) and
`data/chronology/ccpcce_v6.csv` (CCP v6, Apr 2026). Both CC BY-NC 3.0.*
*Date: 2026-06-01.*

---

## 0. Method note (read before the numbers)

In-force snapshot: latest `c_inforce == 1` row per `cowcode`, then **18 defunct
historical states dropped** (latest in-force year < 1993: Czechoslovakia, the
GDR, Yemen People's Republic, Austria-Hungary, the pre-1871 German states,
etc.). **N = 197** current constitutions. (Prior pass-2 sessions quote N = 200;
the 3-country difference is the GDR / Czechoslovakia / Yemen-PR, which are not
in force — immaterial to the percentages.)

Pool composition: **26 EU peers** (the ranked EU members in
`country-weights.md` — the EU-27 minus Hungary), **10 accession candidates**
(Serbia, Montenegro, Ukraine, North Macedonia, Albania, Moldova, Bosnia,
Georgia, Turkey, Kosovo), **Hungary** (reported separately as the
hostile-witness comparator, never inside the EU figure), and **160 other
non-EU** constitutions.

- **EU** = unweighted rate among the 26 EU peers (with the adopting count `k/26`).
- **EUw** = composite-score-weighted rate within the 26 EU peers
  (`country-weights.md` scores). This is the figure the §4 verdicts use.
- **HU** = Hungary's own coded value, shown for contrast.

All 26 EU peers are coded on the judiciary module (zero EU NaNs); 14 of the 197
have the judiciary block uncoded and fall out of the denominators where noted.

**Two coding caveats that shape everything below:**

1. **`AMPARO` is not the *Verfassungsbeschwerde*.** CCP's `AMPARO` (v370) codes
   the specific Latin-American *amparo* writ. Only **1 of 26** EU peers codes it
   (3.9 % EUw); the German/Spanish/Czech/Slovak/Slovene individual-complaint
   family that Art 68 actually borrows is **not** captured by `AMPARO`. The
   nearest coded proxy is `CHALLEG_8` ("public, by complaint" standing, v364),
   and even that undercounts. Art 68's individual complaint is therefore
   largely a **coding gap**, not a 4 %-prevalence outlier.
2. **CCP codes the *decision* threshold (`UNCONPER`), never the *appointment*
   supermajority.** Art 66's "two-thirds of the National Assembly" election rule
   has **no CCP variable**. Treat the 2/3 appointment majority as uncoded.

---

## 1. Variables covered by this topic

All variable names quoted verbatim from `codebook_v5.pdf`, "Judiciary" section
(codebook pp. 73–97) plus "Attorney General" (p. 46) and "Judicial Council"
(p. 111).

| CCP variable | Codebook (v#/p.) | Range / values | Type |
|---|---|---|---|
| `LEVJUD` | v308 / p.73 | 1 supreme/top only; 2 supreme + other courts by law; 3 supreme + specific other courts; 4 other courts, no supreme; 96/97/98 | categorical |
| `JUDCRTS_1…_9` | v309 / p.73 | specialized courts named: _1 administrative, _2 **constitutional court**, _3 amparo, _4 military, _5 courts for public-office holders, _6 tax, _7 labor, _8 religious, _9 special | binary dummies |
| `JUDIND` | v310 / p.74 | 1 Yes / 2 No / 96 other | binary |
| `JUDPREC` | v311 / p.74 | 1 courts bound by higher-court decisions | binary |
| `JUDFIN` | v312 / p.74 | 1 highest ordinary court decisions final | binary |
| `SUPNOM_*` / `SUPAP_*` | v326/v327 / pp.78–79 | nominator / approver of highest ordinary court: 1 HoS, 2 HoG, 3 Govt, 4 1st chamber, 5 2nd chamber, 6 judicial council, 7 judiciary, 90 to law | body dummies |
| `SUPTERM` | v329 / p.79 | 1–15 yrs; 88 life + mandatory retirement; 89 life; 90 to law | categorical |
| `SUPTERMN` | v330 / p.80 | 1 one total; 2 two total; 3/4 non-successive/successive; 5 no limit; 90 to law; 98 unspecified | categorical |
| `ORDNOM_*` / `ORDAP_*` / `ORDTERM` / `ORDTERML` / `ORDAGE` / `ORDRES_*` | v334–v340 / pp.82–84 | as supreme-court analogues, for ordinary courts | mixed |
| `ILLADMIN` | v349 / p.88 | 1 protection against illegal/ultra-vires admin acts / 2 No | binary |
| `CONNOM_*` / `CONAP_*` | v350/v351 / p.89 | nominator / approver of constitutional-court judges (same body codes as `SUPNOM`) | body dummies |
| `CONREM` | v353 / p.89 | 1 special CC removal procedure exists / 2 No / 99 NA | binary |
| `CONTERM` | v355 / p.90 | open-ended years; 0 unspecified; 100 life | numeric |
| `CONLIM` | v356 / p.90 | 1 one term total (**non-renewable**); 2 two total; 3/4 non-successive/successive; 5 no limit; 98 unspecified; 99 NA | categorical |
| `CONAGE` | v357 / p.90 | minimum age; 90 to law; 98 unspecified | categorical |
| `CONRES_*` | v358 / p.91 | CC eligibility restrictions (_9 must be a lawyer) | dummies |
| `CONPOW_1…_6` | v359 / p.92 | CC powers beyond review: _1 supervise elections, _2 **impeachment of executive**, _3 counter-corruption, _4 **constitutionality of parties**, _5 **review states of emergency**, _6 review treaties | dummies |
| `CONCOPW_*` | v361 / p.93 | CC opinion rules: _2 concurring allowed, _4 **dissent allowed**, _5 dissent prohibited | dummies |
| `INTERP_1…_7` | v362 / p.93 | who interprets constitution: _1 any ordinary court, _2 **constitutional court/council**, _3 supreme court only, _4 special SC chamber, _5/_6/_7 legislature | dummies |
| `UNCONPER` | v363 / p.94 | court vote needed to void a law: 1 plurality, 2 majority, 3 3/5, 4 2/3, 5 3/4, 6 unspecified supermajority, 98 unspecified | categorical |
| `CHALLEG_*` | v364 / p.94 | standing to challenge a law: …_8 public by complaint, _9 the courts | dummies |
| `CHALSTAG` | v368 / p.94 | review stage: 1 pre-promulgation, 2 post, 3 either | categorical |
| `AMPARO` | v370 / p.95 | 1 amparo petition / 2 No (Latin-American writ — see §0) | binary |
| `JREM` | v371 / p.95 | 1 provisions for dismissing judges / 2 No / 90 to law | binary |
| `JREMCON_1…_5` | v372 / p.95 | dismissal grounds: _1 general dissatisfaction (unrestricted), _2 crimes/conduct, _3 treason, _4 constitutional violations, _5 incapacity | dummies |
| `JREMPRO_*` / `JREMAP_*` | v373/v377 / pp.95–96 | who proposes / approves dismissal (_8 Judicial Council proposes) | dummies |
| `JUDSAL` | v382 / p.96 | 1 judicial salaries protected from govt / 2 No | binary |
| `JUDRETIR` | v383 / p.97 | mandatory retirement age: 1 supreme only, 2 ordinary only, 3 both, 4 neither, 90 to law | categorical |
| `JC` | v469 / p.111 | 1 Judicial Council/Commission provided / 2 No | binary |
| `ATGEN` | v174 / p.46 | attorney-general/public prosecutor: 1 criminal, 2 civil, 3 same both, 4 different, 5 undifferentiated, 6 No, 90 to law | categorical |
| `AGNOM_*` / `AGAP_*` / `AGTERM` / `AGTERML` | v175–v179 / pp.46–47 | prosecutor selection / term / term-limit | mixed |

**No CCP variable exists for:** constitutional supremacy / "supreme law" clause
(Art 3 — `LEGSUPR` v264 codes *legislative* supermajority, a different thing);
the legal profession / bar (Art 64); CC appointment supermajority (Art 66);
term **staggering / rotation** (Art 66); the principle that the CC's *general*
jurisdiction *continues during emergency* (Art 89 — `CONPOW_5` codes only an
enumerated emergency-review competence). These are surfaced as gaps, not
scored.

---

## 2. Prevalence in the in-force pool

### 2a. Court system and judicial independence (Arts 59, 60)

| Pattern (variable=value) | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| Supreme + specific other courts (`LEVJUD`=3) | 56.9 | 53.8 (14) | **53.5** | 57.5 | =2 |
| Supreme + other courts by law (`LEVJUD`=2) | 30.5 | 42.3 (11) | 42.7 | 27.5 | **yes** |
| → "supreme + lower courts" (`LEVJUD`∈2,3) | 87.4 | 96.1 (25) | **96.2** | 85.0 | yes |
| Judicial independence declared (`JUDIND`=1) | 74.6 | 80.8 (21) | **80.0** | 73.1 | =1 |
| Administrative courts named (`JUDCRTS_1`=1) | 27.9 | 73.1 (19) | **72.7** | 21.9 | =1 |
| Protection vs illegal admin acts (`ILLADMIN`=1) | 42.1 | 57.7 (15) | **56.0** | 51.9 | =1 |

### 2b. Constitutional review architecture (Arts 3, 65, 67)

| Pattern | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| Constitutional court provided (`JUDCRTS_2`=1) | 46.4 | 76.9 (20) | **75.7** | 26.9 | =1 |
| CC/Council is the interpreter (`INTERP_2`=1) | 48.1 | 76.9 (20) | **75.7** | 28.1 | =1 |
| CC: impeachment of executive (`CONPOW_2`=1) | 16.2 | 42.3 (11) | **41.1** | 9.4 | =1 |
| CC: supervise elections (`CONPOW_1`=1) | 22.3 | 42.3 (11) | 41.4 | 17.5 | =0 |
| CC: party constitutionality (`CONPOW_4`=1) | 11.7 | 34.6 (9) | **34.0** | 4.4 | =0 |
| CC: review treaties (`CONPOW_6`=1) | 20.3 | 30.8 (8) | 30.4 | 16.9 | =0 |
| CC: review states of emergency (`CONPOW_5`=1) | 7.1 | 7.7 (2) | **7.4** | 6.2 | **=1** |

(`CONPOW` rates are over the whole pool; among the 20 EU **CC-states** the rates
roughly double — e.g. impeachment 11/20, parties 9/20.)

### 2c. Constitutional-court appointment, term, removal (Art 66)

| Pattern | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| CC selection: **legislature** involved | 32.0 | 57.7 (15) | **56.3** | 23.8 | **yes** |
| CC selection: **executive** involved | 36.0 | 50.0 (13) | 49.4 | 30.0 | no |
| CC selection: **judiciary/council** involved | 20.8 | 19.2 (5) | **18.5** | 19.4 | no |
| CC nominate: 1st chamber (`CONNOM_4`=1) | 23.4 | 46.2 (12) | 44.9 | 16.9 | yes |
| CC non-renewable (`CONLIM`=1, one term total) | 17.3 | 34.6 (9) | **33.0** | 9.4 | =98 |
| Among EU **CC-states**: 9-year term (`CONTERM`=9) | — | 9 of 20 | **43.3** | — | =12 |
| Among EU **CC-states**: 12-year term (`CONTERM`=12) | — | **1 of 20** | **5.4** | — | **=12** |
| CC special removal procedure (`CONREM`=1) | 18.3 | 26.9 (7) | 27.6 | — | =2 |

EU CC-states by term: **9 yrs** — Portugal, Lithuania, Poland, Bulgaria, Spain,
Italy, Slovenia, France, Romania (9); **unspecified at constitutional level**
(`CONTERM`=0; left to organic law) — Germany, Austria, Latvia, Belgium (4);
**life / to-retirement** (`=100`) — Malta, Cyprus, Luxembourg (3); **8** Croatia;
**10** Czech Republic; **12 Slovakia** (the only one); plus Greece (coded `2`).
Non-renewable (`CONLIM`=1): Portugal, Lithuania, Poland, Bulgaria, Italy,
Slovenia, France, Romania, **Slovakia** (9).

### 2d. Judicial administration, status, removal (Arts 61, 62)

| Pattern | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| Judicial Council/Commission (`JC`=1) | 64.0 | 65.4 (17) | **63.3** | 61.9 | **=2** |
| Ordinary judges: council/judiciary in selection | 50.3 | 53.8 (14) | **52.6** | 48.8 | no |
| Ordinary judges: Head of State in selection | 44.2 | 46.2 (12) | 48.1 | 44.4 | **yes** |
| Judge-dismissal provisions exist (`JREM`=1) | 72.6 | 80.8 (21) | **81.8** | — | =1 |
| Dismissal proposed by Judicial Council (`JREMPRO_8`) | 26.9 | 30.8 (8) | 30.4 | 25.0 | no |
| No unrestricted dismissal (`JREMCON_1`=0) | 95.9 | 100 (26) | **100** | 95.0 | — |
| Supreme-court life tenure (`SUPTERM`∈88,89) | 33.0 | 53.8 (14) | **52.6** | 29.4 | yes |
| Constitutionalised retirement age (`JUDRETIR`∈1,2,3) | 32.5 | 38.5 (10) | **37.8** | — | **=3** |
| Retirement age left to law (`JUDRETIR`=4 or 90) | 56.3 | 57.7 (15) | **58.2** | — | no |
| Judicial salaries protected (`JUDSAL`=1) | 25.9 | 11.5 (3) | **11.4** | 31.9 | =2 |

### 2e. Prosecution (Art 63)

| Pattern | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| AG / public prosecutor provided (`ATGEN`∈1–5) | 70.1 | 69.2 (18) | **69.2** | 68.8 | =5 |
| Prosecutor selection: legislature involved | 15.7 | 11.5 (3) | **11.3** | 13.1 | **yes** |
| Prosecutor non-renewable term (`AGTERML`=1) | 4.1 | 7.7 (2) | **7.2** | — | =98 |

### 2f. Individual access / decision effects (Arts 68, 69)

| Pattern | raw % | EU % (k/26) | **EUw %** | non-EU % | HU |
|---|---:|---:|---:|---:|:--:|
| Standing: public by complaint (`CHALLEG_8`=1) | 30.5 | 26.9 (7) | **26.8** | 29.4 | yes |
| Standing: the courts refer (`CHALLEG_9`=1) | 23.9 | 38.5 (10) | 38.4 | 20.0 | yes |
| `AMPARO`=1 (Latin-American writ; see §0) | 9.6 | 3.8 (1) | 3.9 | 11.9 | =2 |
| Void-vote threshold unspecified (`UNCONPER`=98) | 69.0 | 76.9 (20) | **77.3** | — | =90 |
| Dissent opinions allowed (`CONCOPW_4`=1) | 1.0 | 3.8 (1) | 3.9 | — | =99 |

---

## 3. Provision durability (chronology evidence, 1789–2023)

Method: within each `cowcode` panel, count adoption-status transitions; tag each
removal by the `ccpcce_v6` event type at that year (`amendment` = within-system
revision; `new` = whole-constitution replacement; `interim`/`suspension` = coup
or interregnum). The decision-relevant signal is a **within-system amendment
removal in an EU peer** — STYLE.md's flip-flop trigger.

### 3a. Headline: no in-scope provision is a peer flip-flop

For **every** in-scope variable, the count of **amendment-class removals among
the 26 EU peers is ZERO**. The complete list of *all-time* within-system
(amendment) removals, with EU-membership flag:

| Variable | All-time amendment removals (country, year) | EU peer? |
|---|---|:--:|
| `JUDCRTS_2` constitutional court | South Korea 1962 | none EU |
| `INTERP_2` CC interpreter | South Korea 1962 | none EU |
| `JUDIND` judicial independence | **— none ever —** | none |
| `JC` judicial council | Iran 1989, South Korea 1972, Bangladesh 2014 | none EU |
| `JREM` judge dismissal | Ukraine 1994, Belarus 1996 | none EU |
| `ATGEN` prosecutor | Guatemala 1927, Chad 1967, Madagascar 1962, Egypt 2007 | none EU |
| `CONPOW_2` CC impeachment power | Belarus 1996, South Korea 1962 | none EU |
| `CONPOW_4` CC party-constitutionality | South Korea 1962 | none EU |
| `CONPOW_6` CC treaty review | **— none ever —** | none |
| `ILLADMIN` protection vs illegal admin | Panama 1983, Cameroon 1996, Rwanda 2010 | none EU |

Every within-system repeal sits in an authoritarian episode (South Korea's
1962/1972 military-era charters, Belarus 1996, Ukraine 1994, Iran 1989,
Bangladesh's 16th-Amendment fight 2014) — the textbook "investigate why before
borrowing" cases, and the reasons (executive consolidation) are exactly what the
Hungarian draft is built against.

### 3b. The only EU-relevant removals are whole-constitution rewrites — and one is Hungary's own

Two EU-peer removals appear, both via `new`-constitution events, not amendments:

- **`JC` — Hungary 2011.** Hungary's panel: `JC` = 1 (1949/1989 text) → **2 (2011
  Fundamental Law)**. Hungary *abolished its constitutional judicial-council
  provision* in the 2011 rewrite (the OBH single-president model — first-pass
  §3j, hungarian-baseline §6f). **SKELETON Art 62 reverses this**, restoring the
  pre-2011 council and rejoining the 63 % EUw norm.
- **`ATGEN` — Poland 1992.** Poland dropped the constitutional prosecutor at its
  transition rewrite (moved to ordinary law); it is the lone EU "removal," and a
  regime-replacement, not a stable-text amendment.

### 3c. Direction of travel (additions vs removals, full panel)

All in-scope institutions are **net-positive and rising**, most steeply since 1990:

| Variable | additions | removals (amendment) | net signal |
|---|---:|---:|---|
| `JUDCRTS_2` constitutional court | 81 | 27 (1) | **strongly rising**, zero peer amendment loss |
| `INTERP_2` CC interpreter | 81 | 27 (1) | strongly rising |
| `JC` judicial council | 91 | 27 (3) | **fastest riser**; only Hungary-2011 among peers |
| `JUDIND` judicial independence | 85 | 41 (0) | rising; **no amendment removal ever** |
| `JREM` judge dismissal rules | 89 | 58 (2) | rising; amendment losses authoritarian only |
| `ATGEN` prosecutor | 96 | 56 (4) | rising; one EU (PL 1992, new-const) |
| `CONPOW_2` CC impeachment | 33 | 12 (2) | rising; losses authoritarian only |
| `CONPOW_6` CC treaty review | 41 | 8 (0) | rising; no amendment removal ever |
| `JUDCRTS_1` administrative courts | 80 | 42 (5) | rising; amendment losses non-EU |

**Durability verdict for the topic:** every SKELETON design choice that maps to a
coded variable is in the **"durable under revision"** or **"widely spreading,
recent"** bucket (PLAN §3b). None is "adopted and repealed." The hostile-witness
flags in §4 are therefore all **prevalence**-driven (a choice that is a minority
*today*), never durability-driven.

---

## 4. SKELETON design check

| Art | Design choice | Weighted-EU prevalence | Durability | Verdict |
|---|---|---|---|---|
| **3** | Constitution is supreme law; inconsistent acts void | **uncoded** (`LEGSUPR` ≠ supremacy) | — | **Uncoded** — supremacy + constitutional review proxied by `INTERP_2`/`JUDCRTS_2` (75.7 % EUw, durable); supremacy clause itself governed by first-pass / topic 04 |
| **20** | Independent & impartial tribunal established by law; effective remedy | `JUDIND` 80.0 %; `ILLADMIN` 56.0 % | stable (no `JUDIND` removal ever) | **Mainstream** (core of Art 20 is rights-side, topic 02) |
| **51** | President removed by CC on 2/3 NA initiative | `CONPOW_2` 41.1 % EUw (11/26) | durable; peer losses authoritarian only | **Defensible minority** (court-trier family BG/HR/CZ/DE/IT/SK/SI; cross-ref topic 06) |
| **59** | Judicial power in independent courts; judges bound only by law | `JUDIND` 80.0 %; `LEVJUD`∈2,3 96.2 % | **stable**, +85 additions, 0 amendment removals | **Mainstream** |
| **60** | Curia + appeal + first-instance; specialized courts by law | `LEVJUD`=3 53.5 %; `JUDCRTS_1` 72.7 % | rising; admin-court losses non-EU | **Mainstream** |
| **61** | Life tenure to retirement age **set by law**; removal only under law | `SUPTERM` life 52.6 %; `JREM` 81.8 %; `JREMCON_1`=0 100 % | durable | **Mainstream** — but see flag: retirement age *left to law* (58.2 % EUw) is the EU plurality, yet is the exact 2012 abuse vector |
| **62** | National Council of the Judiciary; peers + 2/3-elected members; appoints/disciplines | `JC` 63.3 % EUw; council in selection 52.6 % | **fastest riser**; reverses HU-2011 loss | **Mainstream** (and a positive: undoes Hungary's own `JC`=2) |
| **63** | Prosecutor General elected by NA 2/3, 9-yr non-renewable | `ATGEN` exists 69.2 %; **legislature-selected 11.3 %**; non-renewable 7.2 % | prosecutor durable; PL-1992 the one EU drop | **Mainstream on existence; minority + against-baseline on NA-election** (flag) |
| **64** | Independent legal profession; bar self-regulation | **uncoded** | — | **Uncoded** — governed by first-pass §5c |
| **65** | Specialised CC; 15 justices | `JUDCRTS_2`/`INTERP_2` 75.7 % EUw | **stable**, zero peer removal ever | **Mainstream** (count 15 uncoded; matches IT/PL/CZ shell) |
| **66** | Elected by NA **2/3**, **12-yr** non-renewable, staggered | non-renewable 33.0 % EUw; **12-yr = 5.4 % EUw (1/20 CC-states)**; 2/3 + staggering **uncoded** | durable | **Defensible minority** — see flags: 12-yr term near-unique; pure-NA election is 56 % EUw but abuse-resistance-contested |
| **67** | Review of laws; individual complaint; organ disputes; party constitutionality | `INTERP_2` 75.7 %; `CONPOW_4` 34.0 % | durable/rising | **Mainstream** (party-constitutionality limb Defensible minority, 34 % EUw) |
| **68** | Cardinal-Act procedure; individual complaint after remedies | `CHALLEG_8` 26.8 % EUw; `AMPARO` not applicable (§0) | rising | **Defensible minority / partly uncoded** — Verfassungsbeschwerde family undercounted by CCP |
| **69** | Decisions final, binding *erga omnes*; temporal effects by Court | `UNCONPER`=98 (unspecified) 77.3 % EUw | stable | **Mainstream** (not specifying a void-vote threshold *is* the EU norm) |
| **89** | CC retains full jurisdiction during emergency; measures reviewable | `CONPOW_5` 7.4 % EUw | durable where adopted | **Mainstream as a principle / low-coded as a power** — see flag |

### Flags (hostile-witness)

- **Art 66 — the 12-year term is near-unique.** Among the 20 EU constitutional-
  court states, **only Slovakia** codes a 12-year term (`CONTERM`=12, 5.4 % EUw);
  the dominant EU figure is **9 years** (9 states, 43.3 % EUw). The 12-year term
  is a **2011 Fundamental-Law innovation** (HU `CONTERM`: 0 → 12 at 2011) that
  SKELETON keeps as the "kept shell." It is defensible — Germany's actual 12-year
  term sits in the `Bundesverfassungsgerichtsgesetz` (so Germany codes
  `CONTERM`=0, not 12) and is Art 66's named primary source, the term is
  non-renewable (`CONLIM`=1 is the 9-state EU norm), and staggering is added —
  but the human should note that the comparative *constitutional* norm is 9-year,
  non-renewable, 1/3 rotation (first-pass §3d).
- **Art 66 — pure National-Assembly election.** "Legislature involved in CC
  selection" is the EU majority (56.3 % EUw, HU already =yes), so on prevalence
  Art 66 is mainstream. But **judiciary/council involvement is only 18.5 % EUw**,
  and the first-pass §3c is emphatic that a *pure single-chamber 2/3* is what
  failed in Hungary 2010–2014 and recommends a tri-thirds split with judicial
  participation (Italy/Bulgaria/Lithuania). The 2/3 threshold and the staggering
  are SKELETON's mitigants — and **both the 2/3 and the rotation are uncoded**, so
  CCP can neither confirm nor rebut them. This is the topic's single biggest
  surface-area between "prevalence says fine" and "abuse-resistance says harden."
- **Art 63 — NA-elected Prosecutor General.** A legislature-selected prosecutor
  is an **11.3 % EUw minority**, and hungarian-baseline §5b explicitly says
  *rewrite* — move the prosecution off the "fourth-branch elected by 2/3"
  design that proved capture-prone, toward the European judicial/executive-
  accountability norm. SKELETON Art 63 keeps NA-2/3 election (with a 9-year
  non-renewable term as the independence safeguard; the non-renewable term is
  itself only 7.2 % EUw-coded but first-pass-recommended). Surfaced for the human:
  the design runs **against the project's own baseline verdict**, even though the
  9-year non-renewable insulation is a real improvement on the status quo.
- **Art 61 — retirement age left to ordinary law.** `JUDRETIR`=4/90 (age left to
  law) is the EU plurality (58.2 % EUw) so SKELETON is mainstream by prevalence;
  **but** Hungary's 2012 abuse was precisely lowering a *statutory* retirement age
  (70→62; struck down in CJEU C-286/12), and first-pass §3i recommends
  **constitutionalising** the age or at least limiting reductions to future
  appointees. Constitutionalising the age is a 37.8 % EUw minority but the
  abuse-resistant choice. HU currently codes `JUDRETIR`=3 (constitutionalised) —
  i.e. SKELETON's "set by law" actually *loosens* the current text on this axis.
- **Art 89 — emergency-review as a *principle* vs a *coded power*.** `CONPOW_5`
  (enumerated emergency-review competence) is only 7.4 % EUw, but Art 89's content
  is the German Art 115g model — the CC's *ordinary* jurisdiction simply
  *continues* during emergency — which CCP does not code as a discrete power.
  Low prevalence here is a **measurement artefact**, not an outlier; Art 89's real
  comparative anchor is in topic 10 (emergency powers) and DECISIONS 2026-05-18.
- **Art 67 — party-constitutionality jurisdiction.** `CONPOW_4` is 34.0 % EUw and
  HU codes =0 (Hungary's CC has no coded party-constitutionality power). First-pass
  §3e asserts "every post-1945 EU constitutional court" has party prohibition; the
  gap is that CCP attributes the power to the CC specifically in only 9 EU states
  (others vest it elsewhere). Defensible, but not the near-universal the first-pass
  prose implies.

---

## 5. Candidate additions

**No judiciary provision clears the ≥66 %-weighted-EU "must-add" bar while being
absent from SKELETON.** Every ≥66 % EUw pattern is already placed:

- judicial independence (`JUDIND` 80.0 %) → Art 59 ✓
- judge-dismissal-only-under-law (`JREM` 81.8 %, `JREMCON_1`=0 at 100 %) → Art 61 ✓
- specialised constitutional court (`JUDCRTS_2`/`INTERP_2` 75.7 %) → Arts 65, 67 ✓
- administrative courts (`JUDCRTS_1` 72.7 %) → Art 60 ("specialized courts … by law") ✓
- prosecutor/AG (`ATGEN` 69.2 %) → Art 63 ✓
- judicial council (`JC` 63.3 %, just under the bar but adopted) → Art 62 ✓

The items worth surfacing are **abuse-resistance-motivated, not prevalence-
motivated**, so each is *defer to human* rather than a prevalence must-add:

1. **Constitutionalise a closed list of CC removal grounds** (`CONREM`=1, 27.6 %
   EUw — Slovenia, Croatia, Slovakia, Lithuania, Bulgaria; first-pass §3f/§5b).
   *Abuse-resistance:* high — a CC whose removal grounds live in ordinary law can
   be purged by simple majority. SKELETON leaves CC removal to the Art 68 cardinal
   Act. **Recommend: defer to human** — strong abuse-resistance case, low
   prevalence; the open question is whether to lift the closed list into Art 65/66
   itself (Slovenia Art 164 model) rather than the cardinal Act.
2. **Constitutionalise the judicial retirement age** (`JUDRETIR`∈1–3, 37.8 % EUw;
   first-pass §3i). *Abuse-resistance:* high — directly answers the 2012 episode.
   **Recommend: defer to human** (Art 61) — note SKELETON's current "set by law"
   is *less* protective than Hungary's own `JUDRETIR`=3 coding.
3. **Constitutionalise judicial salary protection** (`JUDSAL`=1, 11.4 % EUw —
   Ireland Art 35.5 / Korea Art 106; first-pass §5c). *Abuse-resistance:* moderate.
   **Recommend: propose not adding** on prevalence grounds (11 % EUw, and the three
   adopters are outliers), unless the Baka-style retaliation risk is judged to
   warrant it; better handled as a no-reduction-during-tenure clause than a flat
   guarantee.

A genuine *positive* worth recording (not an addition, a confirmation): **Art 62
re-adopting a Judicial Council reverses Hungary's own 2011 `JC` removal** (§3b) and
re-enters the topic's fastest-rising institution (+91 additions, §3c).

---

## 6. Updates needed

*Pass-2 surfaces; humans decide. No SKELETON / DECISIONS / GLOSSARY / article edits made.*

### DECISIONS.md — entries the human may wish to add
- Record that the **12-year CC term (Art 66)** is retained as Hungarian-continuity
  + German-statutory-model shell, **explicitly noting it is a 5 % EUw constitutional
  minority** (only Slovakia) against a 9-year EU norm, and that the abuse-resistance
  weight rests on non-renewability + staggering + the 2/3 election, none of which
  CCP can verify.
- Record the **Art 63 prosecutor** decision as a *conscious deviation from
  hungarian-baseline §5b*: NA-2/3 election retained (11 % EUw), independence carried
  by the 9-year non-renewable term rather than by relocating the office.

### SKELETON.md — edits to *propose* (flag, do not apply)
- **Art 66:** consider stating the **appointment supermajority (2/3)** and the
  **rotation/staggering** in terms the way Art 65/66 already do for the term — they
  are currently the load-bearing abuse-resistance features yet are textually thin
  and wholly uncoded comparatively. Consider whether a judicial/expert nomination
  gate (Italian/Bulgarian tri-thirds, 18.5 % EUw but first-pass-preferred) should
  supplement pure NA election.
- **Art 61:** reconsider "retirement age set by law" vs a **constitutional floor**
  on the age (or a "reductions apply only to future appointees" clause) — the
  current text is, on the `JUDRETIR` axis, looser than Hungary's own 2011 coding and
  re-opens the 2012 vector.
- **Art 65/66:** consider lifting a **closed list of CC removal grounds** from the
  Art 68 cardinal Act into the Constitution (Slovenia Art 164; `CONREM`=1).

### Open questions for human decision
1. **Art 66 term:** keep 12-year (continuity + German statutory model) or move to
   the 9-year EU constitutional norm with explicit 1/3 rotation (first-pass §3d)?
2. **Art 66 appointment:** is pure NA-2/3 election (56 % EUw, but the 2010 failure
   mode) sufficient with staggering, or add a judicial/cross-branch nomination gate?
3. **Art 63:** retain NA-2/3-elected Prosecutor General (against baseline §5b) or
   relocate the office to a judicial-accountability design?
4. **Art 61:** constitutionalise the judicial retirement age (abuse-resistance,
   37.8 % EUw) or keep "set by law" (58.2 % EUw plurality)?
5. **Arts 65/66/68:** constitutionalise a closed CC-removal-grounds list, or leave
   it to the cardinal Act?
6. **Art 67:** add **ex-ante treaty review** (`CONPOW_6` 30.4 % EUw, rising, zero
   removals ever — SI/CZ/SK/FR/BG/LT) and/or **dissent-opinion publication**
   (`CONCOPW_4`; first-pass open Q6) — both first-pass-flagged, neither in SKELETON.

### Coding gaps (untestable here — governed by the first-pass file)
Constitutional-supremacy clause (Art 3); the legal profession / bar (Art 64); the
CC **appointment supermajority** and **term staggering** (Art 66 — the genuine
abuse levers); the *Verfassungsbeschwerde*-style individual complaint (Art 68 —
`AMPARO` codes only the Latin-American writ); the "CC jurisdiction *continues*
during emergency" principle (Art 89 — `CONPOW_5` codes only an enumerated power);
the 15-justice **count** (Art 65); Sweden-style **case-allocation** functional
independence and the **jurisdiction-floor / anti-stripping** clause (first-pass
§3e/§3g/§5b — Bulgaria Art 149, Germany Art 93), neither of which CCP codes.

Pass-2 research 07 complete: the-judiciary-and-constitutional-court

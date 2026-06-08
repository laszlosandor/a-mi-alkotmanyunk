# Topic 02 — Fundamental Rights and Freedoms (pass 2)

*Quantitative complement to `research/topics/fundamental-rights-and-freedoms.md`.*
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
denominator the topic-01 and topic-03 pass-2 files use.

Three pools are tracked, derived from `research/country-weights.md`: **EU** (the
26 members = top-26 by composite score), **nEU** (the 20 non-EU democracies in
ranks 27–50), **cand** (4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

Most variables are `1 = Yes / 2 = No` with `90 = left to ordinary law`,
`96 = other`, `97 = unable to determine`, `98 = not specified`; richer schemes
(capital punishment, torture, censorship, extradition, official religion) are
noted per variable in §1. Rates count only the substantive "adopted" value(s);
`90/96/97/98/NA` fall into the denominator but not the numerator.

**Two coding caveats dominate this topic.**

1. **The anchor article has no variable.** CCP v5 codes **no `[DIGNITY]`
   variable.** Human dignity — SKELETON Article 7, the spine of the whole rights
   chapter (Germany Art 1, the first-pass §1.1 model) — is **simply not measured.**
   Neither is the **proportionality / essential-content limitation clause**
   (Article 24; first-pass §1.15, "the single most durable rights-protection
   mechanism in the corpus"), the **data-protection right** (Article 12; first-pass
   §1.6), **journalistic-source protection or public-broadcasting independence**
   (Article 14), or **good administration** (Article 23). The most load-bearing,
   most modern, and most abuse-resistant choices in Part II are therefore
   **CCP-invisible**, and the §4 verdicts for those articles rest on the
   first-pass qualitative record, not on a number. This is the single most
   important fact in this file.

2. **Subjective-right vs state-duty register.** As in topic 03, CCP codes most
   variables as "does the constitution provide a **right** to X?" Where a text
   frames the same content as a duty/objective, CCP records `96`, not `1`. This
   bites less here than in topic 03 (civil-political rights are normally written
   as subjective rights), but it explains several Hungarian `96`/`98` codes
   (e.g. `COUNS`, `JURY`, capital punishment).

Articles **18, 19, 30, 31** are dual-tagged with `social-and-economic-rights`
and were fully quantified in `social-and-economic-rights-pass2.md`. They are
**not recomputed** here; §4 cites that file's cells and adds only the
civil-rights lens (forced labour for Art 19; the property guarantee for Art 18).

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). Sections used: **Citizens**
(duties, 118), **Criminal Procedures** (119–126), **Rights → Citizenship**
(127–128), **Rule of Law Principles** (129–130), **Information** (130–131),
**Religion** (131–133), **Civil and Political** (143–148), **Media and
Communications** (151), **Race, Ethnicity, and Language** (153–154).

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[LANG]` | v655 | Race/Ethnicity/Language (153) | 1 official / 2 national / 3 both / 4 govt-business / 5 none | 5 |
| `[LANGPROT]` | v658 | Race/Ethnicity/Language (155) | 1 protects / 2 No / 3 requires neutrality | 5 |
| `[ETHINCL]` | v652 | Race/Ethnicity/Language (153) | 1 Yes / 2 No (national integration of ethnic communities) | 5 |
| `[NAT]` | v538 | Citizenship (127) | 1 nationals / 2 citizens / 3 subjects / 4 both / 5 none | 6, 33 |
| `[NATCIT]` | v543 | Citizenship (127) | 1 Yes / 2 No (provides for naturalization) | 6, 33 |
| `[CITREV_1..4]` | v546 | Citizenship (127–128) | checkboxes: revoke-on-other-citizenship / on-crime / on-foreign-service / **expressly irrevocable** | 33 |
| `[CITREN]` | v547 | Citizenship (128) | 1 Yes / 2 No (right to renounce) | 33 |
| `[CITDEP]` | v548 | Citizenship (128) | 1 may deport / 2 **explicitly denied** | 33, 34 |
| `[RESENEX]` | v549 | Citizenship (128) | 1 entry / 2 exit / 3 both / 4 neither (border restriction) | 17 |
| `[INALRGHT]` | v620 | Civil and Political (147) | 1 Yes / 2 No (certain rights inalienable/inviolable) | 7, 24 |
| `[DEVLPERS]` | v621 | Civil and Political (147) | 1 Yes / 2 No (free development of personality) | 7 |
| `[EQUAL]` | v552 | Rule of Law (129) | 1 Yes / 2 No (equality before law / non-discrimination) | 8 |
| `[EQUALGR_1..16]` | v553 | Rule of Law (129–130) | checkboxes: gender, nationality, origin, race, language, religion, **sexual orientation (7)**, **age (8)**, **disability (9)**, colour, creed, social status, property, tribe, party, parentage | 8 |
| `[BINDING]` | v558 | Rule of Law (130) | 1 Yes / 98 NS (rights bind private parties — horizontal effect) | 24 |
| `[RULELAW]` | v551 | Rule of Law (129) | 1 Yes / 2 No (rule-of-law / Rechtsstaat statement) | 24, 3 |
| `[LIFE]` | v604 | Civil and Political (143) | 1 Yes / 2 No (right to life) | 9 |
| `[SLAVE]` | v605 | Civil and Political (143) | 1 univ. / 2 except-war / 3 other-exc / 4 allowed (forced labour) | 19 |
| `[TORTURE]` | v606 | Civil and Political (143) | 1 univ. / 2 except-war / 3 for-confessions / 4 allowed | 9 |
| `[CRUELTY]` | v607 | Civil and Political (144) | 1 univ. / 2 except-war / 3 allowed (cruel/inhuman/degrading) | 9 |
| `[CAPPUN]` | v519 | Criminal Procedures (122) | 1 univ. prohibited / 2 except-war / 3 allowed / 90 / 98 | 9 |
| `[CORPPUN]` | v520 | Criminal Procedures (122) | 1 univ. / 2 except-war / 3 allowed (corporal punishment) | 9 |
| `[HABCORP]` | v515 | Criminal Procedures (121) | 1 Yes / 2 No (habeas corpus / no arbitrary restraint) | 10 |
| `[PREREL]` | v514 | Criminal Procedures (120) | 1 Yes / 2 No (pre-trial release / bail) | 10 |
| `[FALSEIMP]` | v524 | Criminal Procedures (124) | 1 Yes / 2 No (redress for false imprisonment / judicial error) | 10, 20 |
| `[PRIVACY]` | v608 | Civil and Political (144) | 1 Yes / 2 No (privacy of person/home/correspondence) | 11 |
| `[FREEREL]` | v564 | Religion (132) | 1 Yes / 2 No (freedom of religion) | 13 |
| `[OPINION]` | v610 | Civil and Political (145) | 1 Yes / 2 No (freedom of opinion/thought/conscience) | 13 |
| `[OFFREL]` | v562 | Religion (131) | 1 national religion / 2 special treatment / 3 **forbidden/secular** / 90 / 98 | 13 |
| `[SEPREL]` | v567 | Religion (133) | 1 Yes / 2 No (explicit separation of church and state) | 13 |
| `[NOMIL]` | v622 | Civil and Political (148) | 1 Yes / 2 No (conscientious objection to military service) | 13 |
| `[EXPRESS]` | v611 | Civil and Political (145) | 1 Yes / 2 No (freedom of expression/speech) | 14 |
| `[PRESS]` | v615 | Civil and Political (146) | 1 Yes / 2 No / 90 (freedom of the press) | 14 |
| `[CENSOR]` | v614 | Civil and Political (145) | 1 prohibited / 2 only-exceptional / 3 No (censorship) | 14 |
| `[GOVMED]` | v637 | Media and Communications (151) | 1 must-operate-all / 2 may-operate / 3 cannot-operate | 14 |
| `[MEDMARK_1,3]` | v638 | Media and Communications (151) | checkboxes: no-monopoly / pluralism | 14 |
| `[INFOACC]` | v559 | Information (130) | 1 Yes / 2 No (right to access government files) | 23, 14 |
| `[PETITION]` | v612 | Civil and Political (145) | 1 Yes / 2 No (right of petition) | 23 |
| `[ASSEM]` | v618 | Civil and Political (146) | 1 Yes / 2 No (freedom of assembly) | 15 |
| `[ASSOC]` | v619 | Civil and Political (147) | 1 Yes / 2 No (freedom of association) | 16 |
| `[JOINTRDE]` | v575 | Economic Rights (135) | 1 Yes / 2 No / 90 (trade-union freedom) | 16, 27 |
| `[FREEMOVE]` | v609 | Civil and Political (144) | 1 Yes / 2 No (freedom of movement) | 17 |
| `[FAIRTRI]` | v525 | Criminal Procedures (124) | 1 Yes / 2 No (right to a fair trial) | 20 |
| `[PUBTRI]` | v527 | Criminal Procedures (124) | 1 Yes / 2 No (public trials) | 20 |
| `[SPEEDTRI]` | v526 | Criminal Procedures (124) | 1 Yes / 2 No (speedy / reasonable-time trial) | 20 |
| `[COUNS]` | v534 | Criminal Procedures (126) | 1 Yes / 2 No (right to counsel) | 20 |
| `[COUNSCOS]` | v535 | Criminal Procedures (126) | 1 Yes / 2 No (counsel at state expense; cond. COUNS=1) | 20 |
| `[EXAMWIT]` | v522 | Criminal Procedures (123) | 1 evidence / 2 witnesses / 3 both / 4 neither | 20 |
| `[RGHTAPP]` | v517 | Criminal Procedures (121) | 1 Yes / 2 No / 98 (right to appeal) | 20 |
| `[DUEPROC]` | v521 | Criminal Procedures (123) | 1 Yes / 2 No (explicit due process) | 20 |
| `[JURY]` | v509 | Criminal Procedures (119) | 1 Yes / 2 No (jury / citizen participation) | 20 |
| `[WOLAW]` | v516 | Criminal Procedures (121) | 1 Yes / 2 No (nulla poena sine lege) | 21 |
| `[EXPOST]` | v523 | Criminal Procedures (123) | 1 Yes / 2 No (ex post facto prohibited) | 21 |
| `[PRESINOC]` | v528 | Criminal Procedures (125) | 1 Yes / 96 / 98 (presumption of innocence) | 21 |
| `[DOUBJEP]` | v532 | Criminal Procedures (125) | 1 Yes / 2 No (double jeopardy prohibited) | 21 |
| `[MIRANDA]` | v533 | Criminal Procedures (125) | 1 Yes / 2 No (right to silence / no self-incrimination) | 21 |
| `[INTRGHT_1,4,5]` | v616 | Civil and Political (146) | checkboxes: UDHR / **ECHR** / ICCPR named in text | 24 |
| `[ASYLUM]` | v623 | Civil and Political (148) | 1 Yes / 2 No (asylum / refugee / stateless protection) | 35, 34 |
| `[EXCRIM]` | v512 | Criminal Procedures (120) | 1 allows / 2 prohibits / 3 conditional (extradition) | 35 |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; revisited in §4/§6):

- **Human dignity** (Article 7) — **no variable.** The proxies `INALRGHT`
  (rights inviolable) and `DEVLPERS` (free development of personality) touch
  adjacent ground but neither measures a dignity clause. The chapter's anchor is
  invisible.
- **Proportionality + essential-content limitation clause** (Article 24) — **no
  variable.** `INALRGHT` flags whether *some* rights are singled out as
  inviolable; it does not capture the four-part test or the
  *Wesensgehaltgarantie*.
- **Data protection / informational self-determination** (Article 12) — **no
  variable.** `PRIVACY` is the nearest proxy and conflates home, correspondence,
  and data.
- **Source protection and public-broadcasting independence** (Article 14) —
  uncoded; `GOVMED`/`MEDMARK` measure only state media operation and abstract
  market principles.
- **Right to good administration** (Article 23, the EU-CFR-41 limb) — **no
  variable.** `PETITION` covers only the petition limb.
- **Specialized commissioners** (Article 84) — lives in CCP's **Regulatory and
  Oversight Bodies → Human Rights / Ombudsman** block (codebook p. 110–112),
  quantified in `ombudsman-and-oversight-bodies-pass2.md`; not recomputed here.
- **Electoral/suffrage rights** (Article 22) — coded in CCP's **Elections →
  Suffrage** block (codebook p. 102), quantified in
  `elections-and-referenda-pass2.md`; not recomputed here.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the EU-26;
`nEU` (n = 20) and `cand` (n = 4) are raw. `HU` = Hungary's coded value (raw
code; `96` = "other", `98` = not specified).

### 2a. Equality and the anchor (Articles 7, 8)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Equality before law / non-discrimination (`EQUAL`=1) | 91% | 100% | **100%** | 85% | 100% | 1 |
| └ ground: gender (`EQUALGR_1`=1) | 79% | 88% | **88%** | 60% | 100% | 1 |
| └ ground: race (`EQUALGR_4`=1) | 69% | 69% | **68%** | 50% | 100% | 1 |
| └ ground: religion (`EQUALGR_6`=1) | 62% | 65% | **64%** | 40% | 100% | 1 |
| └ ground: language (`EQUALGR_5`=1) | 36% | 50% | **49%** | 20% | 75% | 1 |
| └ ground: social status (`EQUALGR_12`=1) | 44% | 46% | **43%** | 25% | 50% | 1 |
| └ ground: political party/opinion (`EQUALGR_15`=1) | 28% | 31% | **31%** | 10% | 25% | 0 |
| └ ground: disability (`EQUALGR_9`=1) | 20% | 27% | **28%** | 20% | 25% | 1 |
| └ ground: age (`EQUALGR_8`=1) | 12% | 8% | **8%** | 20% | 25% | 0 |
| └ ground: **sexual orientation** (`EQUALGR_7`=1) | 4% | 8% | **8%** | 5% | 0% | 0 |
| Certain rights inalienable/inviolable (`INALRGHT`=1) | 58% | 73% | **73%** | 45% | 100% | 1 |
| Free development of personality (`DEVLPERS`=1) | 16% | 27% | **26%** | 0% | 50% | 2 |
| Rights bind private parties — horizontal effect (`BINDING`=1) | 25% | 15% | **15%** | 15% | 25% | 98 |

The general equality clause is **the single most universal provision in the
entire topic** (`EQUAL` 100% EUw). The enumerated-grounds *list*, by contrast,
thins out fast: only **gender, race, religion** clear 60% EUw; **language** and
**social status** sit near 45%; and the three grounds the SKELETON adds at the
modern edge — **sexual orientation 8% EUw, age 8% EUw, disability 28% EUw** — are
small minorities in the *coded* pool (see §4 Art 8, and the first-pass §6.5
forward-signalling argument). **Gender identity is not a CCP category at all.**
EU states coding sexual orientation explicitly (`EQUALGR_7`, only 2): Portugal,
Sweden — exactly the two the first-pass file names.

### 2b. Life, integrity, torture, death penalty (Article 9)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to life (`LIFE`=1) | 70% | 69% | **70%** | 70% | 100% | 1 |
| Torture prohibited — any (`TORTURE`∈1,2,3) | 73% | 62% | **60%** | 55% | 100% | 1 |
| Cruel/inhuman/degrading prohibited — any (`CRUELTY`∈1,2) | 76% | 65% | **64%** | 65% | 100% | 1 |
| Death penalty abolished — incl. except-war (`CAPPUN`∈1,2) | 34% | 69% | **70%** | 25% | 75% | 96 |
| └ death penalty **universally** abolished (`CAPPUN`=1) | 28% | 62% | **62%** | 20% | 75% | 96 |

The torture/inhuman-treatment prohibitions and the right to life are
**well-supported and ECHR-aligned** (first-pass §1.3). The decisive cell is
**death-penalty abolition: 70% EUw** vs only 25% in the non-EU pool — abolition
is a distinctively **European** constitutional commitment (Protocols 6/13 ECHR,
EU-CFR Art 2). **Hungary codes `CAPPUN=96`**: its abolition runs through
right-to-life jurisprudence, not a clean constitutional bar, so SKELETON Art 9's
flat "the death penalty is prohibited" is *cleaner than and an improvement on*
the Hungarian baseline, and lands on the 62% EUw modal value.

### 2c. Liberty, privacy, movement (Articles 10, 11, 17)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Habeas corpus / no arbitrary restraint (`HABCORP`=1) | 76% | 92% | **92%** | 85% | 100% | 1 |
| Pre-trial release / bail (`PREREL`=1) | 32% | 27% | **26%** | 55% | 75% | 2 |
| Redress for false imprisonment / judicial error (`FALSEIMP`=1) | 36% | 46% | **45%** | 45% | 100% | 1 |
| Right of privacy — person/home/corresp. (`PRIVACY`=1) | 80% | 85% | **84%** | 65% | 100% | 1 |
| Freedom of movement (`FREEMOVE`=1) | 81% | 73% | **72%** | 80% | 100% | 1 |
| Border entry/exit restriction noted (`RESENEX`∈1–3) | 10% | 12% | **11%** | 10% | 0% | 4 |

`HABCORP` (92% EUw) and `PRIVACY` (84% EUw) are anchor-grade. SKELETON Art 10's
"prompt judicial review … informed of reasons … legal assistance" maps onto the
habeas cluster. Note SKELETON does **not** constitutionalise a bail/`PREREL`
rule (26% EUw, and Hungary codes `=2`) — correctly, this is a low-EU,
higher-non-EU (55%) provision better left to procedure.

### 2d. Conscience, religion, belief (Article 13)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Freedom of religion (`FREEREL`=1) | 86% | 92% | **92%** | 85% | 100% | 1 |
| Freedom of opinion/thought/conscience (`OPINION`=1) | 76% | 77% | **78%** | 70% | 100% | 1 |
| Explicit separation of church and state (`SEPREL`=1) | 30% | 38% | **37%** | 35% | 100% | 1 |
| National religion **forbidden / secular** (`OFFREL`=3) | 26% | 31% | **32%** | 25% | 100% | 3 |
| Official/national religion or special treatment (`OFFREL`∈1,2) | 24% | 19% | **20%** | 30% | 0% | 3 |
| Conscientious objection to military service (`NOMIL`=1) | 24% | 42% | **43%** | 15% | 75% | 1 |

`FREEREL` and `OPINION` are near-universal. The **non-establishment / neutrality**
choice SKELETON Art 13 makes (`OFFREL`=3, and Hungary itself codes 3) is the
*plurality* EU position (32% EUw secular-forbidden vs 20% EUw establishment) but
not a majority: 5 EU states still code an official or specially-treated religion
(first-pass §1.8 names Denmark, Greece). Crucially, **explicit separation
language (`SEPREL`) is only 37% EUw** — the EU norm is *neutrality without a
declamatory "wall of separation"*, which is exactly SKELETON Art 13's register
("the State is neutral … does not establish any"). Conscientious objection (43%
EUw, and HU=1) is a defensible-minority add the first-pass §1.8 recommends.

### 2e. Expression, media, information, petition (Articles 14, 23)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Freedom of expression/speech (`EXPRESS`=1) | 87% | 88% | **88%** | 80% | 100% | 1 |
| Freedom of the press (`PRESS`=1) | 60% | 65% | **64%** | 50% | 75% | 1 |
| Censorship prohibited (`CENSOR`=1) | 28% | 58% | **56%** | 45% | 75% | 3 |
| └ prohibited or only-exceptional (`CENSOR`∈1,2) | 39% | 62% | **60%** | 50% | 100% | 3 |
| Right of petition (`PETITION`=1) | 58% | 81% | **79%** | 60% | 100% | 1 |
| Right to access government information (`INFOACC`=1) | 40% | 42% | **41%** | 30% | 100% | 1 |
| State **cannot** operate media (`GOVMED`=3) | 0% | 0% | **0%** | 0% | 0% | 98 |
| Media-pluralism principle (`MEDMARK_3`=1) | 6% | 0% | **0%** | 0% | 0% | 0 |
| Media no-monopoly principle (`MEDMARK_1`=1) | 9% | 12% | **12%** | 10% | 0% | 0 |

Expression (88% EUw), press (64%), and **censorship prohibition (56% EUw)** are
all squarely supported. **Hungary codes `CENSOR=3` (no prohibition)** — so
SKELETON Art 14's flat "there shall be no prior censorship" is again an
*improvement on the Hungarian baseline* and matches the 56% EUw norm. **But the
modern media limbs of Art 14 are essentially uncoded or vanishingly rare:** no
constitution in the pool bars state media operation (`GOVMED`=3 at 0%), and
explicit **media-pluralism (0% EUw) and no-monopoly (12% EUw) principles** are
the rarest provisions in the topic. Public-broadcasting independence and
journalistic-source protection have **no variable at all** (§1 gap). SKELETON
Art 14's media-pluralism / source-protection / public-broadcasting sentences are
thus **ahead of the coded field** — defensible on first-pass §1.7 (Portugal
Arts 38–40, Sweden) and on the abuse-resistance rationale, but not on prevalence.

### 2f. Assembly, association (Articles 15, 16)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Freedom of assembly (`ASSEM`=1) | 86% | 92% | **92%** | 75% | 100% | 1 |
| Freedom of association (`ASSOC`=1) | 86% | 88% | **88%** | 75% | 100% | 1 |
| Trade-union freedom (`JOINTRDE`=1) | 70% | 77% | **77%** | 65% | 100% | 1 |

All three anchor-grade. (`JOINTRDE` is shared with Art 27 / topic 03.) SKELETON
Art 15's "notification not permission" and Art 16's "dissolution only by
judicial decision" are textual refinements CCP does not separately code, but the
underlying freedoms are near-universal.

### 2g. Fair trial and criminal-procedure guarantees (Articles 20, 21)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to a fair trial (`FAIRTRI`=1) | 50% | 38% | **38%** | 40% | 75% | 1 |
| Public trial (`PUBTRI`=1) | 64% | 73% | **73%** | 55% | 100% | 1 |
| Speedy / reasonable-time trial (`SPEEDTRI`=1) | 50% | 46% | **47%** | 60% | 50% | 1 |
| Right to counsel (`COUNS`=1) | 68% | 62% | **60%** | 60% | 100% | 96 |
| └ counsel at state expense (`COUNSCOS`=1) | 30% | 12% | **11%** | 40% | 75% | 99 |
| Examine evidence/witnesses — any (`EXAMWIT`∈1–3) | 30% | 12% | **12%** | 20% | 25% | 4 |
| Right to appeal (`RGHTAPP`=1) | 32% | 42% | **42%** | 25% | 100% | 98 |
| Explicit due process (`DUEPROC`=1) | 21% | 4% | **3%** | 25% | 0% | 2 |
| Jury / citizen participation (`JURY`=1) | 16% | 31% | **31%** | 30% | 25% | 96 |
| Nulla poena sine lege (`WOLAW`=1) | 64% | 77% | **77%** | 65% | 100% | 2 |
| Ex post facto prohibited (`EXPOST`=1) | 75% | 73% | **73%** | 65% | 100% | 1 |
| Presumption of innocence (`PRESINOC`=1) | 69% | 58% | **56%** | 40% | 100% | 1 |
| Double jeopardy prohibited (`DOUBJEP`=1) | 49% | 38% | **39%** | 40% | 100% | 1 |
| Right to silence / no self-incrimination (`MIRANDA`=1) | 50% | 35% | **34%** | 60% | 100% | 2 |

The criminal-procedure cluster is **convergent but individually granular** —
"fair trial" as a *named* right (`FAIRTRI`) is only 38% EUw because many EU
texts spell out the *components* (public trial 73%, nulla poena 77%, ex post
facto 73%, presumption of innocence 56%, counsel 60%) rather than the umbrella
phrase. SKELETON Art 20 sensibly bundles the umbrella *and* the components.
Two hostile-witness facts on the **Hungarian baseline**: HU codes **`WOLAW=2`**
(no explicit nulla poena), **`MIRANDA=2`** (no right to silence), `COUNS=96`,
`RGHTAPP=98`, `EXAMWIT=4` (neither) — i.e. the 2011 Fundamental Law is **thinner
on procedural guarantees than the EU norm**, and SKELETON Arts 20–21 *add* the
missing nulla-poena, silence, counsel, witness-examination, and appeal limbs.
`DUEPROC` (the US-style phrase) is correctly **absent** from SKELETON: 3% EUw, a
common-law idiom the continental pool does not use.

### 2h. Citizenship, foreigners, asylum (Articles 6, 33, 34, 35)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Provides for naturalization (`NATCIT`=1) | 56% | 31% | **30%** | 60% | 25% | 96 |
| Right to renounce citizenship (`CITREN`=1) | 24% | 12% | **11%** | 20% | 50% | 98 |
| Citizenship **expressly irrevocable** (`CITREV_4`=1) | 16% | 23% | **22%** | 5% | 50% | 1 |
| Revoke on acquiring other citizenship (`CITREV_1`=1) | 17% | 15% | **16%** | 20% | 0% | 0 |
| Revoke on conviction of a crime (`CITREV_2`=1) | 6% | 0% | **0%** | 10% | 0% | 0 |
| Govt **may not** deport citizens/residents (`CITDEP`=2) | 40% | 23% | **23%** | 30% | 75% | 2 |
| Asylum / refugee / stateless protection (`ASYLUM`=1) | 41% | 54% | **53%** | 20% | 100% | 1 |
| Extradition prohibited or conditional (`EXCRIM`∈2,3) | 36% | 62% | **61%** | 20% | 50% | 3 |

`CITREV_4` (**citizenship expressly irrevocable / no deprivation of birthright
citizenship**) is 22% EUw, and **Hungary already codes it `=1`**; SKELETON Art
33's "no citizen by birth may be deprived of citizenship without consent" lands
on that minority-but-durable value. Asylum (53% EUw) and **the
no-extradition-of-nationals / political-offence rule (`EXCRIM` 61% EUw)** are
distinctively EU commitments (both ~3× the non-EU rate); SKELETON Arts 34–35 are
well within them. `NATCIT` shows the register caveat: 30% EUw "provides for
naturalization" looks low only because Hungary and many EU texts code the
naturalization reference as `96` ("general reference to acquisition of
citizenship"), not `1`.

### 2i. Official and recognized languages (Article 5)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Official/national language specified (`LANG`∈1,3) | 56% | 62% | **61%** | 30% | 100% | 1 |
| Protection of different languages (`LANGPROT`=1) | 43% | 54% | **53%** | 40% | 75% | 1 |
| National integration of ethnic communities (`ETHINCL`=1) | 23% | 35% | **35%** | 25% | 75% | 1 |

Naming an official language (61% EUw) and **protecting minority languages (53%
EUw)** are both majority-or-plurality EU practice, and **Hungary codes `=1` on
all three.** SKELETON Art 5 (Hungarian official + nationality languages
protected + sign language recognised) sits on the EU-modal pattern; sign-language
recognition specifically is a modern add CCP does not separately code.

---

## 3. Provision durability (chronology evidence)

Method mirrors topic 03: for every `cowcode`, each variable's values were walked
in `year` order across all coded country-years (1789–2023); rows coded
`90/96/97/98/99/NA` were skipped; consecutive identical states were collapsed; an
**adopt→explicit-deny transition counts as a repeal**. Transitions inside the
*same* `systid` as the country's currently-in-force constitution are tagged
**(W)** — a genuine within-system amendment-out, the strongest fragility signal.

### 3a. Stability within the currently-in-force constitution (adopters only)

Of in-force constitutions that adopt a provision, how many ever changed it
across amendments of their *present* system:

| Provision | in-force adopters | changed within current system |
|---|---:|---:|
| Freedom of expression (`EXPRESS`) | 174 | 0 |
| Freedom of religion (`FREEREL`) | 171 | 0 |
| Freedom of assembly (`ASSEM`) | 173 | 0 |
| Freedom of association (`ASSOC`) | 171 | 0 |
| Freedom of movement (`FREEMOVE`) | 162 | 0 |
| Right of privacy (`PRIVACY`) | 161 | 0 |
| Habeas corpus (`HABCORP`) | 152 | 0 |
| Cruel/inhuman treatment prohibited (`CRUELTY`) | 152 | 0 |
| Torture prohibited (`TORTURE`) | 146 | 0 |
| Right to life (`LIFE`) | 141 | 0 |
| Equality (`EQUAL`) | 182 | 0 |
| Freedom of opinion/conscience (`OPINION`) | 152 | 0 |
| Ex post facto prohibited (`EXPOST`) | 150 | 0 |
| Presumption of innocence (`PRESINOC`) | 138 | 0 |
| Nulla poena sine lege (`WOLAW`) | 127 | 0 |
| Right to counsel (`COUNS`) | 136 | 0 |
| Trade-union freedom (`JOINTRDE`) | 141 | 0 |
| Right of petition (`PETITION`) | 115 | 0 |
| Some rights inalienable (`INALRGHT`) | 116 | 1 (South Korea) |
| Censorship prohibited (`CENSOR`) | 78 | 1 (South Korea) |
| Conscientious objection (`NOMIL`) | 48 | 1 (Moldova) |
| Provides naturalization (`NATCIT`) | 111 | 1 (United Kingdom) |
| Public trial (`PUBTRI`) | 127 | 0 |
| Death penalty abolished (`CAPPUN`∈1,2) | 67 | 0 |
| Asylum (`ASYLUM`) | 82 | 0 |

**Read-out: the civil, political, religious, and criminal-procedure rights in
this topic are the most within-system-durable provisions in the whole project.**
Across ~45 variables, the within-current-system flip count is **0 for almost
everything** and never exceeds 1. Among the EU-26 specifically, **zero**
within-system repeals were detected for any in-scope variable (the four singletons
above are South Korea, Moldova, and a UK/`NATCIT` recode). Once a European
democracy writes these rights, it does not amend them out.

### 3b. Modern (post-1990) removals among peer systems (hostile-witness)

Walking the peer pool (EU + nEU + cand) for adopt→deny transitions since 1990:

- **No genuine within-system (W) repeal of a substantive civil/political right
  occurs in any EU state.** The handful of (W) peer flips found are
  re-classifications, not withdrawals: `PUBTRI` Ireland 2001 (W), `PRIVACY`
  United States 1992 (W), and three `NATCIT` recodes — **Netherlands 2002 (W),
  Luxembourg 2008 (W), Malta 2000 (W)** (naturalization reference reworded; all
  three still naturalize citizens).
- **`NATCIT` is the one variable that mechanically reaches the ≥3-peer-system
  bar** (NL 2002, LU 2008, MT 2000, all within-system). Per the hostile-witness
  rule it is surfaced as a flip-flop *trigger* for Articles 6/33 — but every case
  is a wording/coding shift in how naturalization is referenced, not a removal of
  the naturalization route, so it is precedent about drafting register, not about
  substance.
- All **other** post-1990 peer "repeals" are **total-rewrite coding transitions
  at the adoption of the current constitution** — overwhelmingly the **Poland
  pre-1997 artifact** (Poland 1992 appears as a "repeal" for `PRESS`, `HABCORP`,
  `PETITION`, `INALRGHT`, `COUNS`, `SEPREL`, `OPINION`, `FREEREL`, … because
  CCP's coding of the interim 1992 "Little Constitution" precedes the 1997 text),
  plus Spain 1992, Bulgaria 1991, Lithuania 1992, Ukraine 1996, France 1995
  (`EXPOST`). None is a within-system amendment-out. As in topics 01 and 03, raw
  modern-repeal totals are **regime-replacement noise**, not fragility of the
  provision.

### 3c. All-time repeal counts (context, not verdict)

The largest all-time adopt→deny totals are `WOLAW` 67, `HABCORP` 61, `PRESS` 58,
`INALRGHT` 53, `PUBTRI` 49, `OPINION` 49, `EXPOST` 42, `PRIVACY` 42, `PETITION`
40, `EXPRESS` 40 — all dominated by 19th-century Latin-American and
interwar/communist regime replacements. `TORTURE`, `CRUELTY`, `PRESINOC`,
`BINDING`, and the disability/sexual-orientation grounds (`EQUALGR_9`,
`EQUALGR_7`) have **zero all-time repeals** (the first three partly because their
coding schemes have no clean "No" value). **No in-scope provision is a
contentious flip-flop in the decision-relevant sense** (≥3 within-current-system
modern peer removals); the only variable touching the bar is `NATCIT` (§3b),
which is a re-classification.

### 3d. What is spreading (post-1990 net additions)

| Provision | countries adding post-1990 |
|---|---:|
| Right to access government information (`INFOACC`) | **+63** |
| Rule-of-law statement (`RULELAW`) | +53 |
| Right to life (`LIFE`) | +49 |
| Right to a fair trial (`FAIRTRI`) | +46 |
| Freedom of movement (`FREEMOVE`) | +44 |
| Right to counsel (`COUNS`) | +41 |
| Protection of languages (`LANGPROT`) | +41 |
| Speedy trial (`SPEEDTRI`) | +40 |
| Freedom of the press (`PRESS`) | +38 |
| Trade-union freedom (`JOINTRDE`) | +38 |
| **Disability as a discrimination ground (`EQUALGR_9`)** | +38 |
| Habeas corpus (`HABCORP`) | +36 |
| Ex post facto prohibited (`EXPOST`) | +35 |
| Some rights inalienable (`INALRGHT`) | +34 |
| Right of petition (`PETITION`) | +32 |
| Privacy (`PRIVACY`) | +29 |
| Double jeopardy (`DOUBJEP`) | +28 |
| Censorship prohibited (`CENSOR`) | +28 |
| Right to silence (`MIRANDA`) | +27 |
| Conscientious objection (`NOMIL`) | +19 |
| **Sexual orientation as a ground (`EQUALGR_7`)** | +7 |

`INFOACC` (right to government information, SKELETON Art 23/14) is **the
fastest-spreading provision in this topic** (+63 since 1990), echoing the
data-protection / transparency trend topic 03 saw in the environment clause. The
criminal-procedure guarantees Hungary's baseline *lacks* (`COUNS` +41, `SPEEDTRI`
+40, `MIRANDA` +27, `DOUBJEP` +28) are all on strong upward trajectories —
i.e. SKELETON Arts 20–21 move *with* the modern wave, not against it. Disability
(+38) is rising fast; **sexual orientation (+7) is rising but remains the rarest
ground** (§2a, §4 Art 8).

---

## 4. SKELETON design check

Scope: the 26 articles tagged `fundamental-rights-and-freedoms`. Verdict scale
(per `_TEMPLATE.md` §5): **Mainstream** ≥50% EUw + stable; **Defensible
minority** 20–50% EUw + durable where adopted; **Outlier** <20% EUw OR repealed
in ≥3 peer systems. Every cell points to a §2/§3 number. Articles **18, 19, 30,
31** defer to `social-and-economic-rights-pass2.md` §4.

### Article 5 — Official and recognized languages

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Hungarian is the official language | `LANG` 61% EUw (2i) | 0 within-system flips (3a) | **Mainstream.** |
| Protects nationality / minority languages | `LANGPROT` 53% EUw; `ETHINCL` 35% EUw (2i) | +41 spreading (3d) | **Mainstream / Defensible** — majority EU, rising; HU already codes `=1`. |
| Recognizes Hungarian Sign Language | no CCP code | — | **Not testable** — modern add (Austria 2005 precedent, first-pass §9.7). |

### Article 6 — Citizenship (basic principles)

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Protection against arbitrary deprivation | `CITREV_4` 22% EUw (2h); HU=1 | durable where adopted (3a) | **Defensible minority** — under half code it explicitly, but durable and Hungary already has it. |
| Naturalization under conditions of law | `NATCIT` 30% EUw — understated by `96` register (2h) | `NATCIT` is the lone ≥3-peer within-system recode: NL/LU/MT (3b) | **Defensible minority.** *Hostile-witness:* `NATCIT` is the one variable hitting the flip-flop trigger — but as wording reclassification, not removal (§3b). |
| State protects citizens abroad | no CCP code | — | **Not testable** (diplomatic-protection clause; first-pass-style). |

### Article 7 — Human dignity

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Dignity inviolable; all rights flow from it (Germany Art 1 model) | **NO CCP VARIABLE** (§0, §1 gap) | — | **Not testable — the chapter anchor is invisible to CCP.** First-pass §1.1/§4.1 documents Germany Art 1 as the *longest-track-record, never-repealed* rights provision in the corpus (75 yrs, 60+ amendments, *Ewigkeitsklausel*-protected). Proxies: `INALRGHT` 73% EUw (rights inviolable) is mainstream and durable; `DEVLPERS` 26% EUw is a defensible-minority companion HU does not use. The verdict rests on the qualitative record, which is maximally strong. |

### Article 8 — Equality and non-discrimination

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Equality before the law | `EQUAL` 100% EUw (2a) | 182 adopters / 0 within-system flips (3a) | **Mainstream** — the most universal provision in the topic. |
| Grounds: sex, race, religion, language, opinion, origin, property, birth, social condition | gender 88%, race 68%, religion 64%, language 49%, social status 43% EUw (2a) | stable/rising (3d) | **Mainstream** for the core grounds. |
| Ground: **disability** | `EQUALGR_9` 28% EUw (2a) | **+38 spreading** (3d) | **Defensible minority, strongly rising.** HU=1. |
| Ground: **age** | `EQUALGR_8` 8% EUw (2a) | — | **Outlier on prevalence** (<20% EUw), but harmless and Finland-backed (first-pass §1.2). Surface, not remove. |
| Ground: **sexual orientation** | `EQUALGR_7` **8% EUw** (2a) | +7 spreading; 0 repeals (3c/3d) | **Outlier on prevalence** (<20% EUw; only PT, SE code it). *Surface per hostile-witness rule.* First-pass §6.5/§9.1 makes the deliberate forward-signalling case (settled ECtHR law); this is a values choice the data flags but does not settle. |
| Ground: **gender identity** | **no CCP category** (§1 gap) | — | **Not testable** — beyond the coded field entirely; first-pass §9.1 already flags it as the most contested grounds choice. |
| Men and women have equal rights | `EQUALGR_1` 88% EUw (2a) | stable (3a) | **Mainstream.** |

### Article 9 — Life, integrity, torture, death penalty

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Right to life and integrity | `LIFE` 70% EUw (2b) | 141 adopters / 0 flips; +49 (3a/3d) | **Mainstream.** Correctly *no* prenatal-life rider (first-pass §9.2; Poland Art 38 warning). |
| No torture / inhuman or degrading treatment | `TORTURE` 60%, `CRUELTY` 64% EUw (2b) | **0 all-time repeals** (3c) | **Mainstream** and among the most durable provisions anywhere. |
| **Death penalty prohibited** | `CAPPUN`∈1,2 **70% EUw** (2b) | 67 adopters / 0 within-system flips (3a) | **Mainstream** — and a distinctively EU (70% vs 25% nEU) commitment. *Improves on HU baseline* (`CAPPUN=96`). |

### Article 10 — Personal liberty and security

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| No deprivation except by law; prompt judicial review; informed of reasons; legal assistance | `HABCORP` **92% EUw** (2c) | 152 adopters / 0 flips; +36 (3a/3d) | **Mainstream** — habeas is anchor-grade. SKELETON wisely omits a constitutional bail rule (`PREREL` 26% EUw, HU=2). |

### Article 11 — Privacy of person, home, correspondence

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Respect for private/family life, home, correspondence; search/surveillance only by law/judicial order | `PRIVACY` 84% EUw (2c) | 161 adopters / 0 flips; +29 (3a/3d) | **Mainstream.** |

### Article 12 — Protection of personal data

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Right to protection of personal data; lawful-basis + independent-authority supervision | **NO CCP VARIABLE** (§0, §1 gap); `PRIVACY` proxy 84% EUw | — | **Not testable as data protection**, but first-pass §1.6/§4.2 documents it as the clearest **post-2001 spreading consensus** (PT 35, ES 18(4), GR 9A, SI 38, PL 51, EE 42; EU-CFR Art 8) — *use-with-reasoning* bucket. The proxy and the qualitative record both support it; HU already codes a privacy right (`=1`). |

### Article 13 — Conscience, religion, belief

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Freedom of thought, conscience, religion, belief; right to change and manifest | `FREEREL` 92%, `OPINION` 78% EUw (2d) | 171 adopters / 0 flips (3a) | **Mainstream.** |
| State neutral; does not establish any religion | `OFFREL`=3 32% EUw (plurality); `SEPREL` 37% EUw (2d) | 0 within-system flips (3a); HU=3 | **Defensible minority / plurality.** *Surface:* 5 EU states still code an official/specially-treated religion (`OFFREL`∈1,2, 20% EUw); neutrality is the plurality, not majority, EU position — but it is the abuse-resistant choice (first-pass §5, PLAN §7) and HU already codes secular. SKELETON's neutrality-without-"wall" register matches the low `SEPREL` rate. |
| Religious communities operate freely | (folded into `FREEREL`) | — | **Mainstream.** Avoids tiered recognition (first-pass §4.3; ECtHR struck HU 2011 tiering). |
| Conscientious objection (implied) | `NOMIL` 43% EUw (2d) | +19 (3d); HU=1 | **Defensible minority** — though SKELETON Art 13 text does not name it (see §5). |

### Article 14 — Expression and media

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Freedom of expression in any form | `EXPRESS` 88% EUw (2e) | 174 adopters / 0 flips (3a) | **Mainstream.** |
| Freedom and pluralism of the press | `PRESS` 64% EUw; `MEDMARK_3` (pluralism) **0% EUw** (2e) | +38 (3d) | **Mainstream** on press freedom; **the "pluralism" word is an Outlier** (0% EUw coded) — but pluralism-as-principle is uncoded substance (first-pass §1.7 PT 38–40), not a defect. |
| **No prior censorship** | `CENSOR`=1 56% EUw (2e) | +28 (3d); HU=3 | **Mainstream** — and *improves on HU baseline* (HU codes no censorship prohibition). |
| Protection of journalistic sources | no CCP code (§1 gap) | — | **Not testable** — modern (Sweden gold-standard, first-pass §2.1). |
| Public broadcasting independent of political control | `GOVMED`=3 **0%**; no independence variable (§1 gap) | — | **Not testable / ahead of field.** No constitution bars state media; SKELETON's *independent public broadcasting* is a deliberate abuse-resistance add, not a coded norm. Surface. |

### Article 15 — Freedom of assembly

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Peaceful, unarmed assembly; notification not permission | `ASSEM` 92% EUw (2f) | 173 adopters / 0 flips (3a) | **Mainstream.** |

### Article 16 — Freedom of association

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Form/join associations, parties, unions without authorization | `ASSOC` 88%, `JOINTRDE` 77% EUw (2f) | 0 flips (3a) | **Mainstream.** |
| Dissolution only by judicial decision | no separate CCP code | — | **Not testable** — militant-democracy safeguard (first-pass §2.4; DE Art 9.2). |

### Article 17 — Freedom of movement and residence

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Free movement, residence; right to leave and return | `FREEMOVE` 72% EUw (2c) | 162 adopters / 0 flips; +44 (3a/3d) | **Mainstream.** |

### Article 18 — Right to property *(defer to topic-03 pass-2 §4)*

`PROPRGHT` 88% EUw, `EXPROP` 88% EUw — **Mainstream**; the "social obligations"
clause and "adequate" compensation wording are the surfaced items there. Adds
only: the property guarantee is among the 0-within-system-flip provisions here too.

### Article 19 — Freedom of occupation and enterprise *(defer to topic-03 pass-2 §4)*

`OCCUPATE` 64% EUw — **Mainstream**; `BUSINES`/`FREECOMP` minority. Civil-rights
limb: **forced labour prohibited** (`SLAVE` any-prohibition 56% EUw, **1 lifetime
repeal, 0 post-1990** — among the most durable provisions) — **Mainstream**.

### Article 20 — Fair trial and effective remedy

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Access to court; fair, public, reasonable-time hearing; independent tribunal | `FAIRTRI` 38%, `PUBTRI` 73%, `SPEEDTRI` 47% EUw (2g) | 0 within-system flips; +46/+40 (3a/3d) | **Mainstream** (the components clear 50%+; the umbrella `FAIRTRI` phrase is bundled). |
| Legal assistance; informed of charges; examine witnesses; reasoned decision | `COUNS` 60%, `EXAMWIT` 12% EUw (2g) | +41 (3d) | **Mainstream** on counsel; witness-examination as a *named* right is a minority phrasing. *Improves on HU baseline* (HU `COUNS=96`, `EXAMWIT=4`). |
| Effective remedy | (Germany 19(4) / ECHR 13 model) | — | **Not separately coded**; ECHR-aligned. |

### Article 21 — Legality in criminal matters

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Nulla poena sine lege; no heavier penalty; *lex mitior* | `WOLAW` 77%, `EXPOST` 73% EUw (2g) | 0 within-system flips (3a) | **Mainstream.** *Improves on HU baseline* (HU `WOLAW=2`). |
| Presumption of innocence | `PRESINOC` 56% EUw (2g) | **0 all-time repeals** (3c) | **Mainstream** and rock-stable. |

### Article 22 — Political rights of citizens *(defer to elections-and-referenda pass-2)*

Vote / stand / equal office access / participation map to CCP's **Suffrage**
block (codebook p. 102), quantified in `elections-and-referenda-pass2.md`. Not
recomputed here. The non-discrimination overlap (`EQUALGR_15` political-party
ground, 31% EUw) is the only Civil-and-Political cell.

### Article 23 — Petition and good administration

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Right of petition with reasoned reply | `PETITION` 79% EUw (2e) | 115 adopters / 0 flips; +32 (3a/3d) | **Mainstream.** |
| Right to good administration (impartial, fair, timely) | **no CCP variable** (§1 gap) | — | **Not testable** — modern EU-CFR-41 import; defensible on first-pass grounds. |
| (Access to information, cross-ref Art 14) | `INFOACC` 41% EUw | **+63, fastest-spreading** (3d) | **Defensible minority, fastest-rising in topic.** |

### Article 24 — General provisions on rights and their limitation

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Limitation only by law, legitimate aim, necessary and proportionate | **NO CCP VARIABLE** (§0, §1 gap) | — | **Not testable**, but first-pass §1.15/§4.1 names the proportionality + essential-content test as **"the single most durable rights-protection mechanism in the corpus"** (DE 19, CH 36, PT 18, ES 53, PL 31; EU-CFR 52). Maximally supported qualitatively. |
| Essential content may not be restricted (*Wesensgehaltgarantie*) | no variable; `INALRGHT` 73% EUw proxy (2a) | 0 within-system flips (3a) | **Not testable directly; proxy mainstream.** |
| Non-derogable floor (dignity, life/torture, religion, legality) | `INALRGHT` 73% EUw (2a); ECHR 15(2) model | durable (3a) | **Mainstream** (proxy). |
| Rights bind all public authority (horizontal effect limited) | `BINDING` 15% EUw — *explicit horizontal effect is rare* (2a) | 0 repeals (3c) | SKELETON's *indirect* effect matches the EU norm; explicit `BINDING` (PT 18 style) is correctly **not** adopted (only 15% EUw; first-pass §2.5 cautions against it). |
| References to ECHR/ICCPR/UDHR in text | `INTRGHT_4` (ECHR) 8% EUw (2e/2h) | — | SKELETON uses ECHR-aligned *wording* without *naming* the instrument — matches the 8% EUw rarity of explicit naming; sound. |

### Article 30 — Rights of the child *(defer to topic-03 pass-2 §4)*

`CHILDPRO` 41% EUw — **Defensible minority, +45 spreading**; "best interests"
standard uncoded.

### Article 31 — Persons with disabilities and the elderly *(defer to topic-03 pass-2 §4)*

`FINSUP_3` 61% / `FINSUP_1` 58% EUw — **Mainstream** on support; inclusion framing uncoded.

### Article 33 — Acquisition and loss of citizenship

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Citizenship by descent; naturalization by law | `NATCIT` 30% EUw (register-understated) (2h) | `NATCIT` 3-peer recode trigger (3b) | **Defensible minority.** Surface the `NATCIT` flip-trigger (§3b) as register, not substance. |
| No arbitrary deprivation; no deprivation of birthright citizen without consent | `CITREV_4` 22% EUw; HU=1 (2h) | durable (3a) | **Defensible minority** — durable where adopted; HU already codes it. |

### Article 34 — Foreigners and stateless persons

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Foreigners enjoy rights except where reserved to citizens | (Art 24 reservation clause; `CITDEP`=2 23% EUw) (2h) | — | **Defensible** — Estonia §9 / NL Art 1 model (first-pass §10). |
| Stateless protection on basis of international law | `ASYLUM` 53% EUw (includes stateless) (2h) | +20 (3d) | **Mainstream.** |

### Article 35 — Right of asylum

| Design choice | §2 | §3 | Verdict |
|---|---|---|---|
| Asylum on conditions of law and treaties | `ASYLUM` **53% EUw** (2h) | 82 adopters / 0 flips; +20 (3a/3d) | **Mainstream** — and distinctively EU (53% vs 20% nEU). |
| Non-refoulement (no return to risk of persecution/Art 9 treatment) | no separate CCP code; `EXCRIM`∈2,3 61% EUw proxy (2h) | durable (3a) | **Mainstream** (extradition-limit proxy). *Surface:* SKELETON refers asylum out to law + treaties rather than constitutionalising restrictive rules — avoids the Germany-16a trap (first-pass §5). |

### Article 84 — Specialized commissioners *(defer to ombudsman-and-oversight-bodies pass-2)*

Children's-rights / nationality / data-protection commissioners map to CCP's
**Human Rights / Ombudsman** oversight block (codebook p. 110–112). Not
recomputed here.

**Overall:** of the **testable** in-scope choices, **none is an Outlier on
durability** — the civil/political/religious/criminal-procedure rights are the
most within-system-stable provisions in the project (§3a: ~0 EU within-system
flips across 45 variables). The only flip-flop *trigger* is `NATCIT` (Arts 6/33),
a re-classification, not a withdrawal (§3b). Three **prevalence** outliers are
surfaced — sexual orientation (8% EUw), age (8% EUw) in Art 8, and the
"pluralism" wording in Art 14 (0% EUw) — each a deliberate, first-pass-justified,
abuse-resistant or forward-signalling choice rather than an error. The dominant
finding is **negative and structural: the chapter's most important articles — 7
(dignity), 12 (data protection), 24 (proportionality/essential content), and the
source-protection/public-broadcasting limbs of 14, and good administration in 23
— are not coded by CCP at all**, and their justification rests entirely on the
first-pass qualitative record (where it is, for dignity and proportionality,
maximally strong).

---

## 5. Candidate additions

The bar (per `_TEMPLATE.md` §6) is a provision in **≥66% of the weighted-EU pool**
that no SKELETON article covers. The in-scope provisions clearing ≥66% EUw are:

| ≥66%-EU provision | EUw | Already in SKELETON? |
|---|---:|---|
| Equality before the law (`EQUAL`) | 100% | Yes — Article 8 |
| Habeas corpus (`HABCORP`) | 92% | Yes — Article 10 |
| Freedom of religion (`FREEREL`) | 92% | Yes — Article 13 |
| Freedom of assembly (`ASSEM`) | 92% | Yes — Article 15 |
| Freedom of expression (`EXPRESS`) | 88% | Yes — Article 14 |
| Freedom of association (`ASSOC`) | 88% | Yes — Article 16 |
| Gender as a ground (`EQUALGR_1`) | 88% | Yes — Article 8 |
| Right of privacy (`PRIVACY`) | 84% | Yes — Article 11 |
| Right of petition (`PETITION`) | 79% | Yes — Article 23 |
| Freedom of opinion/conscience (`OPINION`) | 78% | Yes — Article 13 |
| Nulla poena sine lege (`WOLAW`) | 77% | Yes — Article 21 |
| Trade-union freedom (`JOINTRDE`) | 77% | Yes — Article 16/27 |
| Freedom of movement (`FREEMOVE`) | 72% | Yes — Article 17 |
| Some rights inalienable (`INALRGHT`) | 73% | Yes — Article 24 (essence) |
| Public trial (`PUBTRI`) | 73% | Yes — Article 20 |
| Ex post facto prohibited (`EXPOST`) | 73% | Yes — Article 21 |
| Death penalty abolished (`CAPPUN`∈1,2) | 70% | Yes — Article 9 |

**No candidate addition is recommended on prevalence grounds.** Every provision
clearing the ≥66%-EU threshold is already placed in Part II. The next tier
(50–65% EUw — `EQUALGR_4` race, `CRUELTY`, `EXCRIM` extradition-limit, `PRESS`,
`COUNS`, `RULELAW`, `FAIRTRI`, `PRESINOC`, `CENSOR`, `ASYLUM`) is likewise
covered by Articles 8, 9, 13, 14, 20, 21, 24, 35.

Two **register-level** observations the data raises (not ≥66% additions, surfaced
for §6):

1. **Conscientious objection** (`NOMIL` 43% EUw, +19, HU=1) is recognised by
   first-pass §1.8 and coded for Hungary, but SKELETON Art 13's text does not
   name it. Below the bar; a drafting question, not a must-add.
2. **Right to access government information** (`INFOACC` 41% EUw) is the
   **fastest-spreading provision in the topic** (+63 since 1990). It is implied by
   SKELETON Art 23 + Art 14 but never stated as a stand-alone right; consider
   whether to make it explicit (GR Art 5A model). Below the 66% bar; trajectory
   argument only.

---

## 6. Updates needed (surface only — no edits applied)

Per `PLAN.md` §12c, pass-2 surfaces; humans decide. Nothing below is applied to
SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.

### 6a. DECISIONS entries the data would support (for human approval)

1. **The civil/political/criminal-procedure rights are the most durable
   provisions in the project.** Across ~45 variables, within-current-system flips
   are ~0, and **zero** EU within-system repeals were found (§3a). Equality
   (`EQUAL` 100% EUw), habeas (`HABCORP` 92%), religion/assembly/expression
   (88–92%) are anchor-grade. This strongly corroborates the first-pass §4.1
   "durable under revision (PREFER)" classification for the Part II spine.
2. **SKELETON Part II is, on several points, an improvement on Hungary's own 2011
   baseline.** HU codes `CAPPUN=96` (no clean death-penalty bar), `CENSOR=3` (no
   censorship prohibition), `WOLAW=2` (no nulla poena), `MIRANDA=2` (no right to
   silence); SKELETON Arts 9, 14, 20, 21 supply all four at the EU-modal value
   (§2b, §2e, §2g). Worth recording as a baseline-comparison decision.
3. **Death-penalty abolition and asylum are distinctively EU.** `CAPPUN`∈1,2 is
   70% EUw vs 25% nEU; `ASYLUM` 53% vs 20% nEU; `EXCRIM` extradition-limit 61% vs
   20% nEU (§2b, §2h). These are EU-membership-aligned choices, supporting the
   country-weights EU multiplier for this topic.

### 6b. SKELETON items flagged for human review (not edits)

- **Article 8 — the modern grounds.** *Hostile-witness:* **sexual orientation
  (`EQUALGR_7` 8% EUw)** and **age (`EQUALGR_8` 8% EUw)** are prevalence
  *outliers* (<20% EUw; only PT and SE code sexual orientation), and **gender
  identity is not a CCP category at all** (§2a, §4 Art 8). The first-pass
  §6.5/§9.1 makes a deliberate forward-signalling case (settled ECtHR law,
  EU-CFR Art 21). The data neither refutes that case nor supports it on
  prevalence — this is a values choice for the human, and the open question in
  first-pass §9.1 (explicit vs residual "other status") stands.
- **Articles 6 / 33 — the `NATCIT` flip-trigger.** `NATCIT` is the one in-scope
  variable mechanically crossing the ≥3-peer-system bar (NL 2002, LU 2008, MT
  2000, all within-system; §3b). Every case is a *reclassification of how
  naturalization is referenced*, not a removal — so it is precedent about
  drafting register, not a reason to drop the clause. Surface per hostile-witness
  rule; **not** a recommendation to change.
- **Article 13 — neutrality is a plurality, not a majority.** Secular/no-establishment
  (`OFFREL`=3) is 32% EUw and explicit separation (`SEPREL`) only 37% EUw; 5 EU
  states still code an official/specially-treated religion (§2d). The neutrality
  choice is abuse-resistant and HU already codes it, but the human should note it
  is the *plurality* EU position, not a supermajority one.
- **Article 14 — media limbs ahead of the coded field.** Press freedom and
  anti-censorship are mainstream, but **media pluralism (0% EUw), no-monopoly
  (12% EUw), source protection (uncoded), and public-broadcasting independence
  (uncoded; no constitution bars state media)** have little or no prevalence
  support (§2e, §4 Art 14). These are deliberate abuse-resistance additions
  (first-pass §1.7, SE/PT models) — defensible, but the human should know they
  lead rather than follow.

### 6c. Coding gaps recorded (untestable in CCP v5)

The following in-scope design choices are **invisible to CCP v5** and rest
entirely on the first-pass qualitative record + PLAN §7:

- **Human dignity** (Art 7) — no `[DIGNITY]` variable. *The chapter anchor.*
- **Proportionality + essential-content limitation clause** (Art 24) — first-pass
  "single most durable rights mechanism in the corpus."
- **Data protection / informational self-determination** (Art 12).
- **Journalistic-source protection and public-broadcasting independence** (Art 14).
- **Right to good administration** (Art 23, EU-CFR-41 limb).
- **Best-interests-of-the-child standard** (Art 30), **inclusion/autonomy framing**
  (Art 31) — see topic-03 pass-2 §6c.
- **Gender identity** as a discrimination ground (Art 8).
- **Sign-language recognition** (Art 5).

For all of these, pass-2 can neither corroborate nor rebut the choice; the
first-pass file governs.

### 6d. Open questions for the reconciliation pass

1. **Article 8 grounds list** (first-pass §9.1): keep sexual orientation and
   gender identity *explicit* despite 8% EUw / uncoded prevalence, or move
   gender identity to a residual "other status"? A values + drafting call, not a
   prevalence one.
2. **Article 13** (first-pass §9): name conscientious objection in the text
   (`NOMIL` 43% EUw, HU=1) or leave it to the limitation/cardinal-law layer?
3. **Article 14 / 23**: make **access to government information** an explicit
   stand-alone right (`INFOACC` — fastest-spreading in topic, +63) rather than an
   implication of petition + media?
4. **Articles 6 / 33**: record that the `NATCIT` flip-trigger (§3b) is a
   reclassification and does not bear on the substantive choice.

---

*Pass-2 research 02 complete: fundamental-rights-and-freedoms*

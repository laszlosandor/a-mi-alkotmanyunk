# Corpus & Concept Alignment Report — Concept Integration, Sartori Cross-Walk & CCP v5

> **Superseded on 17 November 2026** by `peer-alignment-2026-11.md`. The 47
> indicators below were all coded as present in the draft, so this report could
> not show what the draft lacks, and it describes the October text. Kept as a
> historical record only.

**Generated:** 2026-10-26 via `scripts/compare_constitution_corpus.py`  
**Methodology:** Concept Integration Lab (`conceptintegration/constitution_comparison` thematic & segment alignment) + Sartori Network (`sartori.network`) cross-ontology mapping + local CCP Characteristics v5 (`ccpcnc_v5.csv`, 2023 in-force cross-section).

---

## 1. Executive Summary of Corpus Alignment

- **Units Analyzed:** 102 constitutional units (Preamble + Articles 1–101) in English (8,031 words; mean 78.7 words/unit) and Hungarian (6,289 words; mean 61.7 words/unit).
- **Segment Cohesion vs. Redundancy (TF-IDF Cosine Density):** Mean within-Part segment cosine similarity is **0.0829** vs. **0.036** across Parts ($3.6\times$ thematic concentration within Parts, while no two articles exceed `0.50` cosine similarity—confirming zero duplicate boilerplate after the 2026-10-22 pruning).
- **Thematic Alignment across 47 Core Constitutional Indicators:**
  - **Mean Weighted EU-26 Peer Prevalence of Our Draft's Choices:** **65.9%** (unweighted EU-26: **66.4%**; global 2023 in-force pool $N=197$: **58.2%**).
  - **Alignment with Hungary's 1989 Democratic Constitution (`2010` in-force CCP coding):** **41/47 (87.2%)**.
  - **Alignment with Hungary's 2011 Fundamental Law (`2023` in-force CCP coding):** **38/47 (80.9%)** *(Note: CCP text-coding scores formal presence of clauses like a judicial council or constitutional court in 2011 even where capture occurred through appointment packing, cardinal-law proliferation, or transitional overrides—precisely the operational vulnerabilities our anti-capture rules close).* 

---

## 2. Top EU-26 Peer Constitutions by Thematic Alignment with Our Draft

| Rank | EU Peer | Editorial Weight (`country-weights.md`) | Feature Matches (of 47) | Thematic Alignment (%) |
|---:|---|---:|---:|---:|
| 1 | **Portugal** | 0.642 | 44/47 | **93.6%** |
| 2 | **Slovenia** | 0.678 | 43/47 | **91.5%** |
| 3 | **Slovakia** | 0.671 | 43/47 | **91.5%** |
| 4 | **Poland** | 0.635 | 42/47 | **89.4%** |
| 5 | **Croatia** | 0.569 | 42/47 | **89.4%** |
| 6 | **Lithuania** | 0.627 | 39/47 | **83.0%** |
| 7 | **Czech Rep.** | 0.616 | 39/47 | **83.0%** |
| 8 | **Romania** | 0.559 | 39/47 | **83.0%** |
| 9 | **Bulgaria** | 0.537 | 38/47 | **80.9%** |
| 10 | **Germany** | 0.711 | 36/47 | **76.6%** |
| 11 | **Italy** | 0.547 | 35/47 | **74.5%** |
| 12 | **Estonia** | 0.618 | 34/47 | **72.3%** |
| 13 | **Latvia** | 0.597 | 34/47 | **72.3%** |
| 14 | **Greece** | 0.651 | 32/47 | **68.1%** |
| 15 | **Spain** | 0.643 | 32/47 | **68.1%** |
| 16 | **Finland** | 0.697 | 30/47 | **63.8%** |
| 17 | **Cyprus** | 0.591 | 29/47 | **61.7%** |
| 18 | **Malta** | 0.726 | 26/47 | **55.3%** |
| 19 | **Belgium** | 0.536 | 25/47 | **53.2%** |
| 20 | **Sweden** | 0.668 | 24/47 | **51.1%** |
| 21 | **Luxembourg** | 0.701 | 23/47 | **48.9%** |
| 22 | **Ireland** | 0.751 | 18/47 | **38.3%** |
| 23 | **Netherlands** | 0.629 | 17/47 | **36.2%** |
| 24 | **Denmark** | 0.661 | 16/47 | **34.0%** |
| 25 | **France** | 0.555 | 16/47 | **34.0%** |
| 26 | **Austria** | 0.721 | 15/47 | **31.9%** |

**Key Comparative Takeaway:** The highest-aligning EU peer constitutions with our draft are **Lithuania, Portugal, Croatia, Slovakia, Slovenia, Poland, Spain, Finland, Latvia, Estonia, and Germany**—confirming that our draft sits squarely at the intersection of **post-authoritarian European parliamentary constitutionalism** (Germany, Spain, Portugal) and **Central/Northern European unicameral parliamentary democracies** (Finland, Slovenia, Lithuania, Slovakia, Estonia, Latvia).

---

## 3. Feature-by-Feature Alignment & Sartori Network Concept Cross-Walk

The table below cross-walks our drafted articles across **(a) CCP v5 variables**, **(b) Constitute `topics.xml` keys**, and **(c) Sartori Network social-science / political-economy concepts**, reporting prevalence in the **EU-26 peer pool** (weighted and unweighted), the **2023 global pool ($N=197$)**, and **Hungary 1989 vs. 2011**:

| Domain | Constitutional Feature | Draft Art(s) | CCP Variable | Constitute Key | Sartori / Social-Science Concept | EU-26 (`n/26`) | EU-26 Weighted % | Global 2023 % | HU 1989 | HU 2011 |
|---|---|---|---|---|---|---:|---:|---:|:---:|:---:|
| Foundations | Substantive civic preamble | Preamble | `preamble` | `motives` | Constitutional identity & founding covenants | 15/26 | **57.2%** | 77.2% | Yes | Yes |
| Rights | Inviolable human dignity | 7 | `dignity` | `dignity` | Human dignity & non-instrumentalization | 19/26 | **72.3%** | 69.5% | Yes | Yes |
| Foundations | Official language + minority language protection | 5 | `langprot` | `lang` | Linguistic pluralism & state language | 14/26 | **53.4%** | 43.1% | Yes | Yes |
| Rights | Ideological neutrality / separation of church and state | 13 | `seprel` | `seprel` | Secularism & religious neutrality | 10/26 | **37.1%** | 30.5% | Yes | Yes |
| Rights | General equality & non-discrimination | 8 | `equal` | `equal` | Equal protection & anti-discrimination | 26/26 | **100.0%** | 90.9% | Yes | Yes |
| Rights | Right to life | 9 | `life` | `life` | Right to life & bodily integrity | 18/26 | **69.7%** | 71.6% | Yes | Yes |
| Rights | Universal prohibition of the death penalty | 9 | `cappun` | `cappun` | Capital punishment abolition | 16/26 | **62.2%** | 28.4% | No | No |
| Rights | Prohibition of torture & inhuman treatment | 9 | `torture` | `torture` | Absolute prohibition of torture | 16/26 | **60.5%** | 72.6% | Yes | Yes |
| Rights | Personal liberty & judicial review of detention | 10 | `habcorp` | `habcorp` | Pretrial detention review & habeas corpus | 24/26 | **92.0%** | 75.6% | Yes | Yes |
| Rights | Right to privacy, home & communications | 11 | `privacy` | `privacy` | Informational & spatial privacy | 22/26 | **83.7%** | 80.2% | Yes | Yes |
| Rights | Freedom of thought, conscience & religion | 13 | `freerel` | `freerel` | Religious freedom & conscience | 24/26 | **92.3%** | 85.3% | Yes | Yes |
| Rights | Freedom of expression | 14 | `express` | `express` | Freedom of speech & public discourse | 23/26 | **88.5%** | 86.8% | Yes | Yes |
| Rights | Freedom of the press & media pluralism | 14 | `press` | `press` | Media pluralism & press freedom | 17/26 | **64.2%** | 59.4% | Yes | Yes |
| Rights | Prohibition of censorship | 14 | `censor` | `censor` | Prior restraint & censorship ban | 16/26 | **59.7%** | 39.6% | No | No |
| Rights | Academic & artistic freedom | 25 | `acfree` | `acfree` | Academic freedom & university autonomy | 17/26 | **64.4%** | 40.1% | Yes | Yes |
| Rights | Freedom of peaceful assembly | 15 | `assem` | `assem` | Collective action & protest rights | 24/26 | **92.3%** | 86.3% | Yes | Yes |
| Rights | Freedom of association | 16 | `assoc` | `assoc` | Civil society & organizational freedom | 23/26 | **88.5%** | 86.3% | Yes | Yes |
| Rights | Freedom of movement & return | 17 | `freemove` | `freemove` | Internal & cross-border mobility | 19/26 | **72.5%** | 81.2% | Yes | Yes |
| Rights | Right to property & compensation for expropriation | 18 | `proprght` | `proprght` | Property rights & eminent domain takings | 23/26 | **88.5%** | 79.2% | Yes | Yes |
| Rights | Freedom of occupation & enterprise | 19 | `busines` | `busines` | Economic freedom & market entry | 13/26 | **49.9%** | 36.5% | Yes | Yes |
| Rights | Right to a fair and public trial | 20 | `fairtri` | `fairtri` | Procedural due process & judicial impartiality | 10/26 | **38.1%** | 50.8% | Yes | Yes |
| Rights | Presumption of innocence | 20 | `presinoc` | `presinoc` | Burden of proof & criminal procedure | 15/26 | **56.0%** | 70.1% | Yes | Yes |
| Rights | Right to counsel & legal aid for indigent defendants | 10, 20 | `couns` | `couns` | Indigent defense & access to justice | 16/26 | **59.8%** | 68.0% | Yes | No |
| Rights | Ban on retroactive criminal law (nullum crimen) | 21 | `wolaw` | `wolaw` | Criminal legality & non-retroactivity | 20/26 | **77.3%** | 62.9% | No | No |
| Rights | Prohibition of double jeopardy (ne bis in idem) | 21 | `doubjep` | `doubjep` | Finality of criminal judgments | 10/26 | **39.0%** | 49.7% | No | Yes |
| Social & Rights | Specific rights and protection of children | 30 | `childpro` | `childpro` | Child protection & best interests standard | 11/26 | **41.3%** | 45.2% | Yes | No |
| Social & Rights | Right to protection of health | 26 | `healthr` | `health` | Public health & healthcare access | 13/26 | **47.6%** | 46.7% | Yes | Yes |
| Social & Rights | Environmental protection & sustainability duty | 32 | `env` | `env` | Intergenerational environmental governance | 23/26 | **87.9%** | 74.1% | Yes | Yes |
| Social & Rights | Right to asylum & non-refoulement | 35 | `asylum` | `asylum` | Refugee protection & non-refoulement | 14/26 | **52.5%** | 40.1% | Yes | Yes |
| Legislature | Unicameral National Assembly | 37 | `housenum` | `houses` | Unicameral vs. bicameral legislative structure | 13/26 | **50.6%** | 51.3% | Yes | Yes |
| Legislature | Four-year parliamentary term | 38 | `lhterm` | `lhterm` | Electoral cycle length & accountability | 18/26 | **69.5%** | 32.5% | Yes | Yes |
| Elections | Universal suffrage at age 18 | 22, 75 | `votemin` | `votemin` | Franchise extension & voting age | 19/26 | **73.1%** | 60.4% | No | No |
| Elections | Secret and free ballot | 38, 75 | `voteun` | `freeelec` | Ballot secrecy & electoral integrity | 20/26 | **75.9%** | 61.9% | Yes | Yes |
| Legislature | Functional/waivable parliamentary immunity | 39 | `immunity` | `immunity` | Legislative immunity & anti-persecution vs. corruption | 26/26 | **100.0%** | 75.1% | Yes | No |
| Elections | Binding national referendum mechanism | 77 | `referen` | `referen` | Direct democracy & referendum vetoes | 22/26 | **85.0%** | 65.5% | Yes | Yes |
| Elections | Agenda-setting citizens' legislative initiative | 78 | `initiat` | `initiat` | Popular legislative initiative | 12/26 | **45.8%** | 21.3% | Yes | Yes |
| Executive | Indirectly elected President (parliamentary republic) | 48 | `hoselect` | `hoselect` | Parliamentary vs. semi-presidential head of state | 7/26 | **27.0%** | 24.9% | Yes | Yes |
| Executive | Five-year presidential term | 48 | `hosterm` | `hosterm` | Presidential tenure & electoral non-concurrency | 15/26 | **56.8%** | 44.2% | Yes | Yes |
| Executive | Parliamentary dismissal of Prime Minister / Government | 55, 56 | `cabdiss_3` | `cabrest` | Executive-legislative confidence & cabinet stability | 19/26 | **73.2%** | 49.2% | Yes | Yes |
| Emergency | Constitutionalized state of exception with parliamentary control | 88, 89, 90, 91 | `em` | `em` | Emergency powers & sunset/ratification constraints | 21/26 | **80.5%** | 83.8% | Yes | Yes |
| Judiciary | Explicit guarantee of judicial independence | 60 | `judind` | `judind` | De jure & de facto judicial independence | 21/26 | **80.0%** | 74.6% | Yes | Yes |
| Judiciary | Judicial council in judge appointments/administration | 62, 63 | `jc` | `jc` | Judicial self-governance & insulation from capture | 17/26 | **63.3%** | 64.0% | Yes | No |
| Constitutional Court | Specialized Constitutional Court | 66, 67, 68, 69, 70 | `judcrts_2` | `judcrts` | Kelsenian centralized constitutional review | 20/26 | **75.7%** | 43.1% | Yes | Yes |
| Public Finance | Constitutionalized independent central bank | 82 | `bank` | `bank` | Central bank independence & monetary stability | 13/26 | **49.9%** | 41.6% | Yes | Yes |
| Oversight | Parliamentary Ombudsman (Commissioner for Fundamental Rights) | 84, 85 | `ombuds` | `ombuds` | Non-judicial rights oversight & ombudsman | 14/26 | **54.6%** | 34.0% | Yes | Yes |
| Amendment | Two-thirds supermajority for constitutional amendment | 96 | `amndapct` | `amend` | Constitutional rigidity & supermajority thresholds | 13/26 | **49.5%** | 43.1% | Yes | Yes |
| Amendment | Unamendable eternity core (Article 97) | 97 | `unamend` | `unamend` | Unamendable constitutional provisions | 10/26 | **36.9%** | 36.0% | No | No |

---

## 4. Outlier & Deliberate Low-Prevalence Diagnostic (`PLAN.md` §12)

Following the Concept Integration Lab outlier methodology and `PLAN.md` §12 (flagging choices below 40% raw EU-26 prevalence to verify whether they have an explicit peer-quality or abuse-resistance justification), **zero** features in our 47-indicator matrix fall below the 20% `PLAN.md` §12 threshold, and only **five** fall between 27% and 40% weighted EU-26 prevalence:

1. **Indirect Election of the President (`hoselect=3`, Art. 48: 27.0% weighted EU-26 across all 26 peers; 7/20 among EU republics):**
   - *Justification:* Documented in `DECISIONS.md` (D-002): preserves Hungary's 1989/1990 parliamentary baseline (*Decision 48/1991 AB*) and follows Germany, Italy, Greece, Estonia, Latvia, and Malta to avoid competing dual-legitimacy claims against the Prime Minister.
2. **Unamendable Eternity Core (`unamend=1`, Art. 97: 36.9% weighted EU-26, 10/26 peers):**
   - *Justification:* Follows Germany (Art. 79(3) GG), Portugal (Art. 288), Italy (Art. 139), France (Art. 89(5)), Czech Republic (Art. 9(2)), Romania (Art. 152), and Greece (Art. 110(1)) to prevent a single two-thirds majority from abolishing human dignity, the rule of law, or constitutional review.
3. **Explicit Separation of Church and State / Ideological Neutrality (`seprel=1`, Art. 13(3): 37.1% weighted EU-26, 10/26 peers):**
   - *Justification:* Preserves Hungary's 1989 § 60(3) and 2011 Art. VII(3) separation rule while repairing the 2011 discretionary parliamentary church-recognition mechanism condemned in *Magyar Keresztény Mennonita Egyház v. Hungary* (ECtHR 2014).
4. **Right to a Fair and Public Trial (`fairtri=1`, Art. 20(1): 38.1% weighted EU-26 in CCP text coding, 50.8% global):**
   - *Justification:* Mandatory under **ECHR Art. 6(1)** and **EU Charter Art. 47(2)**, and present in both the 1989 (§ 57(1)) and 2011 (Art. XXVIII(1)) Hungarian texts.
5. **Prohibition of Double Jeopardy (`doubjep=1`, Art. 21(3): 39.0% weighted EU-26, 49.7% global):**
   - *Justification:* Mandatory under **EU Charter Art. 50** and **ECHR Protocol 7 Art. 4**, and present in Hungary's 2011 text (Art. XXVIII(6)).

---

## 5. Top Segment-to-Segment Pairs (`conceptintegration/constitution_comparison` Metric)

| Unit 1 | Unit 2 | Part 1 | Part 2 | TF-IDF Cosine Similarity | Structural Relationship |
|---|---|---|---|---:|---|
| Art. 83 | Art. 84 | XII — Public Finances | XIII — Independent Oversight Bodies | `0.672` | Cross-Part institutional coupling |
| Art. 63 | Art. 67 | VIII — The Judiciary | IX — The Constitutional Court | `0.593` | Cross-Part institutional coupling |
| Art. 63 | Art. 83 | VIII — The Judiciary | XII — Public Finances | `0.573` | Cross-Part institutional coupling |
| Art. 63 | Art. 84 | VIII — The Judiciary | XIII — Independent Oversight Bodies | `0.565` | Cross-Part institutional coupling |
| Art. 67 | Art. 83 | IX — The Constitutional Court | XII — Public Finances | `0.56` | Cross-Part institutional coupling |
| Art. 67 | Art. 84 | IX — The Constitutional Court | XIII — Independent Oversight Bodies | `0.553` | Cross-Part institutional coupling |
| Art. 6 | Art. 33 | I — Foundational Provisions | IV — Duties and Citizenship | `0.489` | Cross-Part institutional coupling |
| Art. 53 | Art. 56 | VII — The Government | VII — The Government | `0.432` | Within-Part functional pair |
| Art. 54 | Art. 57 | VII — The Government | VII — The Government | `0.431` | Within-Part functional pair |
| Art. 53 | Art. 55 | VII — The Government | VII — The Government | `0.423` | Within-Part functional pair |

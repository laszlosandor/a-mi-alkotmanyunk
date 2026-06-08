# Topic 16 — Miscellaneous Provisions (pass 2)

*Quantitative complement to `research/topics/misc-provisions.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe — read this first

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw filter returns
215 rows; the 15 defunct systems retained at a terminal `year < 1990` are dropped, leaving
**N = 200 in-force constitutions** — the identical denominator topics 01, 03–06, 08–15 pass-2 use,
computed with the same reused walk (`logs/pass2_16_prevalence.py`, `logs/pass2_16_durability.py`).
Hungary is `cowcode` 310, latest in-force row coded `year` 2023, `systid` 998 (the 2011
Fundamental Law as amended).

Three pools, from `research/country-weights.md`: **EU** (26 members = top-26 by composite score),
**nEU** (20 non-EU democracies, ranks 27–50), **cand** (4 accession candidates in the top-50).
"**EUw**" is the composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" reports Hungary's coded value. On every variable below the **EU-26 is
fully coded** (0 EU NaN); the usual **14 of 200** systems carry NaN on the General-Characteristics /
Rights modules, so `raw` rates are mildly deflated against a 200-denominator and `EU`/`EUw`/`nEU`/
`cand` are not.

### The seven caveats that govern every reading below

This is the **single most heterogeneous topic in the entire pass-2 set, and the one where the
SKELETON scope and the first-pass scope diverge most.** Read these before any number.

1. **"Miscellaneous" is a residual bucket, and CCP scatters it across five different modules.**
   The 10 SKELETON articles tagged `misc-provisions` (4, 6, 33, 34, 35, 36, 58, 64, 85, 86) draw on
   variables from *State Definition and Symbols* (p. 20), *Rights → Citizenship* (p. 127),
   *Special Issue Domains → Military* (p. 152), *Regulatory and Oversight Bodies → Media* (p. 111),
   *Duties → Citizens* (p. 118), and *War and Foreign Policy* (p. 114). There is **no single CCP
   "miscellaneous" module**; §1 stitches the variables together by article, not by codebook section.

2. **The first-pass file is much broader than the SKELETON tag.** `misc-provisions.md` covers
   eleven clusters, including **languages (§2), church–state (§4), environment (§6), property (§7),
   political parties (§8), and oaths (§10)**. In SKELETON those clusters are tagged to **other**
   topics — language → Art 5 (preamble/rights), religion → Art 13 (rights), property → Art 18
   (rights), environment → Art 32 (social-economic), and there is no standalone oaths or parties
   article in this set. **§4 of this file therefore checks only the 10 misc-tagged articles**; the
   church–state / language / property / environment / parties / oaths analysis belongs to topics 01,
   02, 03, and is not re-litigated here. Where a number bears on those clusters (e.g. the `god`,
   `reltax`, `lang*` variables) it is noted as cross-topic context, not a §4 verdict.

3. **CCP codes *existence and identity of an organ*, almost never *quality of design*.** As
   everywhere in pass-2, the variables are mostly yes/no existence flags. They can tell you a
   constitutional **media regulator** exists (`MEDCOM`) but not whether it is independent; that a
   **commander-in-chief** is named (`COMCHIEF`) but not the peacetime/wartime command split; that
   **merit recruitment** is mentioned (`CIVIL`) but not whether tenure is protected. Every "how
   strong / how abuse-resistant" question is first-pass-governed.

4. **Two SKELETON articles are essentially CCP-invisible.** **Article 64 (legal profession)** has
   **no CCP variable at all** — the bar, advocates' self-regulation, and professional independence
   are uncoded (the only "legal-profession" proximate variable, the Attorney General module, is a
   different office). **Article 34 (foreigners' general rights)** has no "rights extend to aliens"
   variable; the closest coded handles are `ASYLUM` (stateless/refugee protection) and `CITDEP`
   (expulsion). For both, the first-pass file governs and §4 says so explicitly.

5. **`CIVIL` and `MEDCOM` are narrow variables that under-measure their SKELETON articles.**
   `CIVIL` codes only *meritocratic recruitment via exams/credentials* (p. 111) — it does **not**
   capture the *equal-access-to-public-office* principle that most EU constitutions actually use
   (that is coded under the equality module, `EQUALGR`). So `CIVIL`'s low EU rate (19% EUw, §2e)
   understates how prevalent the **Article 58** package (merit + impartiality + neutrality) really
   is. Likewise `MEDCOM` codes only a *media-market* regulator, not the **competition, electronic-
   communications, or financial-supervision** regulators that **Article 85** also enables — those
   sectoral regulators have **no CCP variable**, so 85's prevalence is measured on its narrowest
   limb only.

6. **Hungary's current Fundamental Law carries two coded values the SKELETON deliberately changes,
   and they are the abuse-resistance core of this topic.** HU codes **`MEDCOM`=1** (Art IX.3 — the
   constitutionalised body "supervising media services, press products and the infocommunications
   market", i.e. the Media Council / NMHH that PLAN §7 and first-pass §4 flag as capture-prone) and
   **`BUILDSOC`=1** (Art O / XII.1 — a "contribute to community tasks" duty that is a 7%-EUw post-
   socialist residue). The hostile-witness reading in §3/§4/§5 turns on these two.

7. **The chronology cannot see most of this topic.** State symbols, citizenship protections, and the
   media regulator *do* have year-level coding, so §3 can compute real flip histories for them. But
   "civic duties", "foreigners' rights", "legal profession", and the *design* of the armed-forces
   article are either uncoded or coded only as static existence flags, so their durability is
   inferred from the existence-flag trajectory, not from clause-level events.

The honest summary: **CCP gives this topic an unusually *uneven* evidence base. Four articles are
well-covered and the data is reassuring (symbols, citizenship-protection, asylum, armed forces — all
Mainstream or durable Defensible-minority and matching Hungary's coded values). Three are thinly
covered (foreigners, civil service, regulators), and on two of those (civil service, media
regulator) the coded variable is *narrow* and reads as a sub-20% Outlier that the first-pass file
and the abuse-resistance frame must re-weight. One (legal profession) is invisible. And the single
sharpest finding is a hostile-witness one: the one misc cluster where Hungary's *current* text codes
a rare clause — the constitutional media regulator (`MEDCOM`, 16% EUw) — is exactly the PLAN §7
abuse vector, and SKELETON Article 85 keeps the category while trying to defuse it.**

---

## 1. Variables covered by this topic

Variable names quoted verbatim from `data/characteristics/codebook_v5.pdf` (page numbers are the
codebook's printed pages; PDF page = printed + 1). Unless noted, the binary code is **1 = Yes,
2 = No**; residual codes 90/96/97/98/99 fall in the `raw` denominator but never the numerator.
Multi-select "check-all" items are **0/1** dummies.

### 1a. Article 4 — state symbols (codebook *State Definition and Symbols*, p. 20–21)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[FLAG]` | v68 | 20 | national **flag** provided (1/2) | 4 |
| `[CAPITAL]` | v66 | 20 | location of the **capital** specified (1/2) | 4 |
| `[ANTHEM]` | v67 | 20 | national **anthem** provided (1/2) | 4 |
| `[MOTTO]` | v69 | 21 | national **motto** (1/2) | (4 — SKELETON omits) |
| `[TERR]` | v65 | 20 | constitution **defines the geographic borders** (1/2) | (4 — SKELETON omits) |

*Uncoded for Art 4:* **coat of arms / emblem** (no variable — only flag, anthem, capital, motto,
territory are coded) and **national holidays** (no variable). Both are in SKELETON Art 4 and CCP
cannot see them.

### 1b. Articles 6 & 33 — citizenship (codebook *Rights → Citizenship*, p. 127–128)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[NAT]` | v538 | 127 | refers to **nationals / citizens / subjects** (1 Nationals, 2 Citizens, 3 Subjects, 4 Both, 5 None) | 6 |
| `[NATCIT]` | v543 | 127 | provides for **naturalization** (1/2; "includes leaving regulation to the legislature") | 33 |
| `[CITREV_1…4,_90]` | v546 | 127–128 | conditions citizenship may be **revoked** — multi-select 0/1 dummies; **`CITREV_4` = "expressly guaranteed and irrevocable"**, `CITREV_90` = left to statute | 33 |
| `[CITREN]` | v547 | 128 | right to **renounce** citizenship (1 Yes, 2 No, 98 Not Specified) | 33 |
| `[CITDEP]` | v548 | 128 | government may **deport citizens/residents** (1 Yes, **2 No, explicitly denied**, 98 Not Specified) | 33, 34 |

### 1c. Articles 34 & 35 — foreigners and asylum (codebook *Civil & Political*, p. 148)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[ASYLUM]` | v623 | 148 | protection of **stateless individuals, refugees, or right to asylum** (1/2; "includes prohibition on extradition of political refugees") | 35, 34 |
| `[CITDEP]` | v548 | 128 | expulsion limb — value 2 = non-expulsion (see 1b) | 34 |

*Uncoded for Art 34:* a general "**fundamental rights extend to foreigners except where reserved to
citizens**" clause has no CCP variable. First-pass §3 governs.

### 1d. Article 36 — civic duties (codebook *Duties → Citizens*, p. 118)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[TAXES]` | v504 | 118 | duty to **pay taxes** (1/2) | 36 |
| `[MILSERV]` | v505 | 118 | duty of **military service / defence** (1/2) | 36, 86 |
| `[BUILDSOC]` | v503 | 118 | duty to **take part in building society / work for development** (1/2) | (hostile-witness — HU=1, SKELETON omits) |
| `[PRTYDUTY]` | v507 | 118 | duty to **join a political party** (1/2) | (hostile-witness — socialist relic) |

*Uncoded for Art 36:* a general **duty of loyalty / fidelity to the Constitution and the laws** has
no CCP "duty" variable (the closest, `BUILDSOC`, is the socialist communitarian duty, not a rule-of-
law fidelity duty).

### 1e. Article 58 — civil service (codebook *Regulatory and Oversight Bodies*, p. 111)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[CIVIL]` | v475 | 111 | provisions for **meritocratic recruitment of civil servants (exams / credential requirements)** (1/2) | 58 |

*Under-measures Art 58 (caveat 5):* impartiality, political neutrality, and protection from
party-political dismissal are **not** in `CIVIL`; the broad **equal-access-to-office** principle is
coded separately under `EQUALGR` (equality module). First-pass §9 governs the full package.

### 1f. Article 85 — independent regulatory authorities (codebook *Regulatory and Oversight Bodies →
Media*, p. 111; *Media and Communications*, p. 151–152)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[MEDCOM]` | v466 | 111 | constitution mentions a **special regulatory body to oversee the media market** (1/2) | 85 |
| `[GOVMED]` | v637 | 152 | state operation of media (1 must / 2 may / 3 may not / 98 Not Specified) | 85 (context) |
| `[MEDMARK_1…7]` | v638 | 152 | media-market principles — multi-select 0/1 (`_3` = pluralism) | 85 (context) |

*Uncoded for Art 85:* **competition, electronic-communications, and financial-supervision**
regulators have no CCP variable (caveat 5). The central bank (`BANK`, p. 110) is a distinct
oversight topic (pass-2 topic 13/14), not Art 85.

### 1g. Article 86 — armed forces and defence (codebook *Military*, p. 152–153; *War and Foreign
Policy*, p. 114; *Civil & Political*, p. 148)

| CCP variable | v# | p. | Values | SKELETON art. |
|---|---|---|---|---|
| `[MILITARY]` | v639 | 152 | **military / armed forces mentioned** (1/2) | 86 |
| `[COMCHIEF]` | v640 | 153 | **commander-in-chief** (1 Head of State, 2 Head of Government) | 86 |
| `[WAR_1…8,_90]` | v488 | 114 | who may **declare war** — multi-select 0/1 (`_4` first chamber, `_7` both chambers) | 86 (cross-ref 87–88) |
| `[WARAP]` | v489 | 114 | who **approves** declarations of war (1–8; 8 = no approval needed) | 86 |
| `[NOMIL]` | v622 | 148 | **conscientious-objection** exemption from military service (1/2/90) | (86 / rights — HU=1, SKELETON silent) |
| `[TERROR]` | v646 | 153 | special **terrorism** provision (asked only if MILITARY=1) (1/2) | (hostile-witness — first-pass §11 "avoid") |

### 1h. Convergence-check variables (not in any misc SKELETON article)

| CCP variable | v# | p. | Values | Note |
|---|---|---|---|---|
| `[ARMS]` | v624 | 148 | right to **bear arms** (1/2) | SKELETON omits; convergence check |
| `[CENSUS]` | v450 | 110 | constitution specifies a **census** (1/2/90) | SKELETON omits; first-pass §11 "belongs in statute" |

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26 EU members
(`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies (`nEU`) and the 4
candidates (`cand`). `HU` = Hungary's coded value.

### 2a. Article 4 — state symbols

| Pattern (variable = 1 unless noted) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Flag** `FLAG` | 62% | 69% | **69%** | 35% | 100% | **1** |
| **Capital** `CAPITAL` | 53% | 58% | **57%** | 30% | 100% | **1** |
| **Anthem** `ANTHEM` | 53% | 42% | **41%** | 20% | 100% | **1** |
| Motto `MOTTO` | 17% | 8% | **7%** | 0% | 0% | 2 |
| Defines borders `TERR` | 18% | 4% | **4%** | 15% | 0% | 2 |

**Flag (69% EUw) and capital (57% EUw) are Mainstream; anthem (41% EUw) is a durable Defensible
minority; motto (7%) and constitutional border-definition (4%) are rare — and SKELETON Article 4
omits both, correctly.** Hungary codes **flag=1, capital=1, anthem=1, motto=2, terr=2** — i.e. the
exact three-symbol-plus-capital package SKELETON Art 4 keeps, with no motto and no border blazon.
The full **{flag, anthem, capital}** triple is present in **7 of 26 EU** systems (and Hungary is one
of them); 8 have two, 7 have one, 4 have none — the "all three" cluster is the **post-1989 Central
European** pattern (Croatia, Slovenia, Slovakia, Lithuania, Bulgaria, Romania all enumerate, matching
first-pass §1), while the silent end is the old monarchies (Denmark, Sweden, Netherlands, Luxembourg
code `FLAG`=2; first-pass §1 "symbols as common-law tradition"). Coat of arms and national holidays —
both in SKELETON Art 4 — are **uncoded** (caveat, §1a).

### 2b. Articles 6 & 33 — citizenship

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Citizenship **expressly irrevocable** `CITREV_4`=1 | 16% | 23% | **22%** | 5% | 50% | **1** |
| **No deportation of citizens** `CITDEP`=2 (explicitly denied) | 40% | 23% | **23%** | 30% | 75% | **2** |
| Govt **may** deport citizens/residents `CITDEP`=1 | 14% | 15% | **16%** | 5% | 0% | 2 |
| **Naturalization** named `NATCIT`=1 | 56% | 31% | **30%** | 60% | 25% | 96 |
| naturalization **left to statute / not named** `NATCIT`=2 | 31% | 58% | **58%** | 31% | 50% | — |
| Right to **renounce** `CITREN`=1 | 24% | 12% | **11%** | 20% | 50% | 98 |
| refers to **citizens** (not nationals) `NAT`=2 | 65% | 77% | **77%** | — | — | **2** |

**The two citizenship *protections* SKELETON Art 33 actually expresses are durable Defensible
minorities, and Hungary already codes both.** Express irrevocability (`CITREV_4`, 22% EUw) is held
by **6 EU** systems — **Bulgaria, Croatia, Estonia, Poland, Romania, Spain** — Hungary's exact post-
communist cohort, plus a 50% candidate rate; HU codes 1. The **no-expulsion-of-citizens** guarantee
(`CITDEP`=2, 23% EUw) is held by **Croatia, Ireland, Netherlands, Poland, Romania, Sweden**; HU codes
2 (Art XIV.1 "no Hungarian citizen may be expelled"). **Naturalization is the counter-intuitive cell:
only 30% EUw *name* it — 58% of EU systems leave it wholly to statute** (`NATCIT`=2), because most
constitutions reserve the acquisition mechanism to citizenship law. HU codes 96 ("other" — Art G's
"acquired in a lawful manner"), and SKELETON Art 33 ("naturalization available under conditions set
by law") sits in exactly this statute-delegating mainstream.

### 2c. Articles 34 & 35 — foreigners and asylum

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Asylum / refugee / stateless** protection `ASYLUM`=1 | 41% | 54% | **53%** | 20% | 100% | **1** |
| no asylum provision `ASYLUM`=2 | 50% | 42% | **44%** | 75% | 0% | — |

**Constitutional asylum is Mainstream in the EU (53% EUw) and universal among candidates (100%),
though split — 11 EU systems code `ASYLUM`=2.** The 14 EU adopters are **Bulgaria, Croatia, Czech
Republic, Estonia, Finland, France, Germany, Greece, Italy, Poland, Portugal, Romania, Slovakia,
Slovenia** — i.e. all of Hungary's Central European neighbours plus the German/Italian/French anchors
SKELETON Art 35 cites; the 11 non-adopters skew to the old-monarchy / common-law end (Austria,
Belgium, Denmark, Ireland, Luxembourg, Malta, Netherlands, Sweden) where asylum is statutory or
EU-law-delegated. HU codes 1 (Art XIV.3). **Article 34 (foreigners' general rights) is uncoded** —
`ASYLUM` is the only proximate handle and it speaks to asylum/statelessness, not to the broader
"foreigners enjoy the rights except where reserved to citizens" rule (first-pass §3).

### 2d. Article 36 — civic duties

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Duty of **military service / defence** `MILSERV`=1 | 48% | 69% | **69%** | 35% | 50% | 96 |
| Duty to **pay taxes** `TAXES`=1 | 37% | 27% | **25%** | 20% | 100% | 96 |
| Duty to **build society** `BUILDSOC`=1 | 28% | 8% | **7%** | 15% | 0% | **1** |
| Duty to **join a party** `PRTYDUTY`=1 | 0% | 0% | **0%** | 0% | 0% | 2 |

**The defence duty is Mainstream (69% EUw); the tax duty is a Defensible minority (25% EUw); the
build-society duty is a 7%-EUw socialist residue that Hungary still carries and SKELETON drops.** The
**defence duty** (`MILSERV`, 18 EU adopters incl. Austria, Germany, Italy, Poland, Spain and all the
post-communist states) directly supports SKELETON Art 36's "duty to defend Hungary under conditions
set by law"; HU codes 96 only because the current Art XXXI wording is coded "other." The **tax duty**
is only constitutionalised by **7 EU** systems (Bulgaria, Croatia, Cyprus, Italy, Poland, Romania,
Spain) — most constitutions treat taxation as a *power*, not a citizen *duty* — so SKELETON Art 36's
"duty to contribute to public burdens" is a defensible-minority but well-precedented choice (and
100% among candidates). **Hostile-witness:** Hungary's current `BUILDSOC`=1 (Art O/XII.1, a duty to
"contribute to community tasks") is at **7% EUw** — present in only Belgium and Greece in the EU and
otherwise a post-socialist / Global-South marker; **SKELETON Art 36 omits it, which is the right call
(§4, §5).**

### 2e. Article 58 — civil service

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Meritocratic recruitment** `CIVIL`=1 | 30% | 19% | **19%** | 30% | 0% | **1** |
| no merit-recruitment clause `CIVIL`=2 | 52% | 65% | **66%** | 60% | 100% | — |

**On its narrow coded limb, constitutional merit-recruitment is a sub-20% minority (19% EUw) — but
the variable under-measures the article (caveat 5) and the adopters are heavyweight.** The 5 EU
systems coding `CIVIL`=1 are **Germany, Italy, Portugal, Slovenia, Spain** — the German
*Berufsbeamtentum* + Latin *concorso/oposición* tradition first-pass §9 names, four of them top-13 by
composite score, so the EUw (19%) ≈ raw EU (19%). HU codes `CIVIL`=1, but on inspection that is Art
XXIII.8's *equal-access-to-public-office* clause, not a German-style career-service guarantee — which
illustrates the caveat: the **equal-access** principle behind Art 58 is far more prevalent than 19%
(it lives in the equality module), so `CIVIL` is a floor, not a ceiling, for Art 58's support.

### 2f. Article 85 — independent regulatory authorities (media limb)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Constitutional media regulator** `MEDCOM`=1 | 16% | 15% | **16%** | 20% | 25% | **1** |
| State **may** operate media `GOVMED`=2 | 14% | 8% | **7%** | 15% | 0% | 98 |
| Media-market **pluralism** principle `MEDMARK_3`=1 | 6% | 0% | **0%** | 0% | 0% | 0 |

**A constitutionally entrenched media regulator is rare in the EU (16% EUw) — and Hungary is one of
the four that has one.** The EU adopters are **Greece, Malta, Poland, Portugal**; HU codes `MEDCOM`=1
(Art IX.3 — the body "supervising media services, press products and the infocommunications market",
i.e. the Media Council / NMHH). This is the **single most consequential cell in the topic** because
PLAN §7 and first-pass §4 flag exactly this institution as the Hungarian capture risk. SKELETON
Article 85 keeps the *category* (regulators "for sectors requiring expertise and insulation … incl.
media, competition, electronic communications, financial supervision") but reframes it as **permissive
+ independence-guaranteed by cardinal Act** rather than as a named standing body. The **competition /
e-comms / financial-supervision** limbs of Art 85 are **uncoded** (caveat 5), so 16% EUw measures only
the media limb — the rarest and most sensitive one.

### 2g. Article 86 — armed forces and defence

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Military / armed forces** mentioned `MILITARY`=1 | 86% | 100% | **100%** | 85% | 100% | **1** |
| **Commander-in-chief = Head of State** `COMCHIEF`=1 | 66% | 77% | **76%** | 55% | 100% | **1** |
| War **declared by first chamber** `WAR_4`=1 | 11% | 27% | **26%** | 0% | 75% | **1** |
| War **declared by head of state** `WAR_1`=1 | 40% | 50% | **50%** | — | — | 0 |
| War **approved by first chamber** `WARAP`=4 | 26% | 42% | **43%** | — | — | 8 |
| **Conscientious objection** exemption `NOMIL`=1 | 24% | 42% | **43%** | 15% | 75% | **1** |
| **Terrorism** special provision `TERROR`=1 | 14% | 8% | **8%** | 20% | 25% | 2 |

**Article 86's two coded design choices are Mainstream: the armed forces are mentioned in 100% of
the EU pool, and the Head of State is commander-in-chief in 76% EUw.** Hungary codes `MILITARY`=1 and
`COMCHIEF`=1 (Art 9.2 — President as C-i-C, with parliament holding the national-defence powers),
which is the parliamentary-republic civilian-control template (Germany, Italy, Greece, Poland, …).
On **war powers** the EU pool splits — 50% give the head of state the formal declaration (`WAR_1`) but
with **legislative approval** (`WARAP`=4, 43% EUw) — while Hungary takes the alternative route:
**parliament itself declares** (`WAR_4`=1) so no separate approval is needed (`WARAP`=8). Both routes
keep the legislature in the loop; HU's is the stronger-legislative variant (first-pass §5). **Two
cells the SKELETON Art 86 summary leaves implicit but Hungary already codes:** conscientious objection
(`NOMIL`=1, 43% EUw — a growing Defensible minority, §3) and the **absence** of a terrorism clause
(`TERROR`=2 — and at 8% EUw a terrorism provision is rare, matching first-pass §11's "avoid").

### 2h. Convergence checks (not in SKELETON misc — confirms omissions)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Right to **bear arms** `ARMS`=1 | 2% | 0% | **0%** | 5% | 0% | 2 |
| **Census** specified `CENSUS`=1 | 23% | 23% | **24%** | 35% | 0% | 2 |

**SKELETON's silences are correct.** A right to bear arms is held by **0 EU** systems (a US/Latin-
American outlier); a constitutional census clause sits at 24% EUw and first-pass §11 rightly assigns
it to statute. HU codes both 2 / omitted.

---

## 3. Provision durability (chronology evidence)

Method (as topics 04–06, 08–15): for every `cowcode`, each variable's values were walked in `year`
order across all coded country-years (1789–2025); residual codes skipped; consecutive identical
states collapsed; an adopt → deny transition counts as a repeal. A **within-system** repeal is one
inside the system's *current* `systid`; a **genuine current peer repeal** additionally requires the
peer's current in-force value to still be the denied value. Peer "repeals" across a `systid` break are
regime-replacement artefacts and are reported separately. The flip-flop bar (STYLE.md / `PLAN.md`
§3b; `_TEMPLATE.md` §5): **adopted-then-repealed in ≥ 3 systems ⇒ contentious flip-flop ⇒ Outlier.**

| Variable (art.) | all-time +/− | post-1990 net | genuine current **peer** repeals | of which **EU** |
|---|---|---:|---|---|
| `FLAG` (4) | +70 / −22 | **+13** | 0 | 0 |
| `ANTHEM` (4) | +73 / −9 | **+30** | 0 | 0 |
| `CAPITAL` (4) | +79 / −31 | **+17** | 0 | 0 |
| `CITREV_4` irrevocable (33) | +33 / −5 | (net +) | **1** (Czech Rep. 2002) | 1 |
| `CITDEP`=2 non-expulsion (33/34) | +21 / −13 | **+3** | 0 | 0 |
| `NATCIT` (33) | +54 / −34 | +12 | **3** (Luxembourg, Malta, Netherlands) | **3** |
| `ASYLUM` (35) | +68 / −22 | **+14** | 0 | 0 |
| `TAXES` duty (36) | +66 / −47 | **+13** | 0 | 0 |
| `MILSERV` duty (36) | +70 / −38 | **+4** | 0 | 0 |
| `BUILDSOC` duty (36) | +75 / −46 | +10 | 0 | 0 |
| `CIVIL` merit (58) | +66 / −54 | **+15** | 1 (Netherlands) | 1 |
| `MEDCOM` media reg. (85) | +39 / −9 | **+25** | 0 | 0 |
| `MILITARY` (86) | +13 / −8 | +1 | 0 | 0 |
| `NOMIL` consc.obj. (86) | +28 / −11 | **+13** | 0 | 0 |
| `TERROR` (86) | +29 / −5 | **+20** | 1 (Spain) | 1 |

### 3a. State symbols — adopt-only, never repealed within a system

`FLAG`, `ANTHEM`, `CAPITAL` are **net strongly positive** (+13/+30/+17 post-1990) with **zero
within-current-system repeals** in any system, peer or not. The handful of all-time "repeals"
(Greece, Poland on flag; Brazil, Chile, Denmark, Portugal on capital) are every one a `systid`-break
regime replacement, not a living system deleting its flag. **State-symbol enumeration is the most
durable pattern in the topic**: once a constitution names its flag/anthem/capital it keeps them. This
fully supports SKELETON Article 4. (Hungary's own trajectory: `flag`/`anthem`/`capital` move 2→1 at
the 1949 systid and stay 1 — a clean adopt, never reversed.)

### 3b. The one genuine flip-flop — `NATCIT` (Article 33), and why it is a relocation, not a
repudiation

`NATCIT` is **adopted-then-repealed within three living EU systems** — **Netherlands** (1814→2002),
**Luxembourg** (1868→2008), **Malta** (1964→2000), all currently coded 2 — which **crosses the
≥ 3-system contentious-flip-flop bar** and is the only variable in the topic that does. But every one
of the three is an **old constitution that, on modern consolidation, moved the naturalization rule
out of the constitution and into citizenship statute** — i.e. a shift from `NATCIT`=1 ("named") to
`NATCIT`=2 ("left to law"), the *same* statute-delegating choice **SKELETON Article 33 itself makes**
("naturalization available under conditions set by law"). The codebook is explicit that "'provides
for' includes … leaving the regulation to the legislative branch", so the flip is a *drafting-
granularity* migration, not a contested value, and the net trend is **+12 post-1990** (26 adoptions
vs 14 removals). **Hostile-witness: surfaced as a formal flip-flop trigger; interpreted as a
relocation that vindicates rather than threatens SKELETON's statute-reservation. The reader weighs
it (§6).**

### 3c. Citizenship protections — durable and growing

`CITREV_4` (express irrevocability) is **+33/−5 all-time** with **one** EU within-system repeal
(**Czech Republic 2002**) — strongly net-positive, growing, and the two non-peer repealers are
**Belarus (2022)** and **Kazakhstan (2017)**, i.e. authoritarian systems *removing* an
irrevocability guarantee, which (hostile-witness, the right way up) is a point *for* keeping it.
`CITDEP`=2 (non-expulsion) is +3 post-1990 with no genuine peer repeal. Both protections SKELETON
Art 33 expresses are durable.

### 3d. Duties — durable, with the socialist-residue caveat

`MILSERV` (defence duty, +4) and `TAXES` (tax duty, +13) are net-positive post-1990 with **zero**
within-system genuine repeals — their many all-time "repeals" are regime-replacement artefacts
(Argentina, Brazil, Chile, France, Greece, Poland, Portugal, Romania). `BUILDSOC` is **also**
net-positive (+10 post-1990) — but that growth is concentrated in post-socialist and Global-South
texts, and it is precisely the 7%-EUw clause Hungary kept and SKELETON drops; its durability is **not**
an argument for re-adopting it (the EU pool overwhelmingly codes it 2; §2d). Hungary adopted
`BUILDSOC`=1 only at the **2011** systid — a 2011-Fundamental-Law innovation, not a historical anchor.

### 3e. Civil service, media regulator, conscientious objection, terrorism — all *growing*

The four variables that read as sub-mainstream in §2 are, in the chronology, **growth areas, not
declining ones**:
- `CIVIL` (merit recruitment) is **+15 post-1990** — the single Netherlands within-system repeal
  aside, the post-authoritarian wave constitutionalised merit recruitment; this tempers the §2e
  sub-20% reading toward "small but rising Defensible minority."
- `MEDCOM` (media regulator) is **+25 post-1990** (29 adoptions, 4 removals, 0 genuine peer repeal) —
  **the fastest-rising variable in the topic.** Constitutional media regulators are spreading, which
  is a genuine counter-weight to the "16% EUw is rare" reading — *and simultaneously* the reason the
  abuse-resistance question (§4, §5) is live rather than academic: the institution is becoming normal
  even as Hungary's instance is the cautionary tale.
- `NOMIL` (conscientious objection) is **+13 post-1990**, no genuine repeal — a maturing right
  (first-pass §5).
- `TERROR` is **+20 post-1990** (24 adoptions since 1990, the post-9/11 wave) with one genuine EU
  repeal (**Spain**). It is rising fast — which the hostile-witness rule requires surfacing as a mild
  empirical counter-signal to SKELETON's (correct, per first-pass §11 and PLAN) decision to omit a
  terrorism clause.

### 3f. Durability summary

Nothing in the topic is a *declining* or *contested-value* provision in the EU pool. The single
formal flip-flop (`NATCIT`, §3b) is a statute-relocation that matches SKELETON's own choice. The
symbols, citizenship protections, asylum, defence/tax duties, and armed-forces existence are all
durable. The two abuse-relevant variables (`MEDCOM`, and to a lesser extent `CIVIL`) are **rising**,
which makes the §2 prevalence-floor readings *understate* their normalcy but does **not** resolve the
abuse-resistance question that prevalence cannot reach.

---

## 4. SKELETON design check

Scope: the 10 articles tagged `misc-provisions` — **4, 6, 33, 34, 35, 36, 58, 64, 85, 86**. Verdict
scale (`_TEMPLATE.md` §5): **Mainstream** ≥ 50% EUw + stable; **Defensible minority** 20–50% EUw +
durable where adopted + a topic-file/DECISIONS argument; **Outlier** < 20% EUw OR repealed in ≥ 3
systems. Per caveats 4–5, uncoded limbs are named as first-pass-governed, not scored.

| Art. | Design choice | Weighted EU prevalence | Durability | Verdict |
|---|---|---|---|---|
| **4** | Enumerate **flag** | `FLAG` 69% EUw; HU=1 | never repealed within a system (§3a) | **Mainstream** |
| **4** | Designate **capital** (Budapest) | `CAPITAL` 57% EUw; HU=1 | stable (§3a) | **Mainstream** |
| **4** | Name **anthem** | `ANTHEM` 41% EUw; HU=1 | +30 post-1990, no repeal (§3a) | **Defensible minority** (post-1989 enumeration norm; first-pass §1) |
| **4** | **Coat of arms; national holidays** | **uncoded** | — | **Not testable; first-pass §1 governs.** No CCP variable for emblem or holidays. |
| **4** | Heraldic detail → **cardinal Act**; **no motto, no border blazon** | `MOTTO` 7%, `TERR` 4% EUw | — | **Mainstream-prudent.** SKELETON omits exactly the two rare items; delegation flagged in §6. |
| **6** | Citizenship principle + protection against **arbitrary deprivation** | `CITREV_4` 22% EUw; HU=1 | +33/−5, only Czech-2002 EU drop (§3c) | **Defensible minority** (Hungary's exact post-communist cohort) |
| **6** | Duty to **protect citizens abroad** | **uncoded** (diaspora; no variable) | — | **Not testable; first-pass §3 governs** (civic-frame recommendation). |
| **33** | **Naturalization** by statute | `NATCIT`=2 statute-route 58% EUw; HU=96 | flip-flop trigger but relocation (§3b) | **Mainstream as practice.** The ≥3-system `NATCIT` flip is a statute-migration SKELETON shares; surfaced §3b/§6, not a substantive Outlier. |
| **33** | **No deprivation of birthright citizenship without consent** | `CITREV_4` 22% EUw; HU=1 | durable, growing (§3c) | **Defensible minority** |
| **34** | Foreigners enjoy rights except where **reserved to citizens** | **uncoded** | — | **Not testable; first-pass §3 governs.** No "rights-extend-to-aliens" variable. |
| **34** | (expulsion limb) | `CITDEP`=2 23% EUw; HU=2 | +3 post-1990, no peer repeal (§3c) | **Defensible minority** (supports a no-expulsion clause) |
| **35** | **Right of asylum** + non-refoulement | `ASYLUM` 53% EUw; HU=1 | +14 post-1990, 0 genuine repeal (§3) | **Mainstream** |
| **36** | Duty to **defend Hungary** | `MILSERV` 69% EUw; HU=96 | +4 post-1990, no peer repeal (§3d) | **Mainstream** |
| **36** | Duty to **contribute to public burdens** | `TAXES` 25% EUw; HU=96 | +13 post-1990, no peer repeal (§3d) | **Defensible minority** (tax-as-duty is the minority frame; first-pass §11) |
| **36** | Duty of **loyalty to Constitution/laws** | **uncoded** | — | **Not testable; first-pass governs.** No fidelity-duty variable. |
| **58** | Civil service on **merit + neutrality** | `CIVIL` 19% EUw; HU=1 | **+15 post-1990, rising** (§3e) | **Defensible minority** — *not* a true Outlier: the variable under-measures (caveat 5; equal-access lives in `EQUALGR`), adopters are top-rank (DE/ES/PT/SI/IT), and the trend is up. The bare <20% is surfaced per hostile-witness. |
| **64** | **Legal profession** independent + self-regulating | **uncoded — no CCP variable at all** | — | **Not testable; first-pass §11 governs.** CCP blind spot (caveat 4). |
| **85** | **Independent regulators** (media/competition/e-comms/finance) by cardinal Act, independence guaranteed | `MEDCOM` 16% EUw (media limb only); HU=1; other limbs **uncoded** | **+25 post-1990, fastest-rising** (§3e); 0 genuine repeal | **Outlier on prevalence / flag for human review on abuse-resistance.** Sub-20% EUw *and* the precise PLAN §7 capture vector (HU's Media Council). The rising trend and the permissive+independence framing mitigate; the decisive axis is abuse-resistance, not prevalence. See §5. |
| **86** | Armed forces exist | `MILITARY` 100% EUw; HU=1 | universal | **Mainstream** |
| **86** | **Civilian command** (Head of State C-i-C) | `COMCHIEF`=1 76% EUw; HU=1 | stable | **Mainstream** |
| **86** | (conscientious objection, implicit) | `NOMIL` 43% EUw; HU=1 | +13 post-1990 (§3e) | **Defensible minority** — surfaced as a candidate to make explicit (§5). |

**Overall.** **Eight of the ten articles are Mainstream or durable Defensible-minority, and Hungary
already codes the protective values on every well-covered one** (symbols, irrevocability, non-
expulsion, asylum, defence duty, military, civilian command). **Two articles need human eyes for
reasons prevalence alone can mislead on:**
- **Article 58 (civil service)** reads as a 19%-EUw Outlier *only because the coded variable is the
  narrow merit-recruitment limb*; the equal-access principle behind it is far more common, the five
  adopters are heavyweight, and the trend is rising. Treated as **Defensible minority**, with the
  sub-20% honestly surfaced.
- **Article 85 (media/independent regulators)** is the genuine **flag-for-review**: a constitutional
  media regulator is rare in the EU (16% EUw) **and** is exactly Hungary's documented abuse vector.
  The prevalence is rising, and SKELETON's permissive + independence-guaranteed framing is a
  deliberate de-risking of the inherited NMHH — but whether the *category* belongs in the constitution
  at all is a PLAN §7 judgement the data cannot make. **Escalated to §5/§6.**
- **Articles 34 and 64** are partly/wholly **uncoded**; the first-pass file carries them, and §4 does
  not pretend otherwise.

---

## 5. Candidate additions

The §6 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article covers.** Running
that test across every variable in §1: the only patterns above 66% EUw are **`MILITARY` (100%)**,
**`COMCHIEF`=1 (76%)**, **`FLAG` (69%)**, and **`MILSERV` defence-duty (69%)** — and **all four are
already covered** by SKELETON Articles 86, 86, 4, and 36 respectively. **There is therefore no
prevalence-driven must-add in this topic.** Everything below is either a sub-threshold pattern or an
uncoded first-pass item, surfaced for the human reader per the hostile-witness rule.

**Candidate additions (surfaced; none mandatory):**

1. **No-expulsion-of-citizens + right of return (Article 33) — propose adding; Hungary already codes
   it.** `CITDEP`=2 is 23% EUw (Croatia, Ireland, Netherlands, Poland, Romania, Sweden), durable
   (§3c), and **Hungary's current Art XIV.1 already says "no Hungarian citizen may be expelled"**
   (`CITDEP`=2). SKELETON Art 33's summary covers *deprivation* of citizenship but is silent on
   *expulsion / right of return* — the second limb of first-pass §3's recommended citizenship clause.
   **Abuse-resistance (PLAN §7): favourable** (it is an individual protection, EU-free-movement-
   compatible). **Recommendation: propose adding the non-expulsion + right-of-return limb to Art 33**
   (or Art 6), since it is in the current text, near-costless, and would otherwise be silently
   dropped.

2. **Conscientious objection (Article 86 or rights catalogue) — defer to human, leaning add.**
   `NOMIL`=1 is 43% EUw and **rising** (+13 post-1990; Austria, Croatia, Cyprus, Czech, Estonia,
   Germany, Malta, Portugal, Romania, Slovakia, Slovenia), and **Hungary already codes it 1** (Art
   XXXI.3 — alternative service). First-pass §5 recommends constitutionalising it. SKELETON Art 86 is
   silent. **Abuse-resistance: favourable/neutral.** **Recommendation: defer to human** — it is a
   Defensible-minority right Hungary already has, but it likely belongs in the **rights catalogue**
   (Part II) rather than the defence article; flag the placement question.

3. **Coat of arms / national holidays in Article 4 — no CCP signal; first-pass governs.** Both are in
   SKELETON Art 4 but **uncoded** by CCP (caveat, §1a), so the data can neither support nor warn. No
   action beyond noting CCP cannot validate this limb.

**Hostile-witness — patterns to *avoid* (the data's warnings and Hungary's residues):**

4. **Do not constitutionalise a standing media regulator the way the current text does (Article 85).**
   `MEDCOM`=1 is **16% EUw** and, although *rising* (§3e), the four EU adopters are not the systems
   Hungary should model on this axis, and Hungary's own `MEDCOM`=1 instance — the Media Council /
   NMHH (Art IX.3) — is the **PLAN §7 / first-pass §4 capture vector** (cf. the ECtHR church-
   recognition analogue). SKELETON Art 85's permissive, independence-guaranteed, cardinal-Act framing
   is already a de-risking of this. **Recommendation: keep Art 85 permissive and independence-anchored;
   do *not* name or entrench a specific media authority; surface to the human whether the media limb
   should be in the constitution at all, given 16% EUw + the abuse history.** Decisive axis is
   abuse-resistance, not prevalence.

5. **Do not add a terrorism clause (Article 86). Surface that the data shows it rising.** `TERROR`=1
   is **8% EUw** but **+20 post-1990** (the fastest non-media riser, post-9/11). First-pass §11 and
   PLAN say avoid; SKELETON omits it (HU=2). The hostile-witness duty is to report the *rising trend*
   as a mild empirical counter-signal — but the recommendation stands: **do not add**; terrorism
   belongs in emergency-powers (topic 10) and criminal-procedure (topic 02), not in a standing
   armed-forces article.

6. **Do not re-adopt the build-society duty (Article 36). SKELETON's omission is correct.**
   `BUILDSOC`=1 is **7% EUw** (Belgium, Greece only in the EU), is a post-socialist/Global-South
   marker, and Hungary carries it (`BUILDSOC`=1, Art O/XII.1, a 2011 innovation). **Recommendation:
   keep it dropped**, exactly as SKELETON Art 36 does.

7. **Do not add a right to bear arms or a census clause.** `ARMS`=0% EUw, `CENSUS`=24% EUw and
   statute-appropriate (first-pass §11). SKELETON omits both. **Keep omitted.**

**What SKELETON already does well and should not lose:** the three-symbol + capital enumeration with
heraldic detail delegated to cardinal Act (Art 4, Mainstream/durable); the citizenship *protections*
Hungary's cohort shares (irrevocability `CITREV_4`, non-expulsion `CITDEP`=2; Arts 6/33); the
Mainstream asylum guarantee (Art 35, `ASYLUM` 53% EUw); the Mainstream defence duty (Art 36,
`MILSERV` 69% EUw) **without** the socialist build-society residue; and the Mainstream armed-forces +
civilian-command frame (Art 86, `MILITARY` 100%, `COMCHIEF` 76% EUw).

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or CROSS-REFS (per
`_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Record the state-symbol package as Mainstream/durable.** `FLAG` 69% EUw, `CAPITAL` 57% EUw,
  `ANTHEM` 41% EUw, all with **zero within-system repeals ever** (§2a, §3a); the full {flag, anthem,
  capital} triple is the post-1989 Central European norm and Hungary codes all three. SKELETON Art 4's
  enumeration-with-cardinal-Act-detail is on firm ground; motto (7%) and border blazon (4%) correctly
  omitted.
- **Record the citizenship-protection cohort.** Express irrevocability (`CITREV_4` 22% EUw) and
  non-expulsion (`CITDEP`=2 23% EUw) are Defensible minorities held by Hungary's exact post-communist
  peers and by Hungary's current text; both durable, the latter the limb Art 33 currently omits (see
  candidate add §5.1). Note the authoritarian-mirror signal: Belarus (2022) and Kazakhstan (2017)
  *removed* irrevocability (§3c).
- **Record the `NATCIT` flip-flop interpretation.** `NATCIT` is adopted-then-repealed in **3 EU
  systems** (Netherlands, Luxembourg, Malta), crossing the ≥3 bar — **but each is a migration of the
  naturalization rule from constitution to statute, the same statute-reservation SKELETON Art 33
  makes** (§3b). Surfaced as a formal trigger, interpreted as a relocation; not a reason to change
  Art 33.
- **Record the two hostile-witness residues Hungary carries and SKELETON changes.** `MEDCOM`=1 (the
  Media Council, Art IX.3 — 16% EUw, PLAN §7 capture vector) and `BUILDSOC`=1 (build-society duty,
  Art O/XII.1 — 7% EUw socialist residue). SKELETON keeps the *regulator category* but reframes it
  (Art 85) and *drops* the build-society duty (Art 36); both are defensible, and the media-regulator
  question should be escalated, not closed.
- **Record the coverage gaps.** CCP has **no variable** for the legal profession (Art 64), foreigners'
  general rights (Art 34), a loyalty/fidelity duty (Art 36), the coat of arms or national holidays
  (Art 4), or the competition/e-comms/financial-supervision regulators (Art 85). CCP silence on these
  is **not** weak support; the first-pass file governs each.

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for Articles 4, 6, 33 (deprivation limb),
  35, 36 (defence/tax duties), or 86. Each is Mainstream or durable Defensible-minority.
- **One affirmative candidate addition (§5.1):** add the **no-expulsion-of-citizens + right-of-return**
  limb to **Article 33** (or 6) — Hungary already codes it (`CITDEP`=2, Art XIV.1), it is a durable
  23%-EUw protection, and it is the limb first-pass §3 flags that the current Art 33 summary omits.
- **One placement question to defer (§5.2):** **conscientious objection** (`NOMIL` 43% EUw, HU=1,
  rising) — make explicit, but likely in the Part II rights catalogue rather than Art 86.
- **One escalation, not an edit (§5.4):** **Article 85's media-regulator limb.** A constitutional
  media regulator is 16% EUw and is Hungary's PLAN §7 abuse vector; SKELETON's permissive+independence
  framing de-risks it, but whether the media limb belongs in the constitution is a human judgement.
  Surface; do not decide.

**Drafting-reconciliation flags (the "cardinal Act" pattern — same tension topics 13/14/15 flagged):**

- **Article 4** delegates heraldic/technical symbol detail to "a cardinal Act", and **Article 85**
  establishes independent regulators "by cardinal Act." Both should be checked against **Article 42a's
  closed list** of cardinal-Act matters (electoral system 38, committees of inquiry 41, Constitutional
  Court procedure 68, National Election Commission 75, states of exception 87–90, EU participation 93).
  Neither *state symbols* nor *independent regulatory authorities* is on that list as extracted, so the
  drafter must either (a) add them to the Art 42a enumeration, (b) rely on Art 42a's "such other
  matters as this Constitution expressly designates" catch-all, or (c) downgrade the detail to ordinary
  law. **This is the same cardinal-Act naming tension flagged for topics 13 (Arts 79–80), 14 (Arts
  84–85), and 15 (Art 100)** — a job for the consistency-pass / cross-reference-audit workflow, not
  this session.
- **Cross-reference note.** Article 6 `cross_refs_out:[33]` / `cross_refs_in:[33]` and Article 33's
  reciprocal `[6]` are internally consistent. Article 86 `cross_refs_out:[87,88]` (to emergency/war
  powers) is consistent with the `WAR_*`/`WARAP` split (§2g). Articles 4, 34→[35], 35→[34], 36, 58, 64,
  85 carry the expected light/empty cross-refs. A job for the cross-reference-audit workflow.

**On the contentious-flip-flop test:** exactly one in-scope variable, **`NATCIT`** (Art 33), crosses
the ≥3-system bar (Netherlands, Luxembourg, Malta) — and §3b establishes the three are statute-
relocations matching SKELETON's own design, so it is surfaced as an interpretation question, not
asserted as a disqualifying flip-flop. No other variable reaches three genuine current peer repeals.

---

*Pass-2 session 16. Miscellaneous provisions is the residual topic, and the evidence base is
deliberately uneven: CCP scatters the 10 misc-tagged articles across five modules, codes four of them
well (symbols, citizenship protections, asylum, armed forces — all Mainstream or durable Defensible-
minority, and matching Hungary's coded protective values), codes three thinly with **narrow**
variables that under-measure the article (civil service `CIVIL` 19% EUw; the media limb of the
regulators article `MEDCOM` 16% EUw; foreigners via `CITDEP`/`ASYLUM` only), and codes one — the
legal profession (Art 64) — **not at all.** What the data **can** say is reassuring and converges with
the first-pass file: state symbols are the most durable pattern in the set (never repealed within a
living system), asylum and the defence duty are EU-Mainstream, and Hungary already carries the
citizenship protections (irrevocability, non-expulsion) its post-communist cohort shares. The one
formal flip-flop (`NATCIT`, repealed in NL/LU/MT) dissolves on inspection into a constitution→statute
migration that SKELETON Art 33 itself performs. The genuinely live items are the two hostile-witness
ones the data surfaces but cannot resolve: Hungary's **constitutional media regulator** (`MEDCOM`=1,
16% EUw, *rising* +25 post-1990, and the PLAN §7 capture vector that SKELETON Art 85 keeps as a
category while reframing for independence), and the **build-society duty** (`BUILDSOC`=1, 7% EUw
socialist residue Hungary kept and SKELETON rightly drops). The single affirmative gap worth the
drafter's attention is small and safe: the **non-expulsion-of-citizens / right-of-return** limb
(`CITDEP`=2, 23% EUw) that Hungary's current Art XIV.1 already states and SKELETON Art 33 currently
omits. Everything uncoded — the legal profession, foreigners' general rights, the loyalty duty, the
coat of arms and holidays, and the non-media regulators — lives in `research/topics/misc-provisions.md`,
where CCP can neither help nor warn.*

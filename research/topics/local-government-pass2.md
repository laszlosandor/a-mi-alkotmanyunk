# Topic 08 — Local Government (pass 2)

*Quantitative complement to `research/topics/local-government.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, Weimar Germany 1945, the pre-1871 German
principalities, Great Colombia 1830, Republic of Vietnam 1975, Orange Free
State, Transvaal, etc.). Dropping those 15 leaves **N = 200 in-force
constitutions** — the same denominator topics 01, 03, 04, 05 and 06 pass-2 use.

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value coded for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as
amended, coded year 2023).

**The coding caveat that dominates this topic — read first.** CCP v5 has **no
dedicated local-government module**. Everything it codes about subnational
government lives in one short block, **Federalism → General Structure**
(codebook pp. 97–98), built to describe *federal architecture*, not municipal
self-government. A full-text search of the 158-page codebook returns the words
"local", "municipal", "subnational" and "province" on **one page only** (p. 98,
the `FEDERAL` checkbox); "self-government", "self-govern" and "decentral" appear
**nowhere**. Consequently CCP codes only two decision-relevant facts about
Articles 70–73: **(a) whether the constitution *recognises* a local/municipal
tier** (`FEDERAL_1`) and **(b) whether it *recognises* an intermediate/regional
tier** (`FEDERAL_2`). The *substance* of Part X — elected councils (Art 71),
local competences and local taxes (Art 72), own revenues, sufficient central
transfers, and legality-only state supervision (Art 73) — is **entirely
uncoded**. For all of it the first-pass qualitative file remains the governing
evidence. This makes the topic structurally like the executive (topic 06): a
handful of testable cells, with the abuse-resistance machinery invisible to CCP.

The `FEDERAL_1/2/3` columns are checkbox sub-options of one question (`1` =
checked, `0` = not checked, blank = the whole federalism block uncoded). Rates
count the "adopted" value(s) over N = 200; residual/blank codes fall into the
denominator but not the numerator, as in topics 04–06.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). One section supplies
nearly all of them: **Federalism → General Structure (97–98)**, with the
**Secession and Accession (98)** and **Autonomy of Indigenous Groups (99)**
sub-sections for the territorial-integrity and indigenous-autonomy checks.

| CCP variable | # | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[FEDUNIT]` | v384 | Federalism → General Structure (97) | 1 Federal / 2 Confederal / **3 Unitary** / 96 other / 98 not specified | (context: Art 1) |
| `[FEDERAL_1]` | v385 | Federalism → General Structure (97) | checkbox: constitution **recognises Local/Municipal government** (1 / 0) | **70, 71, 72** |
| `[FEDERAL_2]` | v385 | Federalism → General Structure (97) | checkbox: recognises **Subsidiary units (regions, states, provinces)** (1 / 0) | **71** |
| `[FEDERAL_3]` | v385 | Federalism → General Structure (97) | checkbox: recognises **Autonomous Indigenous Groups** (1 / 0) | (negative check) |
| `[FEDSEP]` | v387 | Federalism → General Structure (97–98) | 1 national law superior / 2 subnational superior / 3 depends on topic / 99 N/A | (context) |
| `[FEDREV]` | v388 | Federalism → General Structure (98) | 1 central review of constituent-unit legislation / 2 No / 99 N/A | 73 (loose) |
| `[SECCESS]` | v389 | Federalism → Secession (98) | 1 subsidiary units only / 2 unspecified / **3 no secession** / 98 not specified | (context) |
| `[ACCESS]` | v391 | Federalism → Secession (98) | 1 provides for **accession of territory** / 2 No | (context) |
| `[INDPOLGR_1..7]` | v411 | Federalism → Autonomy of Indigenous Groups (99) | checkboxes (vote, central representation, parties, tax exemption, internal governance, cultural rights …); asked only if `FEDERAL_3`=1 | (negative check) |
| `[INDCIT]` | v412 | Federalism → Autonomy of Indigenous Groups (99) | 1 indigenous groups granted full citizenship | (negative check) |

**Concepts in scope that CCP v5 does NOT code** (the bulk of Part X; honest
gaps, revisited in §4/§5). For each, the first-pass file is the governing
evidence:

- **Direct, universal, equal, secret election of the local representative body**
  (Article 71). No local-elections variable exists anywhere in the codebook
  (first-pass §2b).
- **Term length of local councils** (Article 71; first-pass §2b notes the
  four-year European default).
- **EU citizens' right to vote and stand in local elections** (Article 71;
  first-pass §2c — TFEU Art 22(1), constitutionalised in DE/AT/HR/LV/LT).
- **Local competences / open-competence clause / local services / spatial
  planning** (Article 72; first-pass §2a, §2g).
- **The right to set local taxes within statutory limits** (Article 72;
  first-pass §2e — DE Art 28(2), PL Art 168).
- **Own revenues, share of state taxes, fiscal equalisation** (Article 73;
  first-pass §2e).
- **The financial connectivity rule** — funded mandates: delegated duties must
  come with transferred funds (Article 73; first-pass §2e, named the
  *highest-yield clause in the entire corpus*: FR Art 72-2, PL Art 167(4),
  EE Art 154(2)).
- **State supervision limited to legality review** (Article 73; first-pass §2i —
  Greece Art 102, the model formulation).
- **Legal personality, property, and court protection of self-government**
  (first-pass §2f — PL Art 165, LT Art 122).
- **Power to issue locally-binding ordinances** (first-pass §2g — SK Art 68,
  PL Art 87+94).
- **Right of local authorities to associate and cooperate** (first-pass §2h).
- **Boundary-change consent / local referendum** (first-pass §2j, §6d —
  EE Art 158, BG Art 136(3); a named Hungarian abuse vector).
- **Anti-targeting** — a single-municipality law requires that municipality's
  consent (first-pass §4f, §6d — Japan Art 95).
- **Subsidiarity** as a competence-assignment principle (first-pass §3, §6a.5 —
  Italy Art 118).
- **Capital-city special status** for Budapest (first-pass §3 — combined
  county-tier and municipal-tier functions).

CCP captures, in short, only whether a constitution *names* a local tier and an
intermediate tier — not how local government is elected, empowered, financed,
protected, or supervised.

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the "adopted" value. `raw` = over N = 200;
`EU` = over the 26 members; **`EUw`** = composite-score-weighted within the
EU-26; `nEU` (n = 20) and `cand` (n = 4) are raw. `HU` = Hungary's coded value.

### 2a. The two decision-relevant cells — tier recognition (Articles 70, 71)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Recognises a **local / municipal** tier (`FEDERAL_1`=1) | 72% | 100% | **100%** | 75% | 100% | **1** |
| Recognises a **subsidiary / regional** tier (`FEDERAL_2`=1) | 60% | 54% | **53%** | 75% | 50% | **0** |
| Recognises **both** tiers — true two-tier in CCP (`FEDERAL_1`=1 & `FEDERAL_2`=1) | 49% | 54% | **53%** | 55% | 50% | **0** |
| Recognises **neither** tier | 17% | **0%** | **0%** | 5% | 0% | 0 |

**`FEDERAL_1` is the strongest cell in the topic: every one of the 26 EU
constitutions recognises a local/municipal tier (100% EUw).** There are no EU
exceptions — the 41 non-recognising systems in the raw count are all outside the
peer pool. Hungary already codes `1` (its `federal_article` points to Fundamental
Law Arts 31–35). This is the European floor the first-pass file (§2a) described,
and the European Charter of Local Self-Government underwrites it.

**`FEDERAL_2` is the one cell where Hungary diverges from the design.** A bare
EU majority — **14 of 26, 53% EUw** — constitutionally recognises an
intermediate/regional tier (Austria, Belgium, Bulgaria, Czech Republic, Finland,
France, Germany, Greece, Italy, Netherlands, Portugal, Slovakia, Slovenia,
Spain). **Hungary codes `0`**: the 2011 Fundamental Law constitutionalises only
generic "local governments" and leaves the county (`megye`) tier to a cardinal
Act, so CCP records no constitutionally-named upper tier. Hungary's panel shows
`FEDERAL_2`=0 **stable across the whole current system since 1949** (§3) — the
county tier has never been a constitutionally-enumerated unit. **SKELETON Art 71
("Hungary is divided into municipalities and counties") moves Hungary 0 → 1**,
joining the 53%-EUw two-tier majority. Its direct comparators code it explicitly:
**Slovakia** Arts 64–65 (`municipality` + `superior territorial unit`) and
**Slovenia** Arts 64/139. See the §4 hostile-witness note on the coding
undercount and the Polish/Irish alternative.

### 2b. The negative check — indigenous autonomy (correctly absent)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Recognises **Autonomous Indigenous Groups** (`FEDERAL_3`=1) | 14% | 15% | **15%** | 15% | 0% | **0** |
| └ indigenous **right to internal governance** (`INDPOLGR_6`=1) | 6% | 12% | **11%** | 5% | 0% | — |
| └ indigenous **cultural rights** (`INDPOLGR_7`=1) | 8% | 8% | **8%** | 15% | 0% | — |

`FEDERAL_3` is a **15%-EUw minority** — the 4 EU adopters are Belgium, Finland
(Sámi), Portugal (the Azores/Madeira autonomous regions, coded here) and Slovenia
(the autochthonous Italian and Hungarian communities). SKELETON Part X contains
no indigenous-autonomy provision and **Hungary codes `0`**. This confirms the
**correct absence** the session brief flagged: constitutionally-entrenched
indigenous/autochthonous self-rule is not an EU norm and does not map onto the
Hungarian case (national-minority self-governments are a separate institution,
which CCP folds into Hungary's `federal_comments`, not into `FEDERAL_3`).

### 2c. Structural and territorial context (not Part X design choices)

| Pattern | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| State labelled **Unitary** (`FEDUNIT`=3) | 29% | 38% | **37%** | 10% | 25% | 98 |
| State labelled **Federal** (`FEDUNIT`=1) | 11% | 12% | **12%** | 20% | 0% | — |
| Form **not specified** (`FEDUNIT`=98) | 52% | 50% | **51%** | 60% | 75% | **98** |
| National law **superior** in conflict (`FEDSEP`=1) | 30% | 38% | **39%** | 35% | 25% | 1 |
| Central **review of subnational legislation** (`FEDREV`=1) | 24% | 38% | **38%** | 20% | 50% | 1 |
| Secession **explicitly barred** (`SECCESS`=3) | 24% | 35% | **33%** | 10% | 75% | 98 |
| **Accession of territory** provided (`ACCESS`=1) | 14% | 8% | **6%** | 25% | 0% | 2 |

A **majority of EU constitutions (51% EUw) do not use the federal/unitary
label** at all, and **Hungary is among them** (`FEDUNIT`=98). Explicit "Unitary"
is the post-communist + Iberian cluster (Bulgaria, Czech Republic, Croatia,
Estonia, Lithuania, Poland, Portugal, Romania, Slovakia, Spain); the 3 federal EU
states are Austria, Belgium, Germany. SKELETON Part X does not declare Hungary
unitary, which is mainstream. `FEDSEP`/`FEDREV` are federal-systems variables
(coded `1` for Hungary but tangential to Part X). On territorial integrity,
**`ACCESS`=1 — a constitutional provision for taking in outside territory — is a
6%-EUw rarity, and SKELETON correctly contains none** (Hungary codes `2`, no
clause); given the Hungarian irredentist history flagged in
`hungarian-baseline.md` §1/§4, this absence is a quiet positive (the one modern
peer change on `ACCESS` is France *dropping* its clause, §3).

---

## 3. Provision durability (chronology evidence)

Method (identical to topics 04–06): for every `cowcode`, each variable's values
were walked in `year` order across all coded country-years (1789–2023); residual
codes skipped; consecutive identical states collapsed; an **adopt → explicit-deny
transition counts as a repeal**. A transition is **within-system (W)** only when
**both endpoints share the country's currently-in-force `systid`** — a genuine
within-system amendment-out, as distinct from a regime-replacement recode at a
new constitution's first year. The decision-relevant slices are (a)
within-current-system stability, (b) modern (≥1990) within-system removals among
**peers** (EU ∪ nEU ∪ cand), and (c) net direction post-1990.

### 3a. The two decision-relevant variables are durable, with ZERO modern peer removals

- **`FEDERAL_1` (local-tier recognition, Art 70): net +25 post-1990; zero modern
  within-system peer removals.** Of 59 all-time adopt→deny transitions, **only
  one is within-system**, and it is non-peer (**Rwanda 2004→2005**); the other 58
  are regime-replacement recodes at new constitutions, overwhelmingly outside the
  peer pool. **No EU member, non-EU democracy, or candidate has ever amended
  local-government recognition out of its current constitution.** This is the
  durability profile of an anchor provision: universal in the EU (§2a) *and*
  spreading (+25) *and* never repealed by a peer.
- **`FEDERAL_2` (intermediate-tier recognition, Art 71): net +0 post-1990; zero
  modern within-system peer removals.** The 3 all-time within-system repeals are
  all non-peer and authoritarian/idiosyncratic (**Armenia 2004→2005, Rwanda
  2004→2005, North Korea 1997→1998**). Among peers, no one has amended an
  intermediate tier out of its current system. The flat net (+0) is the expected
  signature of a *structural* choice rather than a rights-progress provision —
  some states have a constitutional regional tier, some leave it to statute, and
  that distribution is stable, not trending. **Durable where adopted.**

### 3b. The negative-check and context variables

- **`FEDERAL_3` (indigenous autonomy): net +12** (spreading, driven by Andean and
  other non-European constitutions), with one modern within-system peer
  transition — **Spain 1991→1992**, a recode artefact around the
  autonomous-communities classification rather than a repudiation. At 15% EUw and
  irrelevant to the Hungarian case, this does not bear on SKELETON.
- **`FEDREV` (central review of subnational legislation): net +6**, with two
  modern within-system peer transitions — **Spain 1991→1992** and **Romania
  2002→2003** — both recode artefacts at constitutional-revision boundaries of a
  federal-systems variable tangential to Part X.
- **`FEDUNIT` (unitary label): net −2**, only 13 transitions all-time, zero peer
  within-system changes — near-frozen and not a Part X choice.
- **`SECCESS` (secession barred): net +7**, zero peer within-system changes —
  more constitutions are explicitly barring secession over time.
- **`ACCESS` (accession of territory): net +5**, with one modern within-system
  peer removal — **France 1999→2000** dropping its accession clause. At 6% EUw
  and contracting among peers, this corroborates SKELETON's (correct) silence on
  territorial accession.

**Summary.** On the only two variables that test a Part X design choice, the
record is uniformly positive: `FEDERAL_1` is durable-and-spreading with no peer
ever repealing it; `FEDERAL_2` is durable-where-adopted with no peer ever
repealing it. There is **no contentious flip-flop** anywhere in the topic's coded
surface (no provision adopted-then-repealed in ≥3 peer systems).

---

## 4. SKELETON design check

Scope: the four articles tagged `local-government` — **70, 71, 72, 73** (Part X).
Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥50% EUw + stable;
**Defensible minority** 20–50% EUw + durable where adopted; **Outlier** <20% EUw
OR repealed in ≥3 peer systems. Every testable cell points to a §2/§3 number; the
recurring entry is **"uncoded"**, because CCP does not reach the substance of
Articles 71–73.

### Article 70 — Principle of local self-government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Local communities have the right of self-government, administered through elected councils within the framework of law | recognition of a local tier `FEDERAL_1`=1 **100% EUw** (2a); `HU`=1 | net +25; **zero peer removals ever** (3a) | **Mainstream** — the single most strongly-supported choice in the topic. Universal in the EU, durable, spreading, already Hungary's coding. The "elected councils" limb itself is uncoded (no local-elections variable) and rests on first-pass §2b. |

### Article 71 — Local authorities and their organs

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Two-tier structure: **"Hungary is divided into municipalities and counties"** | true two-tier `FEDERAL_1`&`FEDERAL_2` **53% EUw** (14/26: AT, BE, BG, CZ, FI, FR, DE, GR, IT, NL, PT, **SK**, **SI**, ES) (2a); `HU`=0 → Art 71 moves it to 1 | `FEDERAL_2` zero peer within-system removals; flat (+0) (3a/3b) | **Defensible majority — strengthens the Hungarian baseline.** A 53%-EUw choice, durable where adopted, with the first-pass file's preferred comparators (Slovakia, Slovenia) coding it explicitly. **Hostile-witness:** the strict CCP reading is a *bare* majority, and several top peers — **Ireland (rank 1), Poland (rank 14)** — plus de-facto two-tier **Romania and Croatia** are coded `FEDERAL_2`=0 because they constitutionalise only the basic municipal unit and leave the upper tier to statute. The CCP coding is therefore a conservative undercount of two-tier practice (RO/HR *have* counties), which cuts in Art 71's favour; but the Polish/Irish "name the municipality, leave the upper tier to ordinary/cardinal law" path remains the well-precedented minority alternative — exactly the "Belgian flexibility" the first-pass file (§6b) leaned toward. **Flag for human review: name counties in the Constitution (Slovak model, Art 71 as written) vs. constitutionalise only the municipality and leave the county tier to a cardinal Act (Polish model).** |
| Representative body elected by **universal, equal, direct, secret** suffrage; mayor / council president per law | **uncoded** — CCP has no local-elections variable (§1) | — | **Not testable.** First-pass §2b records universal, equal, direct, secret election of the council as *without exception* across the peer corpus; the EU-citizen franchise (first-pass §2c) and a four-year term default are likewise uncoded. |

### Article 72 — Powers and competences of local government

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Local governments manage local public affairs — local services, planning, **local taxes within the limits of law**, and matters conferred by law | **uncoded** — `FEDERAL_1` (recognition, 100% EUw) is the only proxy; no variable codes local competences or the local-taxation power (§1) | `FEDERAL_1` durable (3a) | **Not testable on substance; the recognition it presupposes is Mainstream.** The right to set local taxes within statutory limits (first-pass §2e: DE Art 28(2), PL Art 168) and the open-competence clause (DE Art 28(2), IT Art 118) are uncoded and rest on first-pass §2a/§2e/§2g. |

### Article 73 — Local finances and supervision

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Own revenues + **central transfers sufficient to perform tasks** (the connectivity rule) | **uncoded** — no fiscal-autonomy or funded-mandate variable (§1) | — | **Not testable — but this is the first-pass file's highest-value abuse-resistance clause** (§2e: FR Art 72-2, PL Art 167(4), EE Art 154(2)), and Art 73 contains it. A positive that rests entirely on the first-pass record. |
| **State supervision limited to verification of legality** | **uncoded** — CCP codes central *review of subnational legislation* (`FEDREV`, 38% EUw) but not a *legality-only* supervision standard (§1) | — | **Not testable.** First-pass §2i makes Greece Art 102 ("supervision … exclusively in the review of the legality") the model, and Art 73 adopts it. The closest coded proxy, `FEDREV`=1, is compatible (Hungary already codes it) but does not capture the load-bearing *legality-only* limit. |

**Overall.** **No in-scope SKELETON choice is an Outlier** (none is <20% EUw;
there is no ≥3-peer flip-flop anywhere in the topic). **Article 70 is
Mainstream** and the most strongly supported provision in the topic (100% EUw,
+25, zero peer removals). **Article 71's two-tier naming is a Defensible majority
(53% EUw) that *strengthens* the Hungarian baseline** by constitutionalising a
county tier the 2011 text leaves to cardinal law — with one genuine design
question for the human reader (name the counties, Slovak model, vs. leave the
upper tier to statute, Polish model). **Articles 72 and 73 are almost entirely
uncoded**: their substance — local competences, the local-taxation power, the
financial connectivity rule, and legality-only supervision — sits outside CCP's
federal-architecture lens and continues to rest on the first-pass file, which
rates the connectivity rule and the Greek legality-only standard (both present in
Art 73) the highest-priority abuse-resistance clauses in the corpus. The
indigenous-autonomy negative check (`FEDERAL_3`, 15% EUw) **confirms SKELETON's
correct silence**.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥66% of the weighted EU pool that no SKELETON
article covers**. On the **coded** surface there are **none**: the only
≥66%-EUw pattern is local-tier recognition (`FEDERAL_1`, 100% EUw), which
Article 70 already states; intermediate-tier recognition (`FEDERAL_2`, 53% EUw)
is below the bar and is covered by Article 71 regardless. CCP surfaces **no
quantitatively-qualifying omission**.

That is an artefact of CCP's thin coding, not evidence that Part X is complete.
The first-pass file (§6a) lists a dozen elements with broad EU convergence;
those that are **uncoded by CCP** cannot be scored here, but several are absent
from SKELETON Articles 70–73 and are load-bearing for abuse-resistance per
first-pass §6d. They are surfaced as **defer-to-human**, with the explicit note
that CCP can neither confirm nor rebut their prevalence:

1. **Boundary-change consent / local referendum** (first-pass §2j, §6d —
   EE Art 158, BG Art 136(3), SI Art 139). A *named* Hungarian abuse vector
   (redrawing county/municipal boundaries without local consent). **Absent from
   Articles 70–73** (SKELETON's only "boundary" clause is the electoral Boundary
   Commission in Art 75, unrelated). Abuse-resistance test (PLAN §7): passes —
   it constrains a simple majority. *Propose the human consider adding a
   boundary-consent clause to Part X.*
2. **Anti-targeting** — a single-municipality law of substantive effect requires
   that municipality's consent (first-pass §4f, §6d — Japan Art 95). **Absent.**
   The first-pass file calls it an "uncontroversial" Hungarian-specific
   addition. *Defer to human.*
3. **Subsidiarity** as the competence-assignment principle (first-pass §3,
   §6a.5 — Italy Art 118; also TEU Art 5(3)). **Absent from Articles 70–73.**
   The first-pass file says it "belongs in the Hungarian text regardless of how
   many tiers are listed." *Defer to human.*
4. **Capital-city special status for Budapest** (first-pass §3 — combined
   county-tier and municipal-tier functions, district structure to a cardinal
   Act). Budapest is **named as the capital in Article 6** (symbols), but Part X
   has **no** substantive special-status clause for it. *Defer to human.*
5. **Court protection and legal personality** of local self-government
   (first-pass §2f — PL Art 165, LT Art 122), **power to issue local
   ordinances** (first-pass §2g — SK Art 68), and the **explicit EU-citizen
   local franchise** (first-pass §2c). All uncoded; all absent from the current
   Article 71/72 text; lower-priority than 1–4. *Defer to human.*

What SKELETON **already does well, and should not lose:** Article 73 carries the
**two** clauses the first-pass file (§6d) rates highest for abuse-resistance —
the **financial connectivity rule** and **legality-only state supervision** —
even though both are CCP-invisible. Article 71's two-tier naming **adds** a
constitutional county tier the 2011 baseline lacks (§2a).

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or
CROSS-REFS (per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 71 — name the county tier vs. leave it to statute.** Record the
  choice between the Slovak model (constitutionalise "municipalities and
  counties", `FEDERAL_2`=1, 53% EUw, Art 71 as written) and the Polish/Irish
  model (constitutionalise the municipality only, leave the upper tier to a
  cardinal Act, `FEDERAL_2`=0, the "Belgian flexibility" of first-pass §6b). The
  current SKELETON text takes the Slovak path and thereby *strengthens* the
  Hungarian baseline (`hungarian-baseline.md` §6e rates the 2011 local-government
  framework "adequate"); the data make either path defensible (§2a, §4).
- **Part X abuse-resistance additions.** Decide whether to add the
  boundary-change-consent clause and the Japan-Art-95 anti-targeting clause that
  the first-pass file (§6d) flags as direct counters to named post-2010 Hungarian
  abuse patterns. CCP does not code either, so the decision rests on the
  qualitative record, not on a prevalence cell (§5).

**Possible SKELETON.md edits to propose (do not apply):**

- Consider adding **subsidiarity** (Italy Art 118) to Article 70 or 72, and a
  **Budapest special-status** clause to Part X (first-pass §3). Both are uncoded
  by CCP; both are first-pass recommendations not presently in Articles 70–73.

**No edit is warranted on prevalence/durability grounds.** Article 70 is
Mainstream; Article 71 is a Defensible majority that improves on the baseline;
Articles 72–73 are uncoded by CCP and govern by the first-pass file. The topic
contains **no Outlier and no contentious flip-flop**.

---

*Pass-2 session 08. The coded surface of this topic is unusually thin — two
testable cells (`FEDERAL_1`, `FEDERAL_2`) out of a four-article part — so the
weight of evidence for Part X remains in `research/topics/local-government.md`.
The next phase in `PLAN.md` §8 that touches this material is the
financial-connectivity rule's link to Article 80 (public finances / debt rule),
already cross-referenced from Article 73.*

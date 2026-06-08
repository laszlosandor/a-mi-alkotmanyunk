# Topic 15 — Transitional Provisions (pass 2)

*Quantitative complement to `research/topics/transitional-provisions.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe — read this first

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw filter returns
215 rows; the same **15 defunct systems** retained at a terminal `year < 1990` are dropped,
leaving **N = 200 in-force constitutions** — the identical denominator topics 01, 03–06, 08–14
pass-2 use, computed with the same reused walk (`logs/pass2_15_prevalence.py`,
`logs/pass2_15_durability.py`). Hungary is `cowcode` 310, latest in-force row coded `year` 2023,
`systid` 998 (the 2011 Fundamental Law as amended).

Three pools, from `research/country-weights.md`: **EU** (26 members = top-26 by composite score),
**nEU** (20 non-EU democracies, ranks 27–50), **cand** (4 accession candidates in the top-50).
"**EUw**" is the composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" reports Hungary's coded value. On this topic's single variable the
**EU-26 is fully coded** (`tranprov` splits 19/7 with zero EU NaN); **14 of the 200** systems
carry NaN (the usual ~7% missing-module share, here on the General-Characteristics module).

### The five caveats that govern every reading below

This is the **most design-blind topic in the entire pass-2 set.** Where topic 14 (oversight
bodies) had a dozen existence flags, transitional provisions are coded by CCP v5 with **exactly
one binary variable** — `v17 [TRANPROV]`, "does the constitution contain any transitional
provisions?" Everything that makes a transitional chapter good or dangerous — *which* bridging
rules, *what* it repeals, *how* it continues laws and offices, *whether* it prunes itself — is
uncoded. The chronology partly compensates, because transitional provisions are intrinsically
about constitutional *replacement events*, which the chronology codes richly. But the headline
must be stated plainly:

1. **CCP codes existence, not content.** `TRANPROV` is a single yes/no flag (1 / 2) with
   `_article`/`_comments` text fields. **There is no variable for entry-into-force mechanism,
   repeal of the predecessor, continuity of laws, continuity of institutions/officeholders,
   staggered first appointments, an implementing-legislation deadline, a cardinal-law conformity
   review, a judicial-retirement phase-in, or a sunset/pruning clause.** So **every operative
   choice in Articles 97, 98, 99, and 100 is CCP-invisible at the design level.** The first-pass
   file (§2 building blocks, §5 roster) governs all of it.

2. **`TRANPROV` keys on a *dedicated bridging section*, not on a minimal entry-into-force +
   repeal core.** This is the load-bearing subtlety. **Finland** — whose Chapter 13 (§§130–131)
   does exactly what SKELETON Articles 97–98 do (entry into force + repeal of four prior
   constitutional Acts) — codes **`TRANPROV`=2.** So a bare entry-into-force-plus-repeal-plus-
   continuity regime does **not** reliably register as `TRANPROV`=1; the flag captures the
   *fuller* institutional-bridging chapter (Articles 99–100-style). The existence-prevalence
   support in §2 therefore attaches to SKELETON's **whole** Part XVII (Arts 97–100 together),
   not to any one of the minimal articles alone (§4).

3. **The seven EU `TRANPROV`=2 systems are not counter-examples — they are the first-pass
   file's own typology, quantified.** **Croatia, Estonia, Finland, France, Latvia, Malta,
   Netherlands** code `TRANPROV`=2 (§2a). CCP's comment fields for all seven are blank, but the
   first-pass file explains each: **Estonia, Croatia, Latvia** house transitional logic in a
   *separate implementation act* (Type D); **Netherlands, France** *pruned* spent clauses to
   nothing (Type E); **Finland, Malta** keep only a *minimal* repeal/entry-into-force core
   (Type F). The mapping is the analyst's, drawn from the first-pass file — not from CCP — but
   it is exact, and it means the EU "non-adopters" mostly did **not** abolish the *function*;
   they relocated or minimised it.

4. **The chronology durability signal looks like a contentious flip-flop but is the opposite.**
   `TRANPROV` is adopted-then-repealed within four living EU systems (§3b) — which mechanically
   crosses STYLE.md's ≥3-system "contentious flip-flop" bar. But every one of those repeals is
   a **pruning or migration** event (spent clauses deleted, or logic moved to a separate
   statute), i.e. the **designed end-of-life** of a transitional chapter, not a repudiation of
   a contested rule. The hostile-witness rule requires surfacing the raw trigger *and* the
   interpretation; §3b and §4 do both, and the open question is escalated to HANDOFF for the
   human to weigh.

5. **Article 100's "cardinal Act" is a heightened-majority instrument that does not match the
   Art 42a cardinal-Act definition.** Uncoded by CCP, but a clean drafting-reconciliation flag:
   Article 100 delegates the detailed transitional regime to "a cardinal Act adopted with the
   **same majority required for the adoption of this Constitution**" — the Article 95
   constitution-amendment majority, *not* the ordinary two-thirds-of-all-members cardinal Act
   that Article 42a defines, and the matter is not on Art 42a's closed list (§6).

The honest summary: **CCP can confirm that *having* a transitional chapter is mainstream and
EU-near-universal (73% EUw), durable in the sense that no peer has ever abolished the function,
and that the *situation* Articles 97–99 address — replacing a predecessor constitution — is the
normal case (24/26 EU systems have done it). It is silent on every word of what those articles
actually say.**

---

## 1. Variables covered by this topic

Variable names quoted verbatim from `data/characteristics/codebook_v5.pdf` and
`data/chronology/codebook_v6.pdf` (page numbers are the codebooks' printed pages). The
characteristics binary codes **1 = Yes, 2 = No**; residual codes 96/97/98/99 fall in the `raw`
denominator but never the numerator.

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[TRANPROV]` | v17 | Constitutional Form & Structure (14) | constitution **contains transitional provisions** (1 Yes / 2 No / 97 UTD) — *the only characteristics variable for this topic* | **97, 98, 99, 100** (existence proxy for Part XVII as a whole) |
| `[TRANPROV_ARTICLE]` / `[TRANPROV_COMMENTS]` | — | (text fields) | which article(s); free-text note | 97–100 |
| `[EVNTTYPE]` | (chron.) | Chronology → event type (codebook_v6, p. 3) | **3 = New** (replacement of a constitution), **2 = Interim** (explicitly temporary), **1 = Amendment**, 5 Reinstated, 7 Suspension — the **entry-into-force / repeal pattern** at the *event* level | 97 (repeal-of-predecessor situation); 100 (interim route) |
| `[SYST]` / `[SYSTID]` / `[SYSTYEAR]` | (chron.) | Chronology → system id (codebook_v6, p. 3) | constitutional-system boundaries; used to separate within-system pruning from regime-replacement in the durability walk | 97–100 |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; the first-pass file governs each,
revisited in §4/§5):

- **Entry into force** — date or mechanism (Art 97, first limb). No variable. First-pass §2.1.
- **Repeal of the predecessor** constitution (Art 97, second limb — repeal of the 2011
  Fundamental Law). No clause-level variable; the chronology `evnttype = New` is the only proxy,
  and it sees the *event*, not the *clause*. First-pass §2.2.
- **Continuity of laws** "subject to consistency" (Art 98). No variable. First-pass §2.3
  (Ireland Art 50 model).
- **Continuity of institutions / officeholders** (Art 99). No variable. First-pass §2.4.
- **Detailed transitional bridging** — staggered first Constitutional-Court appointments, first
  presidential election, first general election (Art 100; cross-refs 65, 47, 38). No variable.
  First-pass §2.5 (Spain T.P. 9; Lithuania), §5 roster items 5–6.
- **Implementing-legislation deadline** (first-pass §5 roster item 8, Poland Art 236). No
  variable.
- **Cardinal-law conformity review** (first-pass §4 "gaps", §5 roster item 4 — the peer-set gap
  Hungary must fill). No variable.
- **Judicial-retirement-age phase-in** (first-pass §5 roster item 7, Greece Art 111; CJEU
  C-286/12). No variable.
- **Sunset / anti-accretion review clause** (first-pass §5 roster item 9). No variable; the
  amendment-event counts in §3c are the closest empirical handle.
- **Cardinal-Act vehicle and its majority** (Art 100). No variable; an Art 42a / Art 95
  cross-reference question (§6).

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26 EU members
(`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies (`nEU`) and the 4
candidates (`cand`). `HU` = Hungary's coded value.

### 2a. Does the constitution contain transitional provisions? (Articles 97–100)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **Transitional provisions present** (`TRANPROV`=1) | 72% | 73% | **73%** | 75% | 75% | **1** |
| coded-only (exclude NaN/97) `TRANPROV`=1 | 78% | 73% | — | 75% | 75% | 1 |

**A dedicated transitional regime is Mainstream — `TRANPROV`=1 at 73% EUw (19/26).** The 19 EU
adopters are **Austria, Belgium, Bulgaria, Cyprus, Czech Republic, Denmark, Germany, Greece,
Ireland, Italy, Lithuania, Luxembourg, Poland, Portugal, Romania, Slovak Republic, Slovenia,
Spain, Sweden** — and critically, **Hungary's entire post-1989 Central European peer group
(Poland, Czech Republic, Slovakia, Slovenia, Lithuania) all code 1 with an in-text chapter**
(Poland Arts 236–243, the explicit primary source for SKELETON Article 100). The 7 EU
non-adopters (`TRANPROV`=2) are **Croatia, Estonia, Finland, France, Latvia, Malta,
Netherlands** — and per caveat 3 these are the first-pass file's Type-D (separate implementation
act: EE, HR, LV), Type-E (pruned/spent: NL, FR), and Type-F (minimal: FI, MT) systems, not
systems that lack a transition function. Among nEU, **15/20** adopt (Argentina, Brazil, Chile,
Costa Rica, India, Israel, Japan, New Zealand, Norway, South Africa, South Korea, Switzerland,
Taiwan, UK, Uruguay), including every non-EU model the first-pass file relies on — **South Africa
(Schedule 6), Japan (Arts 100–103), South Korea (Supplementary 1–6), Switzerland (Arts 196–197),
Norway (Art 117)**; the 5 nEU non-adopters are the old common-law foundings whose chapters are
long spent (Australia, Canada, Iceland, Mauritius, USA). Hungary codes **`TRANPROV`=1**,
`tranprov_article` = "closing provisions" (the Fundamental Law's *Záró rendelkezések*).

Because `TRANPROV`=1 EUw (73%) and the unweighted EU rate (73%) coincide, the adopters are
spread evenly across the score range — the non-adopters include both high-rank (Malta #2,
Finland #6) and low-rank (Croatia #21, France #23) systems, so weighting does not move the
number. **SKELETON keeps Articles 97–100 in the main text** (only Article 100's *detail* is
delegated to a cardinal Act), so on the Poland precedent Hungary's draft would itself code
`TRANPROV`=1 — squarely in the 73%-EUw mainstream. (Per caveat 2, a draft pared back to Articles
97–98 alone might instead code 2, like Finland.)

### 2b. The replacement situation Articles 97–99 address — chronology base rate

| Chronology metric (`evnttype`) | count |
|---|---:|
| **"New"** (replacement of a constitution) events, all-time (1789–2025) | **758** |
| **"New"** events, post-1990 | **157** |
| In-force systems (N=200) with ≥1 "New" event in their history | **180 / 200 (90%)** |
| **EU** systems with ≥1 "New" event | **24 / 26 (92%)** |

**Replacing a predecessor constitution — the exact situation Article 97 (repeal of the 2011
Fundamental Law), Article 98 (continuity of laws), and Article 99 (continuity of institutions)
exist to manage — is the normal case, not the exception.** 90% of in-force systems and 92% of
the EU pool have lived through at least one "New" replacement event, and there have been **157
such events worldwide since 1990 alone.** The two EU systems with *no* "New" event are the
continuously-amended monarchical texts (the Netherlands 1814 and one other) that have never been
formally replaced. Hungary replacing the 2011 Fundamental Law by this project would be event-type
"New" — its **sixth** since 1919 (§2d). This base rate is the closest CCP comes to endorsing
Articles 97–99: it cannot see the clauses, but it confirms the recurring need for them is
near-universal.

### 2c. The two-stage interim route — the alternative Articles 97–100 do *not* take

| Chronology metric (`evnttype`) | count |
|---|---:|
| **"Interim"** (explicitly temporary constitution) events, all-time | **91** |
| **"Interim"** events, post-1990 | **27** |
| distinct countries with an interim event | **50** |
| of which **peers** (EU∪nEU∪cand) | **9**: Argentina, Brazil, Chile, **Estonia, Latvia, Lithuania, Poland, Spain**, Israel |

The **two-stage transition** — an explicitly temporary *interim* constitution bridging to a final
one (the South Africa Schedule 6 model in the first-pass file, where the 1993 interim text
yielded to the 1996 final text) — is a recognised but **overwhelmingly Global-South / post-
conflict** route (Afghanistan, Iraq, Libya, Nepal, Somalia, Sudan, South Sudan, Syria, Tunisia,
Egypt…). Among peers, the post-Soviet Baltics + Poland used it (Poland's 1992 "Small
Constitution" → 1997 full Constitution, repealed by Poland Art 242 — exactly the first-pass §3
Poland note), as did Spain, Israel (Basic Laws), and the Southern-Cone democracies. **Hungary is
*not* taking this route** — SKELETON does a single "New" replacement with an in-text transitional
chapter plus a cardinal-Act detail annex, the Poland/Portugal pattern — so the interim route is
context, not a model. Surfaced because it is the one genuinely different architecture the
chronology reveals.

### 2d. The Hungarian coding and trajectory

`TRANPROV` is coded 1 wherever Hungary is coded at all (the 1919 system and the 2011 Fundamental
Law / 2023 row), i.e. **stable `TRANPROV`=1.** The chronology records Hungary's **5 "New" events**
(systids 418 / 1919, 419 / 1920, 420 / 1946, 421 / 1949, 998 / 2011) and **36 amendment events**
— the latter inflated by the hyperactive 2011-Fundamental-Law amendment record (first-pass /
hungarian-baseline §7). Two Hungary-specific facts the data cannot show but the drafter must hold
(hungarian-baseline §6, lines 220, 216/259):

- The 2011 Fundamental Law's **separate "Transitional Provisions"** were given constitutional
  rank, **partially struck down by Decision 45/2012 (XII.29.) AB**, then **re-inserted by the 4th
  Amendment (2013)** — the precise ambiguity Article 97's *explicit repeal of the 2011
  Fundamental Law and its amendments* is designed to extinguish. CCP codes only the surviving
  *Záró rendelkezések* ("closing provisions"), not this episode.
- The **judges' retirement age cut 70→62**, lost at the CJEU (**C-286/12**, age discrimination) —
  the abuse the first-pass §5 roster item 7 (judicial-retirement phase-in, Greece Art 111) would
  pre-empt. Uncoded.

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08–14): for every `cowcode`, `TRANPROV` values were walked in `year`
order across all coded country-years (1789–2025); residual codes (96/97/98/99) and NaN skipped;
consecutive identical states collapsed; an adopt → explicit-deny transition (1→2) counts as a
repeal. A **within-system peer removal** is an adopt→deny transition inside the peer's *current*
`systid`; a **genuine current peer repeal** additionally requires the peer's current in-force
value to still be the denied value.

| Variable | all-time +/− | post-1990 +/− (net) | within-system peer removals | **genuine current peer repeals** |
|---|---|---|---|---|
| `TRANPROV` (Arts 97–100) | +75 / −58 | +29 / −18 (**+11**) | **4 EU** (NL, FR, HR, EE) | **4** (Croatia, Estonia, France, Netherlands) |

### 3a. Net-positive, never abolished as a function

`TRANPROV` is **net +11 post-1990** (+29 adoptions, −18 removals) and **net +17 all-time**. The
adoption wave is the post-authoritarian / post-Soviet democratisation the first-pass file
describes — Spain 1978, Portugal 1976, the 1990s Central European texts, all coded 1. **No peer
system has ever moved from "has a transitional regime" to "needs none and has none"**: every
removal below is a *relocation or pruning*, not an abolition of the function (caveat 4).

### 3b. The flip-flop paradox — surfaced in full (hostile-witness centrepiece)

By the letter of STYLE.md / `PLAN.md` §3b, **`TRANPROV` is a contentious flip-flop: it is
adopted-then-repealed within four living EU systems** — and the `_TEMPLATE.md` §5 verdict rule
makes "adopted-then-repealed in three or more systems" a sufficient condition for **Outlier.**
The four EU within-system repeals (all currently still coded 2):

- **Netherlands** 1814→2002 (1→2): the Additional Articles were lapsed by the Kingdom Act of 10
  July 1995 and the consolidation no longer codes a transitional section (first-pass §3, Type-E
  pruning).
- **France** 1998→2000 (1→2), inside the Fifth Republic: France *added* New-Caledonia
  transitional provisions in 1998 (a 2→1 adopt) then the coding reverted to 2 in 2000 as the
  residue was treated as permanent special-status rather than transitional — the first-pass §3
  "France prunes; only New Caledonia survives, Arts 78–86 all repealed" note, captured at the
  year level. (France has toggled `TRANPROV` **seven times** across its republics — the noisiest
  trajectory in the pool, all regime-driven.)
- **Croatia** 1991→1997 (1→2): transitional logic moved to the *Constitutional Law on the
  Implementation of the Constitution* (first-pass §3, Type-D).
- **Estonia** 1992→2003 (1→2): transitional logic in the *Constitution Implementation Act*
  (first-pass §3, Type-D).

Plus two non-peers (Jamaica, Jordan), and — counting regime-replacement across `systid` breaks —
**21 peer "repeals" in total** (Argentina, Chile, Costa Rica, Croatia, Estonia, Finland, France,
Germany, Israel, Lithuania, Netherlands, Poland, Portugal, Serbia), virtually all the artefact of
a new constitution being coded fresh.

**The interpretation that resolves the paradox.** A transitional chapter is a *spent asset by
design* (first-pass §1): removing it once its clauses are exhausted is the **success condition**,
not a repudiation. All four EU "repealers" either **relocated** the function to a separate
implementation act (Croatia, Estonia) or **pruned** spent clauses (Netherlands, France) — and
**SKELETON Article 100 itself adopts the separate-statute vehicle** (a cardinal Act for the
detail), i.e. the very architecture Croatia and Estonia migrated *toward*. So the flip-flop
signal, read honestly, is **partial precedent *for* SKELETON's design, not against it.** This is
the textbook hostile-witness situation: the raw trigger crosses the ≥3-system bar and must be
reported as such; the context shows it is designed obsolescence. **Surfaced; the human weighs
it** (§6, HANDOFF).

### 3c. Accretion, quantified — the Austria cautionary tale and the case for a sunset clause

The first-pass file's sharpest warning (§4, §5 roster item 9) is against **accretion**: a
transitional chapter that swells with every amendment cycle (Austria's Art 151, Switzerland's
Arts 196–197). The amendment-event counts on each EU system's *current* constitution quantify the
pressure:

| Most-amended EU systems (current `systid`) | amendment events |
|---|---:|
| **Austria** (since 1945) | **58** |
| Germany (1949) | 41 |
| Sweden (1974) | 38 |
| Belgium (1831) | 36 |
| Malta (1964) | 33 |
| … | … |
| Poland (1997) | 2 |
| Spain (1978) | 3 |
| Finland (1999) | 3 |
| Romania (1991) | 1 |
| Denmark (1953) | 0 |

**Austria — the first-pass file's named cautionary tale — is empirically the most-amended EU
constitution (58 events), exactly where transitional accretion compounds.** Hungary's draft sits
nearer the rigid end of its peer group by design (Article 95 layered amendment), but the lesson
holds: **the systems that amend most are where a transitional chapter bloats**, which is the
affirmative empirical case for first-pass §5 roster item 9 (a periodic-pruning / sunset clause).
The four §3b pruning events are the same lesson from the other side — the disciplined systems
actively delete spent clauses.

### 3d. Durability summary

`TRANPROV` is **durable in the only sense that matters here: the *function* is never abolished**
(net +11 post-1990; no peer dropped from "has a transitional regime" to "needs and has none").
Its four EU within-system repeals are pruning/relocation events that *vindicate* rather than
threaten SKELETON's separate-statute Article 100. The accretion data (Austria 58) backs the
first-pass sunset recommendation. **But the topic's entire design substance — every clause of
Articles 97–100 — is uncoded, so durability, like prevalence, speaks only to "a transitional
chapter exists," never to what it says.**

---

## 4. SKELETON design check

Scope: the four articles tagged `transitional-provisions` — **97, 98, 99, 100** (Part XVII —
Final and Transitional Provisions). Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥ 50%
EUw + stable; **Defensible minority** 20–50% EUw + durable where adopted + a topic-file/DECISIONS
argument; **Outlier** < 20% EUw OR repealed in ≥ 3 systems. Because CCP has **one** existence
variable for the whole topic, every per-article *design* cell is uncoded; the testable cell is
the topic-level `TRANPROV` existence (73% EUw) plus the chronology base rates, and each article's
operative limbs are named explicitly as first-pass-governed.

### Article 97 — Entry into force and repeal of the Fundamental Law of 2011

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **Entry into force** on a date set in the proclamation | **uncoded** (no entry-into-force variable); the situation is the chronology "New" event — 24/26 EU, 180/200 (§2b) | the function never abolished (§3a) | **Mainstream as a universal practice; design uncoded.** First-pass §2.1: present in every constitution that has a transitional chapter. |
| **Explicit repeal** of the 2011 Fundamental Law **and its amendments** | **uncoded** at clause level; chronology "New" base rate is the only proxy (§2b) | — | **Mainstream as a practice; design uncoded — and Hungary-specific.** First-pass §2.2 (Ireland Art 48 / Poland Art 242 / Finland §131 / Portugal Art 292). The explicit repeal directly extinguishes the 45/2012-AB / 4th-Amendment ambiguity over the 2011 Transitional Provisions (§2d). *Caveat 2:* a chapter of **only** this article + Art 98 might code `TRANPROV`=2 (the Finland pattern). |

### Article 98 — Continuity of legislation

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Pre-existing laws **remain in force unless contrary** to the new Constitution | **uncoded** (no continuity-of-laws variable) | — | **Not testable by CCP; first-pass governs — a near-universal building block.** First-pass §2.3 / §4 ("continuity of laws is near-universal"; Ireland Art 50 the canonical formulation, 88 years durable). No prevalence or flip-flop concern; the choice is the safest in the topic. |

### Article 99 — Continuity of institutions and officeholders

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| Officeholders **continue until term expiry or successor designation**; new procedures apply to all post-entry elections/appointments | **uncoded** (no institutional-continuity variable) | — | **Not testable by CCP; first-pass governs — near-universal.** First-pass §2.4 / §4 (Germany Art 137, Poland Arts 237–238, Czech Arts 106–109, Spain T.P. 8). This is the article that most clearly pushes Hungary's Part XVII over the line into `TRANPROV`=1 (caveat 2). Short-durable by design (spent once successors are constituted). |

### Article 100 — Transitional measures (by cardinal Act)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| A **dedicated detailed transitional regime** exists | `TRANPROV`=1 **73% EUw** (19/26); `HU`=1 (§2a) | net +11 post-1990; function never abolished (§3a) | **Mainstream existence; durable as a function.** This is the article `TRANPROV` actually measures, and it is comfortably above the 50% line. |
| Detail set out in **a separate cardinal Act** (not all in the constitutional text) | the separate-statute route = first-pass Type-D, coded `TRANPROV`=2 in EE/HR/LV (§2a); **uncoded** as a positive design | the 4 EU "repeals" (NL/FR/HR/EE) are *migrations to exactly this vehicle* (§3b) | **Defensible — the §3b "flip-flop" systems are precedent *for* this choice, not against it.** A hybrid of in-text minimal core (Arts 97–99) + separate-statute detail (Art 100), between Poland Type-A and Estonia Type-D. |
| **Staggered first Constitutional-Court appointments** (Art 65), first presidential election (Art 47), first general election (Art 38) | **uncoded** (no variable) | — | **Not testable; first-pass governs.** First-pass §2.5 / §5 roster item 6 (Spain T.P. 9 lot-drawing; Lithuania staggered 3/6/9-yr terms) — directly answers the 2011 court-packing risk (PLAN §7). |
| **Whole-topic flip-flop trigger** | — | `TRANPROV` repealed in **4 EU systems** (§3b) — crosses the ≥3 bar | **Outlier *by the letter of the rule*, resolved by interpretation (§3b): the repeals are designed obsolescence / migration, not repudiation. → escalated to HANDOFF as an open question, per hostile-witness discipline; not a recommendation to remove.** |

**Overall.** **No Article 97–100 design choice is a substantive Outlier.** The one mechanical
Outlier trigger — the `TRANPROV` ≥3-system flip-flop limb — is an artefact of transitional
provisions' designed obsolescence (every EU "repeal" is a pruning or a migration to the
separate-statute vehicle SKELETON's own Article 100 uses), and is surfaced for the human rather
than acted on. The testable backbone is positive: a dedicated transitional chapter is
**Mainstream (73% EUw)** and matches Hungary's entire post-1989 Central European peer group; the
*situation* Articles 97–99 manage (constitutional replacement) is **near-universal (24/26 EU)**.
Everything else — the entry-into-force mechanism, the repeal clause, continuity of laws and
institutions, the staggered appointments, the implementing deadline — is **CCP-invisible**, and
the first-pass file (§2 building blocks, §5 roster) carries the full weight.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article covers.** The
only coded variable in the topic, `TRANPROV` (73% EUw), is **already covered** — SKELETON has a
transitional chapter (Part XVII, Arts 97–100). **There is therefore no prevalence-driven
must-add.** Everything below is uncoded by CCP and surfaced from the first-pass file for the human
reader (hostile-witness): CCP can neither endorse nor warn against any of it, so the first-pass
analysis and PLAN §7 govern.

**First-pass building blocks SKELETON could add (uncoded; surfaced):**

1. **Cardinal-law conformity review (first-pass §5 roster item 4) — propose adding; the peer-set
   gap.** First-pass §4 ("gaps") identifies this as the one transitional problem **no peer
   constitution handles**, because none has Hungary's cardinal-law system: must a pre-existing
   cardinal law be re-adopted under the new (narrowed, Art 42a) procedure, or may it survive? A
   Romania-Art-154-style clause (Constitutional Court may, within N months, declare a carried-over
   cardinal law non-conforming and require re-enactment) would fill it. **Abuse-resistance
   (PLAN §7): strongly favourable** — it is the mechanism that prevents the pre-2011 cardinal-law
   entrenchment from surviving the new closed-list regime by inertia. CCP is silent (no variable).
   **Recommendation: propose adding** — but note SKELETON Article 100 currently delegates *all*
   detail to the cardinal Act, which could house this; the question is whether the conformity-
   review *principle* belongs in the constitutional text itself.

2. **Judicial-retirement-age phase-in (first-pass §5 roster item 7) — defer to human, leaning
   add.** Greece Art 111 phases a retirement-age change stepwise; Hungary's 70→62 cut was lost at
   **C-286/12** (§2d). Constitutionalising "no sitting judge compelled to retire earlier than
   under the rule at appointment" pre-empts the weaponised-retirement abuse. **Abuse-resistance:
   favourable.** Uncoded. **Recommendation: defer to human** — high Hungarian salience, but it
   may belong in Part VIII (judiciary) rather than the transitional chapter.

3. **A sunset / anti-accretion review clause (first-pass §5 roster item 9) — propose adding; the
   data supports it.** This is the one candidate with affirmative *quantitative* backing: the
   accretion the clause guards against is real and measurable (Austria 58 amendment events, §3c),
   and the disciplined peers actively prune (the four §3b removals). A "this chapter shall be
   reviewed after N years and spent clauses formally deleted" provision is no peer's exact text
   but is responsive to a documented pattern. **Abuse-resistance: neutral-favourable** (a
   housekeeping meta-rule). **Recommendation: propose adding.**

4. **Staggered Constitutional-Court replacement is already in Article 100** (cross-ref to Art 65)
   — no action, noted so the reconciliation pass does not double-count it.

**Hostile-witness — patterns to *avoid* (first-pass §5 "what to avoid"; CCP cannot warn):**

5. **Substantive policy carve-outs inside the transitional chapter — propose *not* adding.**
   First-pass §5 warns against Norway-Art-117-style substantive rules lodged in a transitional
   chapter (Norway's allodial-right clause — note **Norway codes `TRANPROV`=1 with `tranprov_
   article` = "117; 2014"**, §2a confirming the clause sits in its transitional furniture), and
   Italy XIII (Savoy exile). Once inserted they become politically immovable. CCP codes only that
   a transitional section exists, never that it harbours a permanent carve-out — **so the data
   cannot flag this risk; the first-pass file must.** **Recommendation: do not add** any such
   carve-out.

6. **Retrospective criminal/civil-liability extensions — propose *not* adding.** First-pass §5
   warns against Portugal Art 292 (PIDE/DGS indictments) and Slovakia Art 154f (Mečiar-amnesty
   annulment) — EU *ne bis in idem* / legality concerns. CCP-invisible. **Recommendation: do not
   add.**

**What SKELETON already does well and should not lose:** the **dedicated transitional chapter**
itself (Mainstream, 73% EUw, the post-1989 Central European norm), the **minimal in-text core**
(Arts 97–99 on the Ireland/Poland model) **plus separate-statute detail** (Art 100 — the same
vehicle the §3b "flip-flop" systems migrated to), and the **explicit repeal of the 2011
Fundamental Law and its amendments** (Art 97), which closes the 45/2012-AB / 4th-Amendment
loose end the data cannot see (§2d).

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or CROSS-REFS (per
`_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Topic-level — record that the transitional chapter is Mainstream and the function is never
  abolished.** `TRANPROV`=1 at **73% EUw** (19/26), matching Hungary's full post-1989 Central
  European peer group; net +11 post-1990; no peer has ever dropped from "has a transitional
  regime" to "needs and has none" (§2a, §3a). The *situation* Arts 97–99 manage — constitutional
  replacement — is near-universal (**24/26 EU**, 180/200 systems have a "New" event; §2b).
- **Record the flip-flop interpretation (Article 100 / topic).** `TRANPROV` is adopted-then-
  repealed in **4 EU living systems** (Netherlands, France, Croatia, Estonia), which mechanically
  crosses STYLE.md's ≥3-system contentious-flip-flop bar — **but every one is a pruning or a
  migration to a separate implementation act, i.e. the designed end-of-life of a transitional
  chapter, and the migration target is exactly SKELETON Article 100's separate-cardinal-Act
  vehicle** (§3b). The reader should not read the trigger as a reason to remove; it is partial
  precedent *for* the design. **Escalated as an open question, not decided.**
- **Record the design / continuity-clause blind spot.** CCP has **no variable** for entry into
  force, repeal of the predecessor, continuity of laws (Art 98), continuity of institutions
  (Art 99), staggered first appointments, an implementing deadline, a cardinal-law conformity
  review, or a sunset clause — so CCP silence on Articles 97–100 is **not** weak support; the
  first-pass §2 building blocks (all near-universal) govern.
- **Record the `TRANPROV`-captures-Art-100-not-Art-97/98 subtlety (caveat 2).** Finland's
  entry-into-force-plus-repeal core (§§130–131) codes `TRANPROV`=2; the existence-prevalence
  support attaches to SKELETON's *whole* Part XVII, and it is Articles 99–100 that secure the
  `TRANPROV`=1 reading.

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for Articles 97, 98, or 99. Each is
  either Mainstream-as-practice or an uncoded near-universal first-pass building block.
- **Two affirmative candidate additions (uncoded, first-pass-driven; §5):** a **cardinal-law
  conformity-review** principle (§5.1 — the peer-set gap; the most consequential abuse-resistance
  add) and a **sunset / anti-accretion review clause** (§5.3 — the one candidate with quantitative
  backing, Austria's 58 amendment events). A **judicial-retirement-age phase-in** (§5.2) is a
  Hungary-salient *defer-to-human* that may belong in Part VIII instead.
- **Drafting-reconciliation flag (caveat 5) — Article 100's cardinal Act.** Article 100 sets the
  transitional detail in "a cardinal Act adopted with the **same majority required for the
  adoption of this Constitution**" — i.e. the **Article 95 amendment majority**, *not* the
  ordinary "two-thirds of all members" that **Article 42a** defines as a cardinal Act, and the
  matter is **not on Art 42a's closed list** (electoral system 38, committees of inquiry 41,
  Constitutional Court procedure 68, National Election Commission 75, states of exception 87–90,
  EU participation 93). The drafter should reconcile whether Article 100's instrument is (a) a
  *sui generis* constitution-level enactment (in which case calling it a "cardinal Act" is a
  terminological clash with Art 42a) or (b) an ordinary Art 42a cardinal Act (in which case the
  "same majority as the Constitution" wording is wrong, and transitional measures need an Art 42a
  list entry or rely on its "such other matters as this Constitution expressly designates"
  catch-all). **This is the same "cardinal Act" naming tension topics 13 (Arts 79–80) and 14
  (Arts 84–85) flagged** — a job for the consistency-pass / cross-reference-audit workflow.
- **Cross-reference note.** Article 100 `cross_refs_out: [38, 47, 65]` (first general election,
  first presidential election, staggered first CC appointments) is internally consistent with the
  bridging targets; Articles 97–99 carry empty `cross_refs_out`/`cross_refs_in`, which is correct
  for self-contained transitional clauses. A job for the cross-reference-audit workflow.

**On the contentious-flip-flop test:** the in-scope variable `TRANPROV` **does** cross the
≥3-system bar (4 EU repeals), but §3b establishes the repeals are designed obsolescence /
migration, not repudiation — so it is surfaced as an interpretation question, not asserted as a
disqualifying flip-flop. The reader weighs it.

---

*Pass-2 session 15. This is the most design-blind topic in the set: CCP v5 codes transitional
provisions with a **single** existence flag (`TRANPROV`), so all four articles' operative content
is invisible. What the data **can** say is reassuring and converges precisely with the first-pass
file: a dedicated transitional chapter is **Mainstream (73% EUw)** and is Hungary's exact
post-1989 Central European peer pattern (Poland, Czech, Slovakia, Slovenia, Lithuania all
`TRANPROV`=1); the **situation** Articles 97–99 manage — replacing a predecessor constitution — is
**near-universal (24/26 EU; 157 "New" events since 1990)**; and the **function is never abolished**
in any peer (net +11 post-1990). The one apparent red flag — `TRANPROV` adopted-then-repealed in
4 EU systems, which crosses STYLE.md's flip-flop bar — dissolves on inspection: every repeal is a
**pruning or a migration to a separate implementation act** (Netherlands/France pruned spent
clauses; Croatia/Estonia moved them to an implementation statute — the very vehicle SKELETON
Article 100 itself uses), the designed end-of-life of a transitional chapter rather than a
contested provision. The genuine work — the entry-into-force mechanism, the explicit repeal of
the 2011 Fundamental Law (closing the 45/2012-AB loose end), continuity of laws and institutions,
the staggered Constitutional-Court appointments, and the two affirmative gaps the first-pass file
identifies (a **cardinal-law conformity review** and a **sunset/anti-accretion clause**, the
latter backed by Austria's 58 amendment events) — lives entirely in
`research/topics/transitional-provisions.md`, DECISIONS, and hungarian-baseline, where CCP can
neither help nor warn.*

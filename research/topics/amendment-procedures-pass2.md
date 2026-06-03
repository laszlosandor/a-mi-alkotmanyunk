# Topic 11 — Amendment Procedures (pass 2)

*Quantitative complement to `research/topics/amendment-procedures.md`.*
*Source: `data/characteristics/ccpcnc_v5.csv` (CCP Characteristics v5.0, 10 Nov 2025)
and `data/chronology/ccpcce_v6.csv` (CCP Chronology v6, Apr 2026). Both CC BY-NC 3.0.*
*Method per `prompts/research/pass-2/_TEMPLATE.md` and `PLAN.md` §12. No internet calls.*

---

## 0. Method note and working universe

The in-force snapshot is `c_inforce == 1`, latest `year` per `cowcode`. The raw
filter returns 215 rows; 15 are **defunct systems** retained at a terminal
`year < 1990` (Austria-Hungary 1918, the historical-Germany `cowcode` 255 row of
1945, the pre-1871 German principalities, Great Colombia 1830, Republic of
Vietnam 1975, Orange Free State, Transvaal, etc.). Dropping those 15 leaves
**N = 200 in-force constitutions** — the identical denominator topics 01, 03, 04,
05, 06, 08, 09 and 10 pass-2 use. Modern Germany is `cowcode` 260 (Basic Law,
in-force row 2023) and is correctly retained; the historical `cowcode` 255 row is
dropped (its richer amendment coding is a red herring — see caveat 1).

Three pools, derived from `research/country-weights.md`: **EU** (the 26 members =
top-26 by composite score), **nEU** (the 20 non-EU democracies in ranks 27–50),
**cand** (the 4 accession candidates in the top-50). "**EUw**" is the
composite-**score-weighted** rate within the EU-26 — the metric the §4 verdict
thresholds use. "**HU**" is the value CCP codes for Hungary's Fundamental Law (the
text this project replaces; CCP's latest Hungary row is the 2011 system as amended,
coded year 2023).

**Four coding caveats that shape every reading below — read first.**

1. **`AMNDAPCT` (the threshold variable) is double-gated and therefore *undercounts*
   the two-thirds rule.** CCP asks the threshold question (`AMNDAPCT`) **only if**
   `AMNDAMAJ` = 1, which is itself asked **only if** the approver is coded as a
   chamber of the legislature (`AMNDAPPR` ∈ {4,5,6}). **Modern Germany — the
   paradigm 2/3-plus-eternity-clause system — codes `AMNDAPPR_4..6` = 0,
   `AMNDAMAJ` = 99 and `AMNDAPCT` = 99 (Not Applicable)**; so does **Austria**
   (2/3 of the National Council, Art 44(1)), which codes `AMNDAPCT` = 99 while
   capturing only its referendum limb. France (3/5 Congress route) and Bulgaria
   (3/4 / 2/3 Grand Assembly) fall into the residual `96`. So the literal
   "`AMNDAPCT` = 2/3" cell is **50% EUw (13/26)**; the honest figure, adding the
   two NA-coded 2/3 systems, is **~58% EUw (15/26)**. Every reading of Article
   95's two-thirds choice uses both numbers.
2. **`AMNDAPPR_8` (public/referendum approves) *undercounts* conditional referenda,
   exactly as `EMDECL` flattened multi-tier emergencies in topic 10.** CCP records
   one ordinary route: **Spain codes `AMNDAPPR_8` = 0** even though Art 168 makes a
   referendum *mandatory* for total revision or revision of the core — because the
   *ordinary* Art 167 route (coded) has no mandatory referendum. So the literal
   "referendum is an approval route" cell is **51% EUw (13/26)**; counting Spain's
   Art 168 it is **≥55% EUw (14/26)** and is a floor, not a ceiling, for SKELETON's
   *selective*-referendum design.
3. **The most load-bearing Article 95 choices are entirely uncoded.** CCP v5 has
   **no variable** for a **temporal buffer** (Article 95's "two successive readings
   separated by at least sixty days", and the whole intervening-election /
   intra-session-interval / minimum-interval-between-revisions family of first-pass
   §3), **no variable** for a referendum **turnout or electorate floor** (Article
   95's "majority … representing at least one-third of the electorate"; first-pass
   §4e), and **no variable** for **self-entrenchment** (Article 95 protecting
   itself). For all of these the first-pass qualitative file is the governing
   evidence.
4. **`UNAMEND` codes only the *existence* of a substantive eternity clause, never
   its *content*, and excludes circumstantial and procedural entrenchment.** It is
   binary (1 = some part unamendable, 2 = none). It does **not** record *what* is
   protected (Article 96's "human dignity, the rule of law, the democratic and
   parliamentary character of the State, and the review jurisdiction of the
   Constitutional Court"), and it does **not** capture the no-amendment-during-war
   restrictions or the referendum-only "core chapter" devices the first-pass §5
   counts as entrenchment. This is why CCP records **37% EUw** where the first-pass
   text-reading found "eighteen of 26 EU peers entrench *something*" (§3b reconciles
   the two).

Binary variables code 1 = "Yes/in the constitution" and 2 = "No". Checkbox families
(`AMNDPROP_*`, `AMNDAPPR_*`, `EMOTHER_*`) code 1 = present, 0 = absent, **99 = Not
Applicable** (assigned where the gate variable `AMEND` is not 1). Residual codes
96/97/98 and blanks fall into the `raw` denominator but never the numerator, as in
topics 04–06, 08, 09 and 10. The conditional variables `UNAMEND`, `AMNDPROP_*`,
`AMNDAPPR_*`, `AMNDAMAJ`, `AMNDAPCT` are asked only where `AMEND` = 1; in the EU
pool `AMEND` = 100% so EU/EUw rates run over the true base, while the `raw` rate is
diluted by the ~8% of N with no amendment procedure at all.

---

## 1. Variables covered by this topic

Variable names are quoted verbatim from `data/characteristics/codebook_v5.pdf`
(page numbers are the codebook's printed page numbers). The **Amending** block
(p. 21–23) is the entire coded module; it is short — three sub-sections (Form and
Structure, Limits, Procedure) and six base variables. `EMOTHER_2` is borrowed from
the **Executive → Emergency** block (p. 51–52) for the no-amendment-during-exception
limb of Article 95 (cross-listed with topic 10).

| CCP variable | v# | Codebook section (p.) | Range / values used | SKELETON art. |
|---|---|---|---|---|
| `[AMEND]` | v70 | Amending → Form and Structure (21) | at least one amendment **procedure** exists (1 Yes / 2 No) | 95 |
| `[UNAMEND]` | v72 | Amending → Limits (21) | any parts **unamendable** (1 Yes / 2 No); asked if `AMEND`=1 | **96** |
| `[AMNDPROP_1..10]` | v74 | Amending → Procedure (21–22) | **who may propose** (checkboxes): _1 HoS, _2 HoG, _3 Govt/Cabinet, **_4 First (or only) Chamber**, _5 Second Chamber, _6 both required, _7 subsidiary units, **_8 Public (initiative/referendum)**, _9 judiciary, _10 ombudsman | **95** |
| `[AMNDAPPR_1..8]` | v76 | Amending → Procedure (22) | **who approves** (checkboxes): _1 HoS, _3 Govt, **_4 First Chamber**, _5 Second Chamber, _6 both required, _7 subsidiary units, **_8 Public (referendum)** | **95** |
| `[AMNDAMAJ]` | v78 | Amending → Procedure (22) | amendments require **more than a simple majority** in the legislature (1 / 2); asked if `AMNDAPPR` ∈ {4,5,6} | 95 |
| `[AMNDAPCT]` | v79 | Amending → Procedure (23) | **proportion required**: 1 absolute majority, **2 three-fifths, 3 two-thirds, 4 three-quarters**, 5 unspecified supermajority; asked if `AMNDAMAJ`=1 | **95** |
| `[EMOTHER_2]` | v189 | Executive → Emergency (51–52) | **constitution cannot be amended** during emergency (checkbox); cross-listed from topic 10 | **95** |

**Concepts in scope that CCP v5 does NOT code** (honest gaps; the first-pass file is
the governing evidence for each, revisited in §4/§5):

- **Any temporal buffer** — number of readings, the sixty-day interval, an
  intervening-election requirement, or a minimum interval between revisions
  (Article 95; first-pass §3a–§3c). No variable.
- **Referendum turnout / electorate floor** (Article 95's "one-third of the
  electorate"; first-pass §4e — Denmark 40%, Latvia 50%). No variable. The general
  `REFEREN`/`INITIAT` variables (topic 09) record only that a referendum mechanism
  *exists*, not any amendment threshold.
- **Self-entrenchment** — that the amendment article protects itself (Article 95;
  first-pass §7). No discrete variable; partially implicit in the referendum logic.
- **The *content* of the eternity clause** (Article 96's enumerated core, and the
  "essential content" formulation). `UNAMEND` codes existence only (caveat 4).
- **Selective / tiered procedure as such** — `AMNDAPPR_8` records that a referendum
  is *a* route, not that it is *reserved for core changes* (caveat 2).

---

## 2. Prevalence in the in-force pool

Rates are % of constitutions coded to the stated value over N = 200 (`raw`), the 26
EU members (`EU`), the **score-weighted** EU-26 (`EUw`), the 20 non-EU democracies
(`nEU`) and the 4 candidates (`cand`). `HU` = Hungary's coded value.

### 2a. Existence, supermajority, threshold (Article 95 core; Article 96 existence)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| Has an **amendment procedure** (`AMEND`=1) | 92% | 100% | **100%** | 90% | 100% | **1** |
| **Supermajority** required (`AMNDAMAJ`=1) | 68% | 81% | **79%** | 55% | 100% | **1** |
| └ **Two-thirds** (`AMNDAPCT`=3) | 44% | 50% | **50%** | 25% | 100% | **1** |
| └ Three-fifths (`AMNDAPCT`=2) | 4% | 15% | **15%** | 5% | 0% | 0 |
| └ Absolute majority (`AMNDAPCT`=1) | 6% | 8% | **7%** | 10% | 0% | 0 |
| └ Three-quarters (`AMNDAPCT`=4) | 8% | 0% | **0%** | 5% | 0% | 0 |
| └ any **named** supermajority (`AMNDAPCT`∈{2,3,4}) | 56% | 65% | **65%** | 35% | 100% | **1** |
| Has an **eternity clause** (`UNAMEND`=1) | 36% | 38% | **37%** | 20% | 25% | **0** |

**The two-thirds threshold is the modal coded choice (50% EUw) — and ~58% once the
NA-coding of Germany and Austria is corrected.** The 13 literal `AMNDAPCT`=3 EU
adopters are **Malta, Luxembourg, Finland, Slovenia, Portugal, Poland, Netherlands,
Lithuania, Latvia, Cyprus, Croatia, Romania, Belgium**; adding **Germany** (2/3
both chambers, Art 79(2), coded NA) and **Austria** (2/3 National Council, coded
NA) per caveat 1 gives **15/26 = 58% EUw**. No EU state uses three-quarters; the
three-fifths cluster is **Slovak Republic, Spain, Estonia, Czech Republic** (15%
EUw) and absolute-majority is **Greece, Italy** (7% EUw). **Hungary's `AMNDAPCT`=3
is the deepest-rooted feature of the topic** (§3c), and SKELETON Article 95 keeps
it. The eternity clause (`UNAMEND`) is treated in 2a only for existence; its
durability is the topic's headline (§3b) and its design check is Article 96 (§4).

### 2b. Who may propose — the initiative (Article 95)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **First (or only) Chamber** / its members (`AMNDPROP_4`=1) | 68% | 69% | **70%** | 60% | 100% | **1** |
| **Head of State** / President (`AMNDPROP_1`=1) | 36% | 31% | **28%** | 25% | 100% | **1** |
| **Government** / Cabinet (`AMNDPROP_3`=1) | 20% | 27% | **26%** | 10% | 75% | **1** |
| Second Chamber (`AMNDPROP_5`=1) | 16% | 19% | **19%** | 25% | 0% | 0 |
| **Public** — popular initiative (`AMNDPROP_8`=1) | 18% | 19% | **18%** | 15% | 50% | **0** |

**SKELETON Article 95's three institutional initiators map cleanly onto the EU
pool.** Member/First-Chamber initiative (Article 95's "one-fifth of the members of
the National Assembly") is **Mainstream at 70% EUw**; President initiative (28% EUw)
and Government initiative (26% EUw) are the standard executive add-ons. Hungary
already codes all three (`HU`=1 on `_1`, `_3`, `_4`). **The choice SKELETON makes
by omission is the load-bearing one: it grants no popular initiative
(`AMNDPROP_8`).** A voter-triggered amendment initiative is an **18%-EUw minority**
— the 5 EU adopters are **Slovenia, Lithuania, Latvia, Romania, Italy** (plus
Switzerland, non-EU); Hungary has never coded it (`HU`=0 throughout, §3d). So
SKELETON's omission keeps Hungary with the **~82%-EUw majority** that has no popular
initiative — but the first-pass file's Layer 6 (§8, §12) *recommended adding* a
Romanian/Swiss-style popular route as "a genuine novelty against capture", so the
omission is surfaced as an open question, not a settled positive (§5).

### 2c. Who approves — the referendum (Article 95)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **First (or only) Chamber** approves (`AMNDAPPR_4`=1) | 50% | 62% | **63%** | 35% | 100% | **1** |
| **Public** — referendum approves (`AMNDAPPR_8`=1) | 50% | 50% | **51%** | 40% | 75% | **0** |
| **Both Chambers** required (`AMNDAPPR_6`=1) | 26% | 31% | **29%** | 30% | 0% | 0 |
| Head of State approves (`AMNDAPPR_1`=1) | 16% | 15% | **15%** | 15% | 0% | 0 |

**A referendum route is Mainstream (51% EUw, ≥55% counting Spain's Art 168 per
caveat 2) — and Hungary is the outlier for lacking it entirely (`HU`=0).** The 13
coded EU adopters span the first-pass file's full taxonomy: mandatory-for-all
**Ireland, Denmark** (and Malta); mandatory-for-core / conditional **Austria,
Luxembourg, Slovenia, Poland, Lithuania, Estonia, Latvia, Romania, France, Italy**
(Spain belongs here via Art 168 but codes 0). The 13 EU systems with **no**
referendum route are **Germany, Finland, Slovak Republic, Sweden, Greece, Portugal,
Netherlands, Czech Republic, Cyprus, Croatia, Bulgaria, Belgium** (and Spain's
ordinary route) — the "procedural-entrenchment-only" group the first-pass §4d
names. **SKELETON Article 95's *selective* referendum — mandatory only for changes
to the eternity core (Art 96), the amendment article itself (Art 95), or the
electoral system (Art 38) — is exactly the Austria/Poland/Spain conditional model**,
and moves Hungary `0 → 1` into the majority pattern. First-Chamber approval (63%
EUw) is the parliamentary backbone Hungary already carries.

### 2d. Circumstantial restriction (Article 95; cross-listed from topic 10)

| Pattern (variable = value) | raw | EU | **EUw** | nEU | cand | HU |
|---|---:|---:|---:|---:|---:|---|
| **No amendment during emergency** (`EMOTHER_2`=1) | 14% | 15% | **15%** | 5% | 75% | **0** |

**The no-amendment-during-a-state-of-exception lock is a 15%-EUw minority — coded
EU adopters Spain, Portugal, Poland, Lithuania — that Hungary does not carry
(`HU`=0).** This is the same cell topic 10 analysed (emergency pass-2 §2d/§3b);
caveat 3 there and caveat 4 here both apply — `EMOTHER_2` is an *emergency-module*
checkbox, so it captures the freeze only when the **emergency article** states it.
SKELETON places the freeze in the **amendment article** (Article 95's "No amendment
may be initiated or adopted during a state of exception"), so even after adoption
Hungary would still code `EMOTHER_2`=0; the first-pass file (which counts Estonia,
France, Romania as well, via their amendment articles) is the truer denominator.
SKELETON's move is `0 → 1` in substance.

---

## 3. Provision durability (chronology evidence)

Method (as in topics 04–06, 08, 09, 10): for every `cowcode`, each variable's
values were walked in `year` order across all coded country-years (1789–2023);
residual codes (96/97/98/99) and blanks skipped; consecutive identical states
collapsed; an **adopt → explicit-deny transition counts as a repeal**. Two
refinements (as in topic 10) separate genuine repeals from coding churn:

- A **raw modern peer removal** is a within-current-`systid` adopt→deny transition
  at `year ≥ 1990` in an EU ∪ nEU ∪ cand system.
- A **genuine current repeal** keeps only peers whose **current in-force value is
  the denied value** *and* which coded the provision earlier in the **same current
  system** — the honest flip-flop test.

| Variable | all-time +/− | post-1990 +/− (net) | raw modern peer removals | **genuine current peer repeals** |
|---|---|---|---|---|
| `AMEND` (procedure exists) | +39 / −21 | +7 / −2 (**+5**) | none | **none** |
| `UNAMEND` (eternity clause) | +62 / −39 | +26 / −8 (**+18**) | none | **South Korea** (nEU) |
| `AMNDAMAJ` (supermajority) | +38 / −27 | +10 / −3 (**+7**) | none | **none** |
| `AMNDAPCT`=3 (two-thirds) | +18 / −29 | +6 / −14 (**−8**) | none | **none** |
| `AMNDAPPR_8` (referendum route) | +82 / −35 | +45 / −12 (**+33**) | none | **none** |
| `AMNDPROP_8` (popular initiative) | +34 / −10 | +20 / −2 (**+18**) | none | **South Korea** (nEU) |
| `EMOTHER_2` (no-amend-in-emergency) | +27 / −8 | +20 / −5 (**+15**) | none | **none** (topic 10 names France) |

### 3a. The anchors — universal and immovable

- **`AMEND` (a procedure exists): net +5 post-1990, zero peer removals ever.** Every
  EU constitution provides for amendment (100% EUw). Anchor profile; Article 95's
  existence is not in question.
- **`AMNDAMAJ` (more than a simple majority): net +7, zero peer removals.** A
  super-simple-majority requirement is durable and spreading; no peer dropped it.

### 3b. The two clauses that close Hungary's baseline gaps — both durable *and* spreading

- **`UNAMEND` (the eternity clause) is the topic's clearest durability result: net
  +18 post-1990, the single most-added entrenchment device, with ZERO EU
  within-system repeals.** Across the whole record only one *peer* system carries a
  current constitution that dropped an eternity clause it once had — **South Korea**
  (a non-EU regime-replacement episode, the 1962/1972/1987 sequence). No EU member
  has ever amended out an eternity clause. So the 37%-EUw minority (§2a) is a
  *durable, rising* minority — exactly the profile the German `Ewigkeitsklausel`
  (Art 79(3), in force unchanged since 1949 through 60+ Basic Law amendments,
  first-pass §11) exemplifies. Article 96 takes Hungary `2 → 1`, adding the first
  eternity clause in Hungarian constitutional history (`HU` `UNAMEND`=2 throughout
  1949 and 2011, §3d).
- **`AMNDAPPR_8` (the referendum route) is the fastest-spreading provision in the
  topic: net +33 post-1990 (+45 / −12), zero EU within-system repeals.** A
  confirmatory or selective referendum has been added far more often than removed,
  and no peer that adopted one has amended it away within its current system. This
  is strong durability backing for Article 95's selective referendum, and it makes
  Hungary's *absence* of any referendum route (`HU`=0) the conspicuous gap, not
  SKELETON's addition of one.

These two reconcile with the first-pass file's "layered, redundant entrenchment"
recommendation (§1, §12): the two layers SKELETON adds to the Hungarian baseline
(an eternity clause; a referendum) are the two most durable and fastest-spreading
entrenchment devices in the in-force pool.

### 3c. The two-thirds threshold — a net coded decline that is *recoding, not repeal*

- **`AMNDAPCT`=3 (two-thirds) shows net −8 post-1990 (+6 / −14) — the only
  contracting cell in the topic — yet ZERO within-system peer removals and ZERO
  genuine current repeals.** No EU/nEU/candidate system amended *out* of a 2/3 rule
  it held; the decline is entirely **across-system threshold recoding** — newer or
  rewritten constitutions assigning the threshold elsewhere (to a chamber-approval
  scheme CCP codes NA, per caveat 1, or to three-fifths). This is the same pattern
  topic 10 found for `WAR_4` (legislature-declares-war, net −10 but zero genuine
  repeals): a coded contraction driven by regime-replacement recoding, not by any
  peer dropping the provision from a living text. **Hungary's own 2/3 has been
  stable across both the 1949 and the 2011 systems** (§3d). The two-thirds rule is
  durable *where a system keeps it*; the net −8 is a measurement artefact of the
  threshold-coding scheme, not a flip-flop signal.

### 3d. Popular initiative and the Hungarian trajectory

- **`AMNDPROP_8` (popular initiative): net +18 post-1990, zero EU within-system
  removals** (the one genuine current repeal is again **South Korea**, non-EU). A
  voter-triggered amendment route is a *spreading* 18%-EUw minority — rising, not a
  flip-flop. This cuts two ways for the human reader: SKELETON's omission is
  prevalence-defensible (still only 18% EUw), but it runs mildly against the trend
  the first-pass Layer 6 wanted Hungary to ride (§5).
- **Hungary's coded trajectory confirms the baseline picture.** `UNAMEND`=2 in both
  the 1949 system and the 2011 system (never an eternity clause); `AMNDAPCT`=3
  (two-thirds) and `AMNDAMAJ`=1 since 1949 (the most stable cells); `AMNDAPPR_8`=0
  and `AMNDPROP_8`=0 throughout (never a referendum, never a popular initiative);
  `EMOTHER_2`=0 throughout (never an emergency freeze). The 2011 text *added*
  President (`AMNDPROP_1`) and Government (`AMNDPROP_3`) as proposers. **SKELETON
  keeps the deep-rooted 2/3 and institutional initiative, and adds the three locks
  Hungary has never had — eternity clause (Art 96), selective referendum (Art 95),
  emergency freeze (Art 95) — plus the two uncoded layers (the 60-day/two-readings
  buffer and the one-third turnout floor).**

**Summary.** Every provision SKELETON *relies on* — the existence of a procedure,
the supermajority, the two-thirds threshold, the eternity clause, the referendum
route, the institutional initiative, and the emergency freeze — is **durable where
adopted with zero EU within-system repeals**. **No in-scope choice is a ≥3-system
contentious flip-flop.** The single net-contracting cell (`AMNDAPCT`=3, −8) is
recoding, not repeal (§3c).

---

## 4. SKELETON design check

Scope: the two articles tagged `amendment-procedures` — **95, 96** (Part XVI).
Verdict scale (per `_TEMPLATE.md` §5): **Mainstream** ≥ 50% EUw + stable;
**Defensible minority** 20–50% EUw + durable where adopted + a topic-file/DECISIONS
argument; **Outlier** < 20% EUw OR repealed in ≥ 3 systems. Every testable cell
points to a §2/§3 number; uncoded limbs are named explicitly. Article 95 carries
`hungarian_baseline: partial`; Article 96 carries `hungarian_baseline: no`. The
governing prior decisions are the **2026-05-18 "Eternity clause (Article 96)"**
block and the **2026-05-28 "Article 95 — layered amendment procedure"** entry in
`DECISIONS.md`.

### Article 95 — Initiative and procedure for amendment

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| An amendment procedure exists | `AMEND`=1 **100% EUw**; `HU`=1 | net +5, zero repeals (3a) | **Mainstream** (universal). |
| **Two-thirds of all members** | `AMNDAPCT`=3 **50% EUw literal / ~58% adjusted** (DE, AT use 2/3 but code NA, caveat 1); modal threshold; `HU`=1 | net −8 **but zero within-system peer repeals** — recoding not repeal (3c); HU 2/3 stable since 1949 | **Mainstream.** The single most common threshold; durable where kept. *Hostile-witness:* the literal cell is exactly 50% and the coded series is net-negative — a reader trusting the raw number alone could mistake a stable modal rule for a declining one; caveat 1 and §3c are doing the work. |
| **Initiative**: President, Government, or 1/5 of members | First Chamber/members `AMNDPROP_4` **70% EUw**; President `AMNDPROP_1` 28%; Government `AMNDPROP_3` 26%; `HU`=1 on all three | member-initiative tracks `AMEND`; no peer removals | **Mainstream.** Member initiative is the 70%-EUw backbone; the President/Government add-ons are the standard institutional set. The **1/5 threshold itself is uncoded** (a drafting figure). |
| **No popular initiative** | popular initiative `AMNDPROP_8` **18% EUw** (5 EU: SI, LT, LV, RO, IT); `HU`=0 | net +18, spreading minority, zero EU repeals (3d) | **Mainstream by omission**, but flagged. Keeping Hungary in the ~82%-EUw no-popular-initiative majority is defensible; **hostile-witness:** popular initiative is *rising*, and first-pass Layer 6 recommended adding it — see §5. |
| **Selective mandatory referendum** for core (Art 96), self (Art 95), electoral (Art 38) changes | referendum route `AMNDAPPR_8` **51% EUw / ≥55% counting Spain Art 168** (caveat 2); conditional/tiered sub-group AT, PL, ES, LU, SI, LT, EE, LV, RO, FR, IT; `HU`=0 | net +33 — **fastest-spreading in the topic**, zero EU repeals (3b) | **Mainstream.** Hungary is the current outlier for having *no* referendum route; SKELETON `0 → 1` joins the majority, and the selective design is the conditional-referendum model precisely. |
| Referendum approval = majority **+ one-third-of-electorate floor** | **uncoded** — no turnout/threshold variable (caveat 3) | — | **Not testable; first-pass governs.** First-pass §4e is the evidence (Denmark 40% of electorate, Latvia 50% participation); the floor answers Hungary's high-abstention risk. A drafting calibration CCP cannot weigh. |
| **Two readings, sixty-day interval** (temporal buffer) | **uncoded** — no readings/interval/intervening-election variable (caveat 3) | — | **Not testable; first-pass governs, and high-value.** The temporal layer is the first-pass file's central recommendation (§3, §12 Layer 1); almost every EU peer imposes *some* delay (intervening election DK/NL/SE/BE, or intra-session interval IT/LT/LU/PL). Hungary's 2011 text has none. CCP is blind to it; the first-pass file rates it among the most important fixes. |
| **No amendment during a state of exception** | `EMOTHER_2` **15% EUw** (ES, PT, PL, LT coded; EE/FR/RO via amendment article, caveat 4); `HU`=0 | net +15, spreading, zero genuine repeals here (3; topic 10 names France) | **Defensible minority.** Below 50% but durable, spreading, post-authoritarian-clustered, and the standard abuse-resistance device (first-pass §5f; DECISIONS 2026-05-18 emergency block). SKELETON `0 → 1`. |
| **Self-entrenchment** (Art 95 amends itself only via referendum) | **uncoded** — no discrete variable (caveat 3); spirit captured by the `AMNDAPPR_8` selective route | — | **Not testable; first-pass governs.** First-pass §7 makes self-entrenchment one of the most important steps (Estonia, Lithuania, Latvia, Poland, Malta, Bulgaria all self-entrench); without it a majority can lower the bar first. High-value, CCP-invisible. |

### Article 96 — Material limits on amendment (eternity clause)

| Design choice | §2 prevalence | §3 durability | Verdict |
|---|---|---|---|
| **An eternity clause exists** | `UNAMEND`=1 **37% EUw** (10 EU: DE, LU, GR, PT, CZ, CY, RO, FR, IT, BE); `HU`=0 | net **+18**, the most-added entrenchment device, **zero EU within-system repeals** (3b) | **Defensible minority — strongly durable.** Within the 20–50% band, but the *rising* end of it, with the German Art 79(3) anchor (durable since 1949) and explicit PLAN §7 + DECISIONS 2026-05-18 backing. HU `2 → 1`. *Hostile-witness:* it **is** a minority — 16/26 EU rely on procedural entrenchment alone, including top-ranked Ireland, Finland, Sweden, Denmark, Netherlands, Spain, Poland (first-pass §10) — and CCP's 37% is *lower* than the first-pass "18/26 entrench something" because `UNAMEND` excludes circumstantial and procedural entrenchment (caveat 4). The clause is defensible on durability and abuse-resistance grounds, not on majority prevalence. |
| **Content of the core**: dignity, rule of law, democratic/parliamentary character, CC review jurisdiction | **uncoded** — `UNAMEND` codes existence only (caveat 4) | — | **Not testable.** First-pass §5 + DECISIONS 2026-05-18 govern. The narrow, principle-based scope (German/Czech hybrid, *not* Portugal's 14-item list) is the first-pass-preferred design (first-pass §5b, §5d, §12 Layer 3). |
| **"Essential content" formulation** | **uncoded** | — | **Not testable.** A Wesensgehalt-style limit (amend only "in a manner that affects their essential content") is a drafting register CCP does not code. |
| **EU membership *not* in the core** | **uncoded**; first-pass confirms **0 peers entrench EU membership** | — | **Consistent with peer practice, against first-pass §5g.** No EU state entrenches EU membership (first-pass §10), so SKELETON's omission is the *comparative* default — but first-pass §5g and PLAN §7 flagged entrenching EU membership as "the natural Hungarian-specific extension". SKELETON Art 96 leaves it out; surfaced as an open question (§5/§6), not a prevalence finding. |

**Overall.** **No in-scope SKELETON choice is an Outlier on the evidence, and there
is no contentious flip-flop.** Article 95's spine is **Mainstream**: a procedure
(100% EUw), the two-thirds threshold (50% literal / ~58% adjusted, modal and stable
where kept), institutional initiative (member-initiative 70% EUw), and a referendum
route (51%/≥55% EUw, the fastest-spreading provision in the topic). The
no-amendment-during-exception lock is a **Defensible minority** (15% EUw, durable).
Article 96's eternity clause is a **Defensible minority that is strongly durable**
(37% EUw, net +18, zero EU repeals). **The decision-relevant facts for the human
reader are about the parts CCP cannot see, not about prevalence:** the **temporal
buffer**, the **turnout floor**, and **self-entrenchment** (Article 95) and the
**content of the eternity core** (Article 96) are all uncoded, and they are exactly
the layers the first-pass file and PLAN §7 designate as the single most important
fix to the post-2010 amendment regime. On the coded surface, every move SKELETON
makes is toward a durable EU pattern, and three of them (eternity clause,
referendum, emergency freeze) close gaps where **Hungary's own baseline is the
outlier**.

---

## 5. Candidate additions

The §5 bar is a pattern in **≥ 66% of the weighted EU pool that no SKELETON article
covers**. Running the in-force EU pool against Part XVI:

**Patterns ≥ 66% EUw that ARE already covered (no action):** an amendment procedure
(`AMEND` 100% EUw → Art 95); member/First-Chamber initiative (`AMNDPROP_4` 70% EUw
→ Art 95); a supermajority requirement (`AMNDAMAJ` 79% EUw → Art 95's two-thirds).
**CCP surfaces no ≥ 66%-EUw amendment pattern that SKELETON omits** — the
referendum route (51–55% EUw), the two-thirds threshold (50–58% EUw), the eternity
clause (37% EUw) and popular initiative (18% EUw) all sit below the 66% bar, and the
first three are already adopted. So there is **no prevalence-driven must-add**.

**Below the bar, but surfaced for the human reader (hostile-witness):**

1. **Popular initiative for amendment (`AMNDPROP_8` 18% EUw, net +18, `HU`=0).**
   Below the bar and a minority, but **spreading** (+18 post-1990, zero EU repeals)
   and the explicit subject of first-pass Layer 6 (§8, §12): a Romanian-style
   geographically-distributed signature route (or Swiss-adapted) as "a genuine
   novelty against capture by a single majority". **Abuse-resistance test (PLAN §7):
   ambivalent.** A bottom-up route *reduces* the capture-by-supermajority risk the
   watchlist centres on — but it can also be a populist bypass of the two-thirds
   layer if the signature threshold is low, and Hungary's general-initiative rules
   already exclude constitutional amendments (first-pass §8). **Recommendation:
   *defer to human* —** the live question is whether to add a high-threshold,
   geographically-distributed popular-initiative limb to Article 95, accepting the
   first-pass case, or to keep the institutional-only initiative (the 82%-EUw
   majority and the Hungarian baseline). State the threshold explicitly if added.

2. **Entrenchment of EU membership in the eternity core (uncoded; 0 peers).**
   First-pass §5g and PLAN §7 list EU membership as the natural Hungarian-specific
   addition to the unamendable core; SKELETON Article 96 omits it, and **no EU peer
   entrenches EU membership** (first-pass §10), so the omission is the comparative
   default. **Abuse-resistance test:** entrenching EU membership would harden the
   single most important external rule-of-law anchor against a future
   sovereignty-based majority — squarely pro-watchlist — but it is **untested**
   (first-pass §11 bucket: "untested") and could complicate a future Treaty-driven
   exit that EU law itself permits. **Recommendation: *defer to human* —** a genuine
   design choice the data cannot settle; record whichever way it goes.

**What SKELETON already does well and should not lose:** the **temporal buffer**
(Article 95's two-readings/sixty-day rule), the **turnout floor** (one-third of the
electorate), and **self-entrenchment** (Article 95 protecting itself) are all
**CCP-invisible** — their absence from §2/§3 is a coding gap (caveat 3), not
evidence against them, and the first-pass file (§3, §4e, §7, §12) rates all three
among the strongest abuse-resistance clauses available. The eternity clause and the
referendum route, though below the 66% bar, are the two **most durable and
fastest-spreading** entrenchment devices in the pool (§3b) and close gaps where
Hungary's baseline is the outlier.

---

## 6. Updates needed

*Surfacing only; no edits applied to SKELETON, DECISIONS, GLOSSARY, STYLE, or
CROSS-REFS (per `_TEMPLATE.md` discipline).*

**Possible DECISIONS.md entries (for human approval):**

- **Article 95 — two-thirds threshold and the CCP undercount.** Record that 2/3 is
  the modal EU threshold at **50% EUw literal / ~58% adjusted** (Germany and Austria
  use 2/3 but code `AMNDAPCT`=99 because CCP double-gates the threshold variable,
  caveat 1), that it is **durable where kept** (zero within-system peer repeals,
  §3c), and that the net −8 coded decline is across-system recoding, not repeal —
  so a future reader does not mistake the modal, stable threshold for a declining
  one.
- **Article 95 — referendum route and Hungary's outlier status.** Record that a
  referendum route is **Mainstream (51%/≥55% EUw)** and the **fastest-spreading
  provision in the topic** (`AMNDAPPR_8` net +33, §3b), that Hungary has **never**
  had one (`HU`=0), and that the selective design (referendum only for Art 96 / Art
  95 / Art 38 changes) is the Austria/Poland/Spain-Art-168 conditional model.
- **Article 95 — the load-bearing layers are uncoded.** Note that the **temporal
  buffer (two readings / sixty days)**, the **one-third turnout floor**, and
  **self-entrenchment** are CCP-invisible (caveat 3) and rest wholly on the
  first-pass file and PLAN §7 — consistent with hungarian-baseline §7 calling the
  amendment rule "the single most important fix".
- **Article 96 — eternity clause is a durable minority, not a majority.** Record
  that `UNAMEND`=1 is **37% EUw (10 EU adopters)**, that CCP's figure is *lower*
  than the first-pass "18/26 entrench something" because `UNAMEND` excludes
  circumstantial and procedural entrenchment (caveat 4), and that the clause's
  warrant is **durability + abuse-resistance** (net +18, zero EU repeals, German
  Art 79(3) anchor), **not** majority prevalence — aligning with the 2026-05-18
  decision's "narrow eternity clause" rationale.

**Possible SKELETON.md edits to propose (do not apply):**

- **No edit is warranted on prevalence/durability grounds** for the substance of
  Articles 95 or 96. Every coded choice is Mainstream or a durable Defensible
  minority; nothing is an Outlier or a flip-flop.
- **Two genuine open questions for the human reader, neither prevalence-driven:**
  (i) whether to add a **high-threshold popular-initiative** limb to Article 95
  (18% EUw, spreading, first-pass Layer 6 recommended, abuse-resistance ambivalent);
  and (ii) whether to add **EU membership** to Article 96's eternity core (0 peers,
  first-pass §5g recommended, "untested" bucket).
- **Cross-reference note (not a substantive edit):** SKELETON's own metadata gives
  Article 95 `cross_refs_in: []`, yet Articles 87 and (per the grep) others list 95
  in their `cross_refs_in`/`cross_refs_out`; the no-amendment-during-exception lock
  links Article 95 to Article 87 (topic 10). This is a job for the
  cross-reference-audit workflow, not pass-2 — surfaced only.

**No contentious flip-flop exists** in the in-scope variables: the only
net-contracting cell, `AMNDAPCT`=3 (two-thirds, −8 post-1990), dissolves to **zero
within-system peer repeals** once recoding is excluded (§3c), and the two genuine
current repeals anywhere in the topic (`UNAMEND`, `AMNDPROP_8`) are the **single
non-EU case of South Korea** — well below the ≥3-system threshold.

---

*Pass-2 session 11. The coded surface is good on the amendment *frame* — that a
procedure exists, the supermajority and two-thirds threshold, who proposes, who
approves (including the referendum route), and whether an eternity clause exists —
and on durability it is unusually clean (zero EU within-system repeals on every
relied-upon variable; the eternity clause and the referendum are the two
fastest-spreading entrenchment devices in the pool). But CCP is blind on exactly the
abuse-resistance *machinery* the first-pass file and PLAN §7 treat as the heart of
Articles 95–96: the temporal buffer, the turnout floor, self-entrenchment, and the
*content* of the unamendable core. For those, the weight of evidence remains in
`research/topics/amendment-procedures.md`. This is the last per-topic pass-2; the
amendment file's no-amendment-during-exception lock (Article 95) is the cross-link
that topic 10's emergency pass-2 deferred to here.*

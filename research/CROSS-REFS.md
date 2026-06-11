# CROSS-REFERENCES

Map of cross-references between articles. Derived from SKELETON.md and
updated as drafting progresses.

This file exists to catch broken references (Article A says "as provided in
Article B" but Article B no longer covers that) and to guide consistency
between coupled articles.

**Authority rule.** `cross_refs_out` in `SKELETON.md` is the authoritative
direction (the drafter writing an article makes an active claim about which
other articles it references). `cross_refs_in` and the tables below are
mechanically derived from those `cross_refs_out` values.

> **Last audited 2026-06-08** (`research/reviews/cross-refs-2026-06-08.md`).
> The mechanical SKELETON-level audit is clean: 0 dangling references, 0
> inbound/outbound mismatches across all 102 articles. The full text-level
> audit (reference resolution against article prose, lower-law compatibility,
> master document) re-runs once articles are drafted.
>
> **Batch-scoped text-level audit 2026-06-09**
> (`research/reviews/cross-refs-2026-06-09-batch2.md`): the 32 drafted articles
> (Batch 1: 1–3, 24, 65–69; Batch 2: 37–46 incl. 42a, 47–58) resolve clean — 0
> prose/frontmatter mismatches. No `cross_refs_out` changed from SKELETON, so the
> tables below are unchanged. Forward references into still-undrafted targets, the
> master document, and lower-law compatibility re-run with the full audit.
>
> **Batch 3 extended the audit to 61 articles 2026-06-09**
> (`research/reviews/cross-refs-2026-06-09-batch3.md`): adding Batch 3 (7–23, 25–36)
> the 61 drafted articles resolve clean — 0 mismatches; reciprocal pairs and the Part
> II → Article 24 limitation pattern verified. Tables still unchanged. Only Batch 4–6
> targets remain as forward references.
>
> **Batch 4 extended the audit to 83 articles 2026-06-09**
> (`research/reviews/cross-refs-2026-06-09-batch4.md`): adding Batch 4 (59–64,
> 70–85) the 83 drafted articles resolve clean — 0 mismatches; all nine inbound
> forward references into Batch 4 now resolve; the cardinal-Act closure (42a(d)–(g)
> ↔ 75/80/84/85) verified at text level. Tables still unchanged. Only Batch 5–6
> targets (86–100, 4–6, Preamble) remain as forward references.
>
> **Batch 5 extended the audit to 96 units 2026-06-09**
> (`research/reviews/cross-refs-2026-06-09-batch5.md`): adding Batch 5 (86–94,
> 4–6, Preamble) all units resolve clean — 0 mismatches; the Article 24(3) ↔
> 87/88 emergency coupling verified both ways; cardinal-Act closure extended to
> 42a(h)–(i) ↔ 87–90/93. Tables still unchanged. Only Batch 6 (95–100) remains.
>
> **Batch 6 completed the draft 2026-06-09**
> (`research/reviews/cross-refs-2026-06-09-batch6.md`): all **102 units**
> (Preamble + 1–100 + 42a) resolve clean — 0 mismatches, **0 forward references
> remaining**; vehicle discipline (cardinal Act only on the 42a list;
> transitional constitutional Act in Part XVII; ordinary law elsewhere) verified
> at corpus level. Tables unchanged from 2026-06-08. Remaining for the full
> audit: lower-law compatibility + the assembled master document.
>
> **FULL AUDIT 2026-06-09** (`research/reviews/cross-refs-2026-06-09-full.md`,
> draft-complete scope, after assembly of `constitution.md`): mechanical layers
> **clean** via the new `scripts/check-cross-refs.py` (prose ↔ frontmatter,
> dangling targets, inbound regeneration, master document — 102 units, 0
> findings). Judgment layers surfaced **7 findings** (5 medium, 2 low), none
> mechanical: the 88(1)↔24(1) legal-basis chain, the 87(4) confirmation
> majority, the missing Article 42 promulgation backstop (Speaker rule), the
> missing amendment-promulgation rule in 95, and the 72(3) transition for
> pre-existing single-community laws. Lower-law compatibility reviewed
> part-by-part: intended supersessions all trace to logged decisions; one
> transitional-Act checklist item added (F7). Tables below remain valid.
>
> **REVISION ROUND 2026-06-10** (adversarial triage, 19 decisions): the tables
> below changed for the first time since 2026-06-08. New/extended edges: 76→96
> (referendum exclusion), 88→24/87/89 (basis chain; the 88 outbound row had
> also been missing since generation — fixed), 95→42/42a (promulgation +
> ratchet trigger), 63→61 (PG removal), 100→66/72/80/87 (transitional
> bridges). Inbound mirrors updated (42, 42a, 61, 66, 72, 80, 87, 96).
> `scripts/check-cross-refs.py` clean after the round (102 units).

> **CONSOLIDATION 2026-06-11 (pre-adoption renumbering).** Article 42a
> renumbered to **43**; old Articles 43–100 shifted to **44–101**
> (`scripts/renumber-42a.py`; mapping: n<43 unchanged, 42a→43, n≥43→n+1).
> The tables and coupling notes below use the **new** numbering. The dated
> audit notes above retain the numbering in force when they were written.
> In the same round, "cardinal Act" received definitional pointers at its
> three uses before the definition (38, 40, 41 → 43), closing the
> define-before-first-use item from DECISIONS 2026-06-10.

## Outbound references (article references → which articles)

Format: `Source Article → Target Article(s) : nature of reference`

| Source | Targets | Nature |
|--------|---------|--------|
| 1 | 2, 3 | foundational principles elaborated |
| 2 | 77 | direct sovereignty exercised through referendum |
| 3 | 66, 68 | constitutional supremacy enforced by Constitutional Court |
| 5 | 8 | language as ground of non-discrimination |
| 6 | 33 | citizenship principles detailed in Part IV |
| 7 | 24 | dignity referenced in limitation clause |
| 8 | 24 | equality subject to general limitation framework |
| 9 | 24 | life subject to limitation framework |
| 10 | 20, 24 | liberty linked to fair trial; subject to limitations |
| 11 | 12, 24 | privacy linked to data protection |
| 12 | 85 | data protection authority |
| 13 | 24 | religion subject to limitation framework |
| 14 | 24 | expression subject to limitation framework |
| 15 | 24 | assembly subject to limitation framework |
| 16 | 24 | association subject to limitation framework |
| 17 | 24 | movement subject to limitation framework |
| 18 | 24 | property subject to limitation framework |
| 19 | 24, 27 | occupation linked to right to work |
| 20 | 24, 60, 61 | fair trial linked to courts |
| 21 | 24 | legality subject to general limitations |
| 22 | 75, 77 | political rights detailed in elections and referendum |
| 23 | 84 | good administration linked to Commissioner |
| 24 | 7, 9, 13, 21, 88, 89 | non-derogable rights enumeration; emergency framework limits |
| 27 | 19 | right to work linked to freedom of occupation |
| 29 | 30 | family linked to child rights |
| 30 | 29 | child rights linked to family |
| 31 | 8 | special protection within equality framework |
| 33 | 6 | citizenship detail points back to the Part I principles |
| 34 | 35 | foreigners linked to asylum |
| 35 | 9, 34 | non-refoulement (no return to risk of treatment contrary to Article 9); asylum linked to foreigners |
| 37 | 38, 39 | composition detailed in election and member status |
| 38 | 43, 75 | election under electoral principles; electoral rules reserved to a cardinal Act (definition pointer) |
| 40 | 43 | higher-majority carve-out points to the cardinal-Act definition |
| 41 | 43 | inquiry powers set out in a cardinal Act (definition pointer) |
| 42 | 43, 44, 45, 50, 66, 78 | legislative process linked to cardinal-Act regime, budget, treaties, presidential review, constitutional review, citizens' initiative |
| 43 | 38, 41, 69, 76, 81, 85, 86, 88, 89, 90, 91, 94 | closed (exhaustive) list of cardinal-Act subjects |
| 44 | 80 | budget procedure detailed in finance article |
| 45 | 92, 93, 94 | treaty ratification linked to international law articles; competence-transfer treaties subject to the EU clause |
| 46 | 57, 58 | oversight linked to no-confidence and government powers |
| 47 | 50, 57 | dissolution linked to presidential power and no-confidence |
| 48 | 49, 50 | presidential status linked to term and powers |
| 50 | 42, 45, 47, 51, 88 | presidential powers linked to multiple articles |
| 52 | 66, 68 | presidential removal via Constitutional Court |
| 53 | 55, 56 | government composition |
| 54 | 55, 57 | formation linked to PM and no-confidence |
| 55 | 56 | PM appoints Ministers |
| 57 | 47 | no-confidence linked to dissolution |
| 58 | 87, 88 | Government directs the armed forces, subject to the defence and emergency articles |
| 60 | 61, 62, 63 | judiciary structure |
| 62 | 63 | judge status linked to administration |
| 64 | 62, 63 | Prosecutor General nominated by the Council; removable only per Article 62(3) |
| 66 | 67, 68 | Constitutional Court status |
| 68 | 69, 70 | jurisdiction linked to procedure and effects |
| 71 | 72, 73 | local government structure |
| 73 | 74 | competences linked to finance |
| 75 | 22, 38, 76 | electoral principles linked to political rights, assembly election, and administration |
| 76 | 38 | electoral-system cycle floor coupling |
| 77 | 97 | referendum may not concern the subjects Article 97 protects |
| 79 | 80, 81, 82, 83 | finance principles to specific institutions |
| 80 | 44 | budget adoption follows the Article 44 procedure |
| 87 | 88, 89 | armed forces linked to declaration and emergency powers |
| 88 | 89, 90, 91 | emergency declaration to powers, oversight, termination |
| 89 | 24, 88, 90 | emergency measures based on the Article 88 cardinal Act; limited per 24; reviewed per 89 |
| 92 | 93 | international law in general linked to treaties |
| 94 | (none — self-contained) | EU clause |
| 96 | 38, 42, 43, 88, 97 | amendment procedure: referendum triggers (96-core, 38, 43-expansion); promulgation under 42; bar during emergency |
| 101 | 38, 48, 66, 67, 73, 81, 88 | transitional measures bridge first elections/appointments, single-community laws, and the 80/87 cardinal Acts |
## Inbound references (who references which article)

Mechanically derived from the `cross_refs_out` values above. Only articles with
at least one referencer are listed; the rest appear under "no cross-references."

| Article | Referenced by |
|---------|---------------|
| 2 | 1 |
| 3 | 1 |
| 6 | 33 |
| 7 | 24 |
| 8 | 5, 31 |
| 9 | 24, 35 |
| 12 | 11 |
| 13 | 24 |
| 19 | 27 |
| 20 | 10 |
| 21 | 24 |
| 22 | 75 |
| 24 | 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 89 |
| 27 | 19 |
| 29 | 30 |
| 30 | 29 |
| 33 | 6 |
| 34 | 35 |
| 35 | 34 |
| 38 | 37, 43, 75, 76, 96, 101 |
| 39 | 37 |
| 41 | 43 |
| 42 | 50, 96 |
| 43 | 38, 40, 41, 42, 96 |
| 44 | 42, 80 |
| 45 | 42, 50 |
| 47 | 50, 57 |
| 48 | 101 |
| 49 | 48 |
| 50 | 42, 47, 48 |
| 51 | 50 |
| 55 | 53, 54 |
| 56 | 53, 55 |
| 57 | 46, 47, 54 |
| 58 | 46 |
| 60 | 20 |
| 61 | 20, 60 |
| 62 | 60, 64 |
| 63 | 60, 62, 64 |
| 66 | 3, 42, 52, 101 |
| 67 | 66, 101 |
| 68 | 3, 52, 66 |
| 69 | 43, 68 |
| 70 | 68 |
| 72 | 71 |
| 73 | 71, 101 |
| 74 | 73 |
| 75 | 22, 38 |
| 76 | 43, 75 |
| 77 | 2, 22 |
| 78 | 42 |
| 80 | 44, 79 |
| 81 | 43, 79, 101 |
| 82 | 79 |
| 83 | 79 |
| 84 | 23 |
| 85 | 12, 43 |
| 86 | 43 |
| 87 | 58 |
| 88 | 24, 43, 50, 58, 87, 89, 96, 101 |
| 89 | 24, 43, 87, 88 |
| 90 | 43, 88, 89 |
| 91 | 43, 88 |
| 92 | 45 |
| 93 | 45, 92 |
| 94 | 43, 45 |
| 97 | 77, 96 |
## High-coupling articles

Articles below have many references in and out. Drafting changes to these
should trigger an immediate cross-reference audit.

- **Article 24** (general limitations and non-derogable floor): referenced
  by all rights articles 7–21 and by Art 89 (emergency); refers back to
  Arts 7, 9, 13, 21 (non-derogable enumeration) and to Arts 88–89.
- **Article 43** (cardinal-Act scope): references every article whose
  subject matter is reserved to a cardinal Act — now 38, 41, 69, 76, 81, 85,
  86, 88–91, 94 (the public-debt brake, specialized commissioners, and
  independent regulators were added to the closed list on 2026-06-08).
- **Article 66, 68** (Constitutional Court): referenced by rule-of-law (3),
  presidential removal (52), individual complaint (69), transitional
  measures (101).
- **Article 88, 89** (emergency): coupled with the limitation framework (24),
  presidential powers (50), government powers (58), armed forces (87), and
  the amendment bar (96).
- **Article 77** (referendum): coupled with sovereignty (2), political
  rights (22), and the Article 97 protected subjects (exclusion).
- **Article 96** (amendment): references 38 (electoral system), 88 (no
  amendment during a state of exception), and 97 (material limits).

## Articles that intentionally have no cross-references

- **Article 4** (national symbols) — self-contained.
- **Article 94** (EU clause) outbound — deliberately not coupled with the
  general international-law clause because the EU relationship is sui
  generis. Inbound reference from Art 43 is mechanical (cardinal-Act
  reservation).
- **Article 79** outbound — public-finance principles; the specific
  institutions reference 79 inbound, not vice versa.
- **Fully self-contained** (no inbound or outbound reference): Preamble, 4,
  25, 26, 28, 32, 36, 59, 65, 95, 98, 99, 100. These are stand-alone
  declarations or provisions whose detail is left to ordinary law.

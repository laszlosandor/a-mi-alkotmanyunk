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

> **September integration, 2026-09-16.** The following tables reflect the
> revised bilingual discussion draft; historical audit notes above are unchanged.

> **Editorial cross-reference pruning, 2026-10-22.** Redundant Article 24
> limitation boilerplate on ordinary rights (Articles 8, 10, 11, 14, 15, 16,
> 18, 19, 20) and pure table-of-contents signposts across Parts I–XV were
> removed to match European peer constitutional drafting practice, while
> retaining all normatively operative cross-references (including non-derogable
> and split-regime clauses in Articles 9, 13, 17, 24, 89 and the closed
> cardinal-Act list in Article 43).

## Outbound references (article references → which articles)

| Source | Targets | Nature |
|--------|---------|--------|
| 9 | 24 | ordinary bodily-integrity limits; absolute prohibitions retained |
| 13 | 24 | manifestation limits; inner freedom of thought, conscience, and religion absolute |
| 17 | 24 | ordinary movement/exit limits; citizen entry guarantee retained |
| 24 | 7, 9, 13, 21, 88, 89 | non-derogable rights enumeration; emergency framework limits |
| 35 | 9 | non-refoulement (no return to risk of treatment contrary to Article 9) |
| 38 | 40, 43, 75, 91 | election timetable, first sitting, cardinal rules and emergency postponement |
| 40 | 43 | higher-majority carve-out points to the cardinal-Act definition |
| 41 | 43 | inquiry powers set out in a cardinal Act (definition pointer) |
| 42 | 43, 68, 78 | citizens' initiative, cardinal-Act adoption, and Constitutional Court referral |
| 43 | 38, 41, 69, 76, 81, 85, 86, 88, 89, 90, 91, 94 | closed (exhaustive) list of cardinal-Act subjects |
| 44 | 47 | budget-failure dissolution subject to the emergency bar |
| 45 | 94 | competence-transfer treaties subject to the EU clause |
| 47 | 91 | electoral timetable subject to emergency postponement |
| 49 | 40, 48, 52 | Speaker succession, taking office and Court-determined incapacity |
| 50 | 42, 45, 47, 51, 88 | presidential powers linked to promulgation, treaties, dissolution, countersignature, and emergency |
| 52 | 49 | interim presidential replacement during incapacity proceedings |
| 54 | 47, 57 | dissolution after sixty days subject to the emergency bar; formation after a lost confidence vote |
| 57 | 54 | refusal of confidence opens government formation |
| 58 | 87, 88 | Government directs the armed forces, subject to the defence and emergency articles |
| 63 | 86 | Assembly-elected Council members follow the common rules for independent offices |
| 64 | 62 | Prosecutor General removable only on the grounds and procedure of Article 62(3) |
| 67 | 86 | election of justices follows the common rules for independent offices |
| 68 | 69 | constitutional complaints brought under Article 69 |
| 69 | 96, 97, 99 | amendment review and ordinary courts retained powers |
| 76 | 38 | electoral-system cycle floor coupling |
| 77 | 97 | referendum may not concern the subjects Article 97 protects |
| 83 | 86 | election of the president of the State Audit Office follows the common rules |
| 84 | 86 | election of the Commissioner follows the common rules |
| 89 | 24, 88 | ordinary limitations, non-derogation, and emergency legal basis |
| 91 | 88 | parliamentary renewal threshold |
| 93 | 94 | separate European Union effects |
| 96 | 38, 42, 43, 88, 97 | amendment procedure: referendum triggers (96-core, 38, 43-expansion); promulgation under 42; bar during emergency |
| 101 | 38, 48, 66, 67, 73, 81, 88 | transitional bridges for elections, courts, local government, debt and emergency laws |

## Inbound references (who references which article)

Derived mechanically from the authoritative outbound references.

| Article | Referenced by |
|---------|---------------|
| 7 | 24 |
| 9 | 24, 35 |
| 13 | 24 |
| 21 | 24 |
| 24 | 9, 13, 17, 89 |
| 38 | 43, 76, 96, 101 |
| 40 | 38, 49 |
| 41 | 43 |
| 42 | 50, 96 |
| 43 | 38, 40, 41, 42, 96 |
| 45 | 50 |
| 47 | 44, 50, 54 |
| 48 | 49, 101 |
| 49 | 52 |
| 51 | 50 |
| 52 | 49 |
| 54 | 57 |
| 57 | 54 |
| 62 | 64 |
| 66 | 101 |
| 67 | 101 |
| 68 | 42 |
| 69 | 43, 68 |
| 73 | 101 |
| 75 | 38 |
| 76 | 43 |
| 78 | 42 |
| 81 | 43, 101 |
| 85 | 43 |
| 86 | 43, 63, 67, 83, 84 |
| 87 | 58 |
| 88 | 24, 43, 50, 58, 89, 91, 96, 101 |
| 89 | 24, 43 |
| 90 | 43 |
| 91 | 38, 43, 47 |
| 94 | 43, 45, 93 |
| 96 | 69 |
| 97 | 69, 77, 96 |
| 99 | 69 |

The [18 November review](reviews/cross-refs-2026-11-18.md) checked the eight
revised articles and their procedural counterparts. The numbered edges are
unchanged.

## Coupled procedures to review together

- 39/68/69/70: direct appeal from loss of a seat, interim relief and the effect of judgment.
- 45/50/51/68/93: treaty approval, independent presidential referral, and the stay before consent.
- 51/54/55/56: appointment, optional oath and responsibility to the Assembly.

- 24/89: ordinary limits, absolute prohibitions and non-derogation.
- 38/40/44/47/54/57/91: regular elections, first sitting, dissolution
  (budget failure, failed formation), confidence and exceptional postponement.
- 63/67/83/84/86: common rules for independent offices (nomination, holdover,
  devolution to the first-ranked nominee after six months, removal).
- 42/51/69/96/97: promulgation, review access and amendment constraints.
- 48/49/52/88: presidential succession, incapacity and emergency certification.
- 43: exhaustive cardinal-Act subjects; no new cardinal subject by implication.
- 93/94: treaty hierarchy and distinct Union-law effects. Article 94 has no
  outbound reference, but receives references from 43, 45 and 93.

## Units without explicit outbound article references

Preamble, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 39, 46, 48, 51, 53, 55, 56, 59, 60, 61, 62, 65, 66, 70, 71, 72, 73, 74, 75, 78, 79, 80, 81, 82, 85, 86, 87, 88, 90, 92, 94, 95, 97, 98, 99, 100.

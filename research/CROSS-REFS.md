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

## Outbound references (article references → which articles)

Format: `Source Article → Target Article(s) : nature of reference`

| Source | Targets | Nature |
|--------|---------|--------|
| 1 | 2, 3 | foundational principles elaborated |
| 2 | 76 | direct sovereignty exercised through referendum |
| 3 | 65, 67 | constitutional supremacy enforced by Constitutional Court |
| 5 | 8 | language as ground of non-discrimination |
| 6 | 33 | citizenship principles detailed in Part IV |
| 7 | 24 | dignity referenced in limitation clause |
| 8 | 24 | equality subject to general limitation framework |
| 9 | 24 | life subject to limitation framework |
| 10 | 20, 24 | liberty linked to fair trial; subject to limitations |
| 11 | 12, 24 | privacy linked to data protection |
| 12 | 84 | data protection authority |
| 13 | 24 | religion subject to limitation framework |
| 14 | 24 | expression subject to limitation framework |
| 15 | 24 | assembly subject to limitation framework |
| 16 | 24 | association subject to limitation framework |
| 17 | 24 | movement subject to limitation framework |
| 18 | 24 | property subject to limitation framework |
| 19 | 24, 27 | occupation linked to right to work |
| 20 | 24, 59, 60 | fair trial linked to courts |
| 21 | 24 | legality subject to general limitations |
| 22 | 74, 76 | political rights detailed in elections and referendum |
| 23 | 83 | good administration linked to Commissioner |
| 24 | 7, 9, 13, 21, 87, 88 | non-derogable rights enumeration; emergency framework limits |
| 27 | 19 | right to work linked to freedom of occupation |
| 29 | 30 | family linked to child rights |
| 30 | 29 | child rights linked to family |
| 31 | 8 | special protection within equality framework |
| 33 | 6 | citizenship detail points back to the Part I principles |
| 34 | 35 | foreigners linked to asylum |
| 35 | 9, 34 | non-refoulement (no return to risk of treatment contrary to Article 9); asylum linked to foreigners |
| 37 | 38, 39 | composition detailed in election and member status |
| 38 | 74 | election under electoral principles |
| 42 | 42a, 43, 44, 49, 65, 77 | legislative process linked to cardinal-Act regime, budget, treaties, presidential review, constitutional review, citizens' initiative |
| 42a | 38, 41, 68, 75, 80, 84, 85, 87, 88, 89, 90, 93 | closed (exhaustive) list of cardinal-Act subjects |
| 43 | 79 | budget procedure detailed in finance article |
| 44 | 91, 92, 93 | treaty ratification linked to international law articles; competence-transfer treaties subject to the EU clause |
| 45 | 56, 57 | oversight linked to no-confidence and government powers |
| 46 | 49, 56 | dissolution linked to presidential power and no-confidence |
| 47 | 48, 49 | presidential status linked to term and powers |
| 49 | 42, 44, 46, 50, 87 | presidential powers linked to multiple articles |
| 51 | 65, 67 | presidential removal via Constitutional Court |
| 52 | 54, 55 | government composition |
| 53 | 54, 56 | formation linked to PM and no-confidence |
| 54 | 55 | PM appoints Ministers |
| 56 | 46 | no-confidence linked to dissolution |
| 57 | 86, 87 | Government directs the armed forces, subject to the defence and emergency articles |
| 59 | 60, 61, 62 | judiciary structure |
| 61 | 62 | judge status linked to administration |
| 63 | 61, 62 | Prosecutor General nominated by the Council; removable only per Article 61(3) |
| 65 | 66, 67 | Constitutional Court status |
| 67 | 68, 69 | jurisdiction linked to procedure and effects |
| 70 | 71, 72 | local government structure |
| 72 | 73 | competences linked to finance |
| 74 | 22, 38, 75 | electoral principles linked to political rights, assembly election, and administration |
| 75 | 38 | electoral-system cycle floor coupling |
| 76 | 96 | referendum may not concern the subjects Article 96 protects |
| 78 | 79, 80, 81, 82 | finance principles to specific institutions |
| 79 | 43 | budget adoption follows the Article 43 procedure |
| 86 | 87, 88 | armed forces linked to declaration and emergency powers |
| 87 | 88, 89, 90 | emergency declaration to powers, oversight, termination |
| 88 | 24, 87, 89 | emergency measures based on the Article 87 cardinal Act; limited per 24; reviewed per 89 |
| 91 | 92 | international law in general linked to treaties |
| 93 | (none — self-contained) | EU clause |
| 95 | 38, 42, 42a, 87, 96 | amendment procedure: referendum triggers (96-core, 38, 42a-expansion); promulgation under 42; bar during emergency |
| 100 | 38, 47, 65, 66, 72, 80, 87 | transitional measures bridge first elections/appointments, single-community laws, and the 80/87 cardinal Acts |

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
| 22 | 74 |
| 24 | 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 88 |
| 27 | 19 |
| 29 | 30 |
| 30 | 29 |
| 33 | 6 |
| 34 | 35 |
| 35 | 34 |
| 38 | 37, 42a, 74, 75, 95, 100 |
| 39 | 37 |
| 41 | 42a |
| 42 | 49, 95 |
| 42a | 42, 95 |
| 43 | 42, 79 |
| 44 | 42, 49 |
| 46 | 49, 56 |
| 47 | 100 |
| 48 | 47 |
| 49 | 42, 46, 47 |
| 50 | 49 |
| 54 | 52, 53 |
| 55 | 52, 54 |
| 56 | 45, 46, 53 |
| 57 | 45 |
| 59 | 20 |
| 60 | 20, 59 |
| 61 | 59, 63 |
| 62 | 59, 61, 63 |
| 65 | 3, 42, 51, 100 |
| 66 | 65, 100 |
| 67 | 3, 51, 65 |
| 68 | 42a, 67 |
| 69 | 67 |
| 71 | 70 |
| 72 | 70, 100 |
| 73 | 72 |
| 74 | 22, 38 |
| 75 | 42a, 74 |
| 76 | 2, 22 |
| 77 | 42 |
| 79 | 43, 78 |
| 80 | 42a, 78, 100 |
| 81 | 78 |
| 82 | 78 |
| 83 | 23 |
| 84 | 12, 42a |
| 85 | 42a |
| 86 | 57 |
| 87 | 24, 42a, 49, 57, 86, 88, 95, 100 |
| 88 | 24, 42a, 86, 87 |
| 89 | 42a, 87, 88 |
| 90 | 42a, 87 |
| 91 | 44 |
| 92 | 44, 91 |
| 93 | 42a, 44 |
| 96 | 76, 95 |

## High-coupling articles

Articles below have many references in and out. Drafting changes to these
should trigger an immediate cross-reference audit.

- **Article 24** (general limitations and non-derogable floor): referenced
  by all rights articles 7–21 and by Art 88 (emergency); refers back to
  Arts 7, 9, 13, 21 (non-derogable enumeration) and to Arts 87–88.
- **Article 42a** (cardinal-Act scope): references every article whose
  subject matter is reserved to a cardinal Act — now 38, 41, 68, 75, 80, 84,
  85, 87–90, 93 (the public-debt brake, specialized commissioners, and
  independent regulators were added to the closed list on 2026-06-08).
- **Article 65, 67** (Constitutional Court): referenced by rule-of-law (3),
  presidential removal (51), individual complaint (68), transitional
  measures (100).
- **Article 87, 88** (emergency): coupled with the limitation framework (24),
  presidential powers (49), government powers (57), armed forces (86), and
  the amendment bar (95).
- **Article 76** (referendum): coupled with sovereignty (2), political
  rights (22), and the Article 96 protected subjects (exclusion).
- **Article 95** (amendment): references 38 (electoral system), 87 (no
  amendment during a state of exception), and 96 (material limits).

## Articles that intentionally have no cross-references

- **Article 4** (national symbols) — self-contained.
- **Article 93** (EU clause) outbound — deliberately not coupled with the
  general international-law clause because the EU relationship is sui
  generis. Inbound reference from Art 42a is mechanical (cardinal-Act
  reservation).
- **Article 78** outbound — public-finance principles; the specific
  institutions reference 78 inbound, not vice versa.
- **Fully self-contained** (no inbound or outbound reference): Preamble, 4,
  25, 26, 28, 32, 36, 40, 58, 64, 94, 97, 98, 99. These are stand-alone
  declarations or provisions whose detail is left to ordinary law.

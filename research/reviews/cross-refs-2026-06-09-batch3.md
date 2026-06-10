# Cross-reference audit — Batches 1–3 (2026-06-09)

Batch-scoped text-level audit run after Batch 3 (rights), per
`prompts/workflow/cross-reference-audit.txt`. Scope: the 61 articles drafted so far
(Batch 1: 1–3, 24, 65–69; Batch 2: 37–46 incl. 42a, 47–58; Batch 3: 7–23, 25–36).

## Result: clean

- **Reference resolution: 0 mismatches across 61 articles.** Every article's
  frontmatter `references_articles` is matched by a prose "Article N" reference, and
  no prose reference is undeclared (Python audit, reproducible).
- **Authoritative direction preserved.** No article's `cross_refs_out` differs from
  `SKELETON.md`; the derived `cross_refs_in` table in `CROSS-REFS.md` remains valid
  and is **not** regenerated.
- **Reciprocal coherence (both-ends-drafted pairs):** 7↔24, 9↔24, 13↔24, 21↔24 (rights
  ↔ limitation/non-derogable floor); 19↔27 (occupation ↔ work); 29↔30 (family ↔
  child); 34↔35 (foreigners ↔ asylum); 42↔49, 46↔56, 46↔49 (legislative/executive).
  All resolve in both directions and are substantively coherent.
- **Part II limitation pattern:** every fundamental-rights article (7–23) references
  Article 24 except Article 12 (data protection), whose `cross_refs_out` is {84} by
  design — its lawful-basis rule is its own limitation regime. Verified consistent.

## Deferred to the full-draft audit (once all 102 articles exist)

- Forward references into still-undrafted targets — 6, 59, 60, 74, 75, 76, 77, 79, 80,
  83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93 (all Batch 4–6) — are clean at SKELETON
  level (2026-06-08); their prose-level resolution re-runs as the targets are drafted.
- Master document (`constitution.md`) assembly check.
- Lower-law compatibility per article.

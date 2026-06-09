# Cross-reference audit — Batches 1–2 (2026-06-09)

Batch-scoped text-level audit run after Batch 2 (core institutions), per
`prompts/workflow/cross-reference-audit.txt`. Scope: the 32 articles drafted so far
(Batch 1: 1–3, 24, 65–69; Batch 2: 37–46 incl. 42a, 47–58).

## Result: clean

- **Reference resolution: 0 mismatches across 32 articles.** Every article's
  frontmatter `references_articles` is matched by an actual "Article N" reference in
  its prose, and no prose reference is undeclared in frontmatter (Python audit,
  reproducible).
- **Authoritative direction preserved.** No article's `cross_refs_out` (frontmatter
  `references_articles`) differs from `SKELETON.md`. Therefore the mechanically
  derived `cross_refs_in` table in `CROSS-REFS.md` remains valid and is **not
  regenerated** this pass.
- **Reciprocal coherence (both-ends-drafted pairs):** 42↔49 (promulgation power ↔
  presidential duties), 46↔56 (dissolution ↔ no-confidence), 46↔49 (dissolution ↔
  presidential power) all resolve in both directions and are substantively coherent.
- **Range expansion:** Article 42a renders the states-of-exception reservation as
  "Articles 87, 88, 89, and 90" (not the SKELETON summary's "87 to 90" range) so each
  target resolves individually; substance identical.

## Deferred to the full-draft audit (once all 102 articles exist)

- Forward references into undrafted articles — e.g. 24→{87,88}, 42→{77}, 44→{91,92},
  57→{86,87}, 38→{74}, 42a→{75,80,84,85,87–90,93}, 43→{79}, 53 (caretaker) — are
  clean at SKELETON level (2026-06-08 audit) but their **prose-level** resolution and
  lower-law compatibility re-run when the targets are drafted (Batches 3–6).
- Master document (`constitution.md`) assembly check.
- Lower-law compatibility (election code, criminal code, civil/administrative
  procedure, cardinal Acts) for each article.

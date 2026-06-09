# Cross-reference audit — Batch 6 (2026-06-09)

Batch-scoped text-level audit after Batch 6 drafting, per
`prompts/workflow/cross-reference-audit.txt`. Scope: **all 102 drafted units**
(the Preamble + Articles 1–100 + 42a). **The first draft is complete; no
forward references remain.**

## Method

1. Every "Article N" mention in each Batch 6 body was extracted (grep over
   the six files; frontmatter source citations excluded) and compared against
   the frontmatter `references_articles`.
2. The two last forward references in the corpus — 95→38/87/96 and
   100→38/47/65 — originate in Batch 6 itself and now resolve against drafted
   prose.
3. `cross_refs_out` values were compared against SKELETON/CROSS-REFS.md.

## Results

- **Prose ↔ frontmatter:** 6 of 6 Batch 6 articles match exactly; 0
  mismatches, 0 dangling references.
- **Corpus-level closure:** every outbound edge in CROSS-REFS.md now has a
  drafted source and a drafted target; the Article 95 referendum triggers
  (96-core / 95-self / 38-electoral-system) and the no-amendment-during-
  emergency bar (→87) resolve; Article 100's three bridges (65, 47, 38)
  resolve.
- **Out-edge drift from SKELETON: none across any batch.** The CROSS-REFS.md
  tables remain exactly as generated on 2026-06-08.
- **Vehicle discipline verified at corpus level:** cardinal-Act referrals
  appear only in articles on the Article 42a closed list (38, 41, 68, 75, 80,
  84, 85, 87–90, 93); Part XVII uses the sui generis transitional
  constitutional Act; everything else refers to ordinary law.

## Next audit

This was the last batch-scoped audit. The **full** audit now runs at
draft-complete scope, per HANDOFF: text-level reference resolution across all
102 units (done here mechanically), plus the two deferred dimensions —
**lower-law compatibility** (does any article invalidate ordinary law that
should survive Article 98?) and the **master document** (assemble
`constitution.md` and verify part/article ordering and numbering).

**Verdict: clean — 102 units, 0 mismatches, 0 forward references remaining.**

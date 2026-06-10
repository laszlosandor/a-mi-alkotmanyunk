# Cross-reference audit — Batch 5 (2026-06-09)

Batch-scoped text-level audit after Batch 5 drafting, per
`prompts/workflow/cross-reference-audit.txt`. Scope: the 96 drafted units
(95 articles incl. 42a + the Preamble): Batches 1–4 plus Batch 5 (86–90,
91–94, 4–6, Preamble).

## Method

1. Every "Article N" mention in each Batch 5 body was extracted (grep over
   the 13 files) and compared against the frontmatter `references_articles`.
2. Every inbound edge into Batch 5 from previously drafted articles was
   resolved against the new prose (24→87/88, 49→87, 57→86/87, 42a→87–90/93,
   44→91/92, 33→6, 35→9 unaffected).
3. `cross_refs_out` values were compared against SKELETON/CROSS-REFS.md.

## Results

- **Prose ↔ frontmatter:** 13 of 13 Batch 5 units match exactly; 0
  mismatches, 0 dangling references.
- **Inbound resolution:** all previously drafted forward references into
  Batch 5 now resolve. The Article 24(3) ↔ 87/88 coupling is verified in
  both directions.
- **Out-edge drift from SKELETON: none.** CROSS-REFS.md tables unchanged.
  Articles 89, 90, 92, 93, 94, 4, and the Preamble carry no outbound
  references, as mapped.
- **Cardinal-Act closure verified:** Batch 5 cardinal-Act referrals appear
  only in 87(1) (the states-of-exception framework, 42a(h)) and 93(3) (EU
  participation, 42a(i)). Article 4 sends symbol detail to ordinary law per
  the A1 downgrade.

## Remaining forward references (Batch 6 targets)

95→38/87/96 and 100→38/47/65 remain the only undrafted targets; both source
articles are themselves in Batch 6. After Batch 6, no forward references
remain and the **full** text-level / lower-law / master-document audit runs.

**Verdict: clean — 96 units resolve, 0 mismatches, CROSS-REFS.md unchanged.**

# Cross-reference audit — Batch 4 (2026-06-09)

Batch-scoped text-level audit after Batch 4 drafting, per
`prompts/workflow/cross-reference-audit.txt`. Scope: the 83 drafted articles
(Batches 1–3: 1–3, 7–24, 25–36, 37–58 incl. 42a, 65–69; Batch 4: 59–64, 70–73,
74–77, 78–82, 83–85).

## Method

1. For each Batch 4 article, every "Article N" / "Articles N and M" mention in
   the body prose was extracted mechanically (regex over the 22 files) and
   compared against the frontmatter `references_articles`. Self-references to
   paragraphs are excluded.
2. Every inbound edge into Batch 4 from previously drafted articles was
   resolved against the new prose (20→59/60, 12→84, 23→83, 2→76, 22→74/76,
   42→77, 42a→75/80/84/85, 43→79, 38→74).
3. `cross_refs_out` values were compared against SKELETON/CROSS-REFS.md.

## Results

- **Prose ↔ frontmatter:** 22 of 22 Batch 4 articles match exactly; 0
  mismatches, 0 dangling references.
- **Inbound resolution:** all 9 previously drafted forward references into
  Batch 4 now resolve against drafted prose. 0 broken edges.
- **Out-edge drift from SKELETON: none.** No `cross_refs_out` set changed, so
  the CROSS-REFS.md tables are unchanged. Articles 60, 62, 64, 71, 73, 76, 77,
  80, 81, 82, 83, 84, 85 carry no outbound references, as mapped. Articles
  76 and 83 deliberately name institutions (the National Assembly, the
  Constitutional Court) without article numbers to keep their out-edge sets
  empty (the Article 50 technique).
- **Cardinal-Act closure verified at text level:** the only Batch 4 articles
  whose prose contains "cardinal Act" are 75, 80, 84, 85 — exactly the four
  Batch 4 entries on the Article 42a closed list (42a(d), (e), (f), (g)).

## Remaining forward references (Batches 5–6 targets)

49→87, 57→86/87, 24→87/88, 35→9 (resolved), 42a→87–90/93, 87–90, 91–94,
95→38/87/96, 100→38/47/65 — re-audit when Batches 5–6 land. The **full**
text-level / lower-law / master-document audit still waits for the complete
draft.

**Verdict: clean — 83 articles resolve, 0 mismatches, CROSS-REFS.md unchanged.**

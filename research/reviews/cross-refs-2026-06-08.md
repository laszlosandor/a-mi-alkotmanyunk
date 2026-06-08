# Cross-Reference Audit — 2026-06-08

*Mechanical SKELETON-level audit, run after the round-2 reconciliation edits
landed (commit `4b5396f`). Scope is the cross-reference topology only; the
full text-level audit defined in `prompts/workflow/cross-reference-audit.txt`
(reference resolution against article prose, lower-law compatibility, master
document) cannot run yet because no articles have been drafted — `articles/`
is empty. This audit re-runs in full once first drafts exist.*

## Method

Treated `cross_refs_out` in `SKELETON.md` as authoritative (per the CROSS-REFS
authority rule), then:

1. Checked every out-edge target resolves to a real article id.
2. Scanned each article's **summary prose** for "Article N" mentions and
   compared them against that article's `cross_refs_out` (catching references
   the prose makes but the metadata omits).
3. Derived the authoritative inbound map from the corrected out-edges and
   compared it against each article's stated `cross_refs_in`.
4. Rewrote SKELETON's `cross_refs_out`/`cross_refs_in` lines and regenerated
   `CROSS-REFS.md` to match.

## Findings

**Dangling references: 0.** Every out-edge points to an existing article.

**Missing out-edges (prose referenced an article the metadata omitted): 5
— fixed.** These are the substantive findings; the summaries already made the
claims, so the fix is to record the out-edge (authority rule).

| Article | Prose reference | Fix |
|---|---|---|
| 35 (asylum) | "treatment contrary to **Article 9**" (non-refoulement) | `cross_refs_out` 35 → add 9 |
| 42 (legislative process) | "citizens under the conditions set out in **Article 77**" | add 77 |
| 57 (government powers) | "the armed forces (subject to **Articles 86 and 87**)" | add 86, 87 |
| 74 (electoral principles) | "the right to vote … set out in **Article 22**" | add 22 |
| 79 (state budget) | "the procedure set out in **Article 43**" | add 43 |

**Inbound mismatches: 16 — fixed by mechanical regeneration.** Most were
pre-existing asymmetries (flagged but not mechanically applied in the first
reconciliation, §F): missing reciprocal entries for 8←31, 19←27, 29↔30,
34↔35, 42←49, 56←46, 57←45, 60←20, 62←59, 91←44, plus the new round-2 edges
(42a→80/84/85, 63→62, and the five out-edges above). Two were spurious entries
removed because no out-edge justified them:

- **Article 22** inbound listed `76`, but Art 76 (referendum) has no out-edges
  — it does not reference 22. (22→76 exists, not the reverse.) Corrected to
  `[74]`.
- **Article 44** inbound listed `92`, but Art 92 has no out-edges — it does not
  reference 44. (44→92 exists, not the reverse.) Corrected to `[42, 49]`.

## Result

- `SKELETON.md`: only `cross_refs_out`/`cross_refs_in` lines changed (verified
  by diff); 5 out-edges added, all inbound regenerated.
- Re-run of the audit: **0 dangling, 0 mismatches** across 102 articles.
- `CROSS-REFS.md`: outbound table updated (rows 35, 42, 57, 74, 79; the 2026-06-08
  banner removed), inbound table fully regenerated, high-coupling and
  no-cross-references sections refreshed (Art 42a now couples to 80/84/85; the
  fully self-contained set enumerated).
- Drafting prompts regenerated so `references_articles` / `referenced_by_articles`
  match.

## Deferred to the post-drafting audit

The following checks from the workflow prompt require article prose and a
master document, and are out of scope until drafting produces them:

- Reference resolution against the actual text of each cited article.
- Reciprocal power/limit alignment at the prose level.
- Unintended gaps (institution mentioned but never established; right declared
  but no enforcement path).
- Lower-law compatibility (election code, criminal code, civil code,
  administrative procedure code, cardinal Acts).
- `constitution.md` master-document consistency.

Re-run `prompts/workflow/cross-reference-audit.txt` after the first full draft,
and again before adversarial review.

*Cross-reference audit complete: 21 findings (5 missing out-edges, 16 inbound
mismatches), all mechanical, all fixed.*

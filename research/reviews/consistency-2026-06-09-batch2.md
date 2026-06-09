# Consistency pass — Batch 2 (2026-06-09)

Scope: the Batch 2 core-institution articles — National Assembly (37–46, incl.
42a), President (47–51), Government (52–58). Run per
`prompts/workflow/consistency-pass.txt`, wave by wave, scoped to the new articles.
The full-draft pass (text-level reference resolution, lower-law compatibility,
master document) re-runs once all articles exist.

Items flagged for human decision accumulate in HANDOFF; mechanical fixes are
applied and committed per wave.

---

## Wave 2a — National Assembly I (Arts 37–41)

**Clean: 0 high, 0 medium, 0 low.** No fixes required.

- Cross-references resolve: 37→{38,39}, 38→{74}; 39/40/41 self-contained. Every
  prose reference matches frontmatter `references_articles` and SKELETON
  `cross_refs_out`. No outbound edge shifted.
- Terminology: "the People", "National Assembly", "cardinal Act" used per GLOSSARY;
  no "Parliament", no "must", no lowercase "the people" in any body.
- Style: third person; "shall"/"may"/indicative per STYLE; all normative sentences
  within the 30-word cap (Art 39(1) sentence 1 sits at exactly 30); lettered/numbered
  enumeration uniform with Batch 1.
- Substance: 37 (composition + free mandate) → 38 (election/term + PR floor) → 39
  (immunity + 5/6 waiver) → 40 (sessions/quorum/rules) → 41 (committees/inquiry)
  cohere; no contradiction.

Items flagged for human decision (carried to HANDOFF):
- [Art 38] PR floor rendered "proportional, or mixed with a proportional element"
  — deliberate counter to the split post-communist trend (pass-2 Defensible-minority).
- [Art 39] non-impedance clause (DE Art 48(2)) added beyond the one-paragraph
  summary, grounded in the article's title + source rationale.
- [Art 40] explicit public-sittings clause (`PUBMEET` 84% EUw) **not** added —
  accept omission or add?
- [Art 41] German Art 44 minority-trigger (¼ of members compel an inquiry) **not**
  added — a strong opposition-oversight feature; accept omission or add?

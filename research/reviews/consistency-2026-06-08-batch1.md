# Consistency pass — Batch 1 (2026-06-08)

Scope: the nine Batch 1 anchor articles drafted this session — Article 24
(general limitations); the Constitutional Court family (Articles 65–69); the
foundations (Articles 1–3). Run per `prompts/workflow/consistency-pass.txt`,
scoped to the new articles (the full-draft pass re-runs once all articles exist).

**Summary: 0 high, 3 medium, 1 low — all fixed in this session. 6 items flagged
for human decision (carried in HANDOFF).** No contradictions between articles; no
broken cross-references; terminology and YAML clean.

---

## Findings fixed in this session

- [severity: medium] [article: 24] §(4) was a single normative sentence of ~40
  words, over the STYLE 30-word cap.
  Fix: split into two sentences ("Some rights … are reserved to Hungarian
  citizens. Such a right extends to … only as … expressly provides.").
  Status: fixed-in-this-session.

- [severity: medium] [article: 69] §(2) was a single normative sentence of ~37
  words, over the cap.
  Fix: split the annulment rule and the temporal-modulation power into two
  sentences.
  Status: fixed-in-this-session.

- [severity: medium] [article: 24] §(3) listed the four non-derogable rights as
  one ~55-word running sentence.
  Fix: reformatted as a lead-in plus lettered items (a)–(d), matching the
  enumeration style of Article 67(1).
  Status: fixed-in-this-session.

- [severity: low] [article: 66] §(5) used "must" ("A justice must be a jurist of
  high standing"), which STYLE bars as too imperative.
  Fix: reframed as an eligibility gate with "may" — "Only a jurist of high
  standing may be elected as a justice."
  Status: fixed-in-this-session.

## Items flagged for human decision (no change made; see HANDOFF)

- [severity: medium] [article: 1] "indivisible" vs the codeable "unitary" (37%
  EUw). Rendered "a single and indivisible State" in the sovereignty sense; the
  2026-05-29 open question persists. Status: needs-human-decision.
- [severity: medium] [article: 1 or 3] No explicit separation-of-powers clause
  (Poland Art 10 / Portugal Art 111), strongly recommended by
  structure-of-government first-pass §3/§10b but absent from the Batch-1 SKELETON
  summaries. Placement (Art 1 or Art 3) is a human call. Status:
  needs-human-decision.
- [severity: low] [article: 24] German Art 19(1) general-law / citation
  (*Zitiergebot*) strengthening not imported (stayed within summary). Status:
  needs-human-decision.
- [severity: low] [article: 67] Abstract-review standing (e.g. one-fifth of
  members / wide opposition standing) and ex-ante review left to the Article 68
  cardinal Act and law. Status: needs-human-decision.
- [severity: low] [article: 69] Dissent-opinion publication (Spain Art 164) not
  added. Status: needs-human-decision.
- [severity: low] [article: 66] Numeric eligibility thresholds (first-pass §5b
  floated 45+/20 years) and incompatibility rules not added; kept "jurist of high
  standing." Status: needs-human-decision.

---

## Check-by-check notes

**Terminological consistency.** Clean. Defined terms (this Constitution, the
State, the People, Hungarian citizen, fundamental right, cardinal Act, the
Constitutional Court, the National Assembly) used consistently. "justice" added
to GLOSSARY this session as the term for a Constitutional Court member (vs
*judge*). No stray "Parliament", "the country", or lowercase "the people" in any
article body (the one lowercase hit is inside Article 2's `why:` source metadata,
mirroring SKELETON — not normative text).

**Stylistic consistency.** After the fixes above, every article is third person,
indicative/"may"/"shall" per STYLE, no Latin outside the allowed set, no "must".
Sentence lengths within the 30-word cap for normative sentences; enumerations use
the lead-in + (a)/(b)/(c) form.

**Structural consistency.** Article heading (`## Article N — Title`), parenthesised
paragraph numbers, and lettered items are uniform. YAML frontmatter complete and
well-formed in all 9 files (article, title, part, primary_sources,
hungarian_baseline_used, references_articles, referenced_by_articles, status).

**Substantive consistency.** No two articles contradict. The CC chain is coherent:
65 establishes + composes → 66 elects/terms → 67 jurisdiction (+ floor) → 68
procedure/complaint (+ lock) → 69 effects. Art 3(4) names the CC (65, 67) as the
guarantor of supremacy; Art 24(3) binds the emergency articles (87, 88) to the
non-derogable floor; Art 2 routes direct democracy to Art 76. Foundations (1→2,3)
cohere.

**Source diversity.** Appropriately broad for anchor articles: DE (20, 20(2),
20(3), 19, 93–94), ES (1, 159, 161–162, 164), EE (1), SK (1 neutrality), PL (4,
8), HU (2011 CC shell, baseline), plus EU CFR 52, ECHR 15(2), and the
Bulgaria-149 / Germany-93 jurisdiction-floor pairing. DE weighting is expected for
foundational + CC anchors and is consistent with `country-weights.md` (DE rank 4);
no drift to a single source.

**Hungarian-baseline thread.** Visible and load-bearing: the 15-justice CC shell
is kept (baseline §6e); the Art 67 jurisdiction-floor and Art 68 complaint-lock
directly answer the 2013 Fourth-Amendment strip and the 2011 *actio popularis*
abolition (baseline §6f); the 9-year term + thirds rotation + nomination gate
(Art 66) replace the 12-year single-batch vulnerability (baseline §5b, §6e); the
Slovakia neutrality clause (Art 1) answers PLAN §7.

---

## Cross-reference resolution (batch-scoped)

All nine articles' prose references match their frontmatter `references_articles`,
which in turn match SKELETON `cross_refs_out`:

| Article | references_articles | resolved in prose |
|--------|---------------------|-------------------|
| 1 | 2, 3 | ✓ |
| 2 | 76 | ✓ |
| 3 | 65, 67 | ✓ |
| 24 | 7, 9, 13, 21, 87, 88 | ✓ |
| 65 | 66, 67 | ✓ |
| 66 | — | ✓ (none) |
| 67 | 68, 69 | ✓ |
| 68 | — | ✓ (none; cardinal-Act reference is generic) |
| 69 | — | ✓ (none) |

No outbound edge shifted from SKELETON, so `cross_refs_in` is unchanged and
`CROSS-REFS.md` needs no regeneration. Targets not yet drafted (7, 9, 13, 21, 51,
76, 87, 88, 100, 42) were confirmed clean at SKELETON level in the 2026-06-08
audit. The **full** text-level reference resolution, lower-law compatibility, and
master-document (`constitution.md`) checks re-run once the complete draft exists,
per HANDOFF.

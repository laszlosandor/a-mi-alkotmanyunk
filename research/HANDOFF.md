# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session.

---

## Status: Scaffolding complete; ready for article drafting

The shared scaffolding files are in place:

- `research/STYLE.md` — drafting style guide
- `research/SKELETON.md` — full article outline (Preamble + 100 articles in 17 parts)
- `research/GLOSSARY.md` — defined terms
- `research/DECISIONS.md` — foundational decisions log
- `research/CROSS-REFS.md` — cross-reference map

The 16 topic research files in `research/topics/` are also assumed in place.
`research/PLAN.md`, `research/country-weights.md`, and
`research/hungarian-baseline.md` are assumed complete from the earlier phase.

## Recommended drafting order

Drafting can proceed in parallel within batches, but the recommended sequence
is:

**Batch 1 — Anchors that other articles reference**
Run before any other articles:
- Article 24 (general limitations) — referenced by all rights articles
- Article 65, 66, 67, 68, 69 (Constitutional Court) — referenced by rule-of-law
  and individual rights enforcement
- Article 1, 2, 3 (foundational provisions)

**Batch 2 — Core institutions**
- Articles 37–46 (the National Assembly)
- Articles 47–51 (the President)
- Articles 52–58 (the Government)

**Batch 3 — Rights**
- Articles 7–23 (fundamental rights)
- Articles 25–32 (social, economic, and cultural rights)
- Articles 33–36 (duties and citizenship)

**Batch 4 — Specialized institutions**
- Articles 59–64 (judiciary)
- Articles 70–73 (local government)
- Articles 74–77 (elections and direct democracy)
- Articles 78–82 (public finances)
- Articles 83–85 (oversight bodies)

**Batch 5 — System-level provisions**
- Articles 86–90 (defence and emergency)
- Articles 91–94 (international law and EU)
- Articles 4, 5, 6 (foundational provisions left for late drafting because
  they touch on identity questions best settled after rights are drafted)
- The Preamble (draft last — it can be set after all substantive articles
  exist)

**Batch 6 — Closing**
- Articles 95–96 (amendment)
- Articles 97–100 (transitional)

## Discipline reminders

1. Every drafting session reads STYLE.md, SKELETON.md, GLOSSARY.md, DECISIONS.md,
   and CROSS-REFS.md before writing.
2. Every drafting session updates GLOSSARY.md if it introduces a defined term,
   DECISIONS.md if it makes a non-obvious choice, and HANDOFF.md before ending.
3. Run a consistency pass (Session 02 prompt) after every batch of 3–5 articles.
4. Run a cross-reference audit after each complete batch of articles.
5. Adversarial review (Session 05) only after the full draft exists.

## Open questions for human decision

These need a decision before drafting the relevant article:

- **Voting age:** default 18 throughout, or split for European elections?
- **Christian heritage:** referenced (and how) only in the Preamble, or also
  in Article 1?
- **Numeric debt rule:** specify in Article 80 (e.g., 60% of GDP per Maastricht)
  or defer entirely to cardinal Act?
- **Right to housing:** addressed through Articles 26 and 28 (current draft),
  or added as a standalone provision?
- **Term length of the President:** five years (current draft) or seven years?

Add or revise these before the relevant batch is drafted.

## Next concrete action

If proceeding with drafting: launch the Batch 1 anchor articles as parallel
Claude Code sessions using the generated prompts in `articles-prompts/`.

If revising the structure first: edit `research/SKELETON.md` and then
re-run `python scripts/generate-article-prompts.py` to regenerate the
per-article prompts.

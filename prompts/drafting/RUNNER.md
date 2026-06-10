# Runbook for article drafting and revision

How the 102 briefs in this folder relate to actual drafting work. Updated
2026-06-10 to document the practice that produced the complete draft, in
place of the original per-prompt pipeline (which was never used and whose
assumptions did not survive contact — see
`research/reviews/fable5-repo-review-2026-06-10.md` §2/§7).

**State of play:** all 102 units are drafted (statuses draft-v1…v4),
assembled, audited, and adversarially reviewed. This runbook now serves
**revisions** and any future re-drafts.

---

## Mode 1 — interactive batch session (primary; how Batches 1–6 were made)

One Claude Code session works a wave of 3–5 related articles:

1. Read the scaffolding once: `CLAUDE.md`, `research/PLAN.md`, `STYLE.md`,
   `SKELETON.md`, `GLOSSARY.md`, `DECISIONS.md`, `CROSS-REFS.md`,
   `HANDOFF.md`, plus the wave's topic files (first-pass **and** `-pass2`).
2. Draft or revise the wave's articles, committing one
   `feat(article-NN): draft <title>` / `fix(article-NN): <change>` per
   article.
3. Run the wave consistency check; log it in
   `research/reviews/consistency-<date>.md`; append per-article entries to
   `DECISIONS.md`; sync SKELETON summaries/edges for any approved change.
4. Run `scripts/check-cross-refs.py` and `scripts/assemble-constitution.py`
   (both must pass), then commit the scaffolding updates as
   `review(consistency): …`.
5. After a full batch: the cross-reference audit
   (`prompts/workflow/cross-reference-audit.txt`) and a HANDOFF update.

Why this is the primary mode: the four shared scaffolding files are
append-targets for every article, so parallel sessions fight over them,
while one session amortizes the ~100 KB scaffolding read across the whole
wave and catches cross-article inconsistencies while drafting.

## Mode 2 — single-article brief (targeted re-drafts)

For one article, paste `prompts/drafting/article-prompt-NN-slug.txt` into a
fresh session (or open it and follow it in an existing one). The briefs are
regenerated from SKELETON by `scripts/generate-article-prompts.py` and embed
the article's **current status and durability**, the pass-2 reading list,
and the post-draft discipline. Regenerate after any SKELETON change:

```bash
python3 scripts/generate-article-prompts.py
```

## Mode 3 — unattended / parallel (kept for completeness; use sparingly)

`scripts/run-drafting-one.sh <brief> [--worktree]` pipes a brief through
`claude --model claude-fable-5 --effort auto --print
--dangerously-skip-permissions`, logging to `logs/drafting/`. With
`--worktree`, each run gets its own branch + worktree so shared-file edits
do not collide; the merges then conflict on GLOSSARY/DECISIONS/CROSS-REFS/
HANDOFF **by design**, and someone must reconcile them (this is the
expensive part the batch mode avoids — budget for it). Never run two
in-tree sessions in parallel. The workflow prompts in `prompts/workflow/`
are `--print`-safe as of 2026-06-10 (no plan-mode waits).

## After any text change, in any mode

```bash
python3 scripts/check-cross-refs.py        # must print "clean"
python3 scripts/assemble-constitution.py   # regenerates constitution.md
python3 scripts/generate-sources.py        # if primary_sources changed
```

## Sequencing reference (historical)

The dependency-ordered batches that produced the draft — anchors (24,
65–69, 1–3), institutions (37–58), rights (7–36), specialized institutions
(59–85), system level (86–94, 4–6, Preamble), closing (95–100) — are
documented with their wave logs in `research/HANDOFF-archive.md`. New
articles (if the SKELETON ever grows) should slot into that ordering logic:
draft what others reference before what references them.

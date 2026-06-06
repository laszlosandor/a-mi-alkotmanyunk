# Runbook for article drafting

How to turn the 103 generated prompts in this folder into drafted articles in
`articles/`. Mirrors `prompts/research/pass-2/RUNNER.md` but the discipline is
different in one decisive way:

> **Every drafting session writes to the *shared* scaffolding** — it appends to
> `research/GLOSSARY.md`, `research/DECISIONS.md`, `research/CROSS-REFS.md`, and
> `research/HANDOFF.md` in addition to its own `articles/NN-slug.md` — **and it
> commits.** Pass-2 sessions each wrote one private file; drafting sessions all
> write the same four shared files. That changes how you parallelise.

**Do not draft until the round-2 reconciliation is signed off.** The pending
edits in `research/reviews/scaffolding-reconciliation2.md` (especially A1, the
cardinal-Act closed list, and D1, the voting age) change SKELETON summaries that
these prompts are generated from. Drafting first would bake in the open issues.
Sequence: sign off reconciliation2 → apply accepted edits to SKELETON/DECISIONS →
re-run `scripts/generate-article-prompts.py` → then draft.

---

## 0. Prerequisites (once)

```bash
cd /Users/laszlosandor/Documents/GitHub/hungarian-constitution
git switch -c drafting            # work off a drafting branch, not main
ls prompts/drafting/ | wc -l      # expect 103 (.txt) + RUNNER.md
claude model list                 # confirm the Opus 4.8 alias your install exposes
```

If SKELETON changed during reconciliation, regenerate first:

```bash
python scripts/generate-article-prompts.py    # idempotent; rewrites prompts/drafting/*.txt
```

## 1. Draft order — follow the batches in HANDOFF

`research/HANDOFF.md` defines the batch order, and it matters: later articles
reference earlier ones, and the shared scaffolding (GLOSSARY/DECISIONS/CROSS-REFS)
should accrete in dependency order.

- **Batch 1 — anchors** (Art 24 limitations; 65–69 Constitutional Court; 1–3
  foundations). Everything references these. **Draft Batch 1 serially, in-tree.**
- **Batches 2–6** — once the anchors exist, articles within a batch are largely
  independent and can be parallelised on worktrees.

## 2. Two execution modes

### Mode A — serial, in-tree (Batch 1, and any time you want to watch)

One article at a time, in the working tree. The session edits the shared files
and commits before the next starts, so there is no write contention.

```bash
mkdir -p logs/drafting

# Batch 1 anchors, in dependency order:
for n in 24 65 66 67 68 69 1 2 3; do
  prompt=$(ls prompts/drafting/article-prompt-$(printf '%02d' "$n")-*.txt)
  scripts/run-drafting-one.sh "$prompt"      # in-tree; commits on success
done
```

`scripts/run-drafting-one.sh` calls `claude --model claude-opus-4-8 --effort max
--print --dangerously-skip-permissions` against the prompt and tees to
`logs/drafting/`. The prompt itself instructs the session to update the four
shared files and `git commit` with `feat(article-NN): draft <title>`.

### Mode B — parallel, one git worktree per article (Batches 2–6)

Each session runs in its **own git worktree on its own branch**, so the four
shared files never collide. Merge the branches afterwards and let the workflow
passes reconcile the shared files.

```bash
mkdir -p logs/drafting ../uma-worktrees

# Example: draft a rights sub-batch in parallel, each in its own worktree.
for n in 7 8 9 10 11; do
  prompt=$(ls prompts/drafting/article-prompt-$(printf '%02d' "$n")-*.txt)
  scripts/run-drafting-one.sh "$prompt" --worktree &
done
wait

# Merge each draft branch back (review first), then reconcile shared files:
for n in 7 8 9 10 11; do
  slug=$(basename "$(ls prompts/drafting/article-prompt-$(printf '%02d' "$n")-*.txt)" .txt)
  slug="${slug#article-prompt-}"
  git merge --no-ff "draft/${slug}"          # resolve GLOSSARY/DECISIONS/CROSS-REFS/HANDOFF conflicts
  git worktree remove "../uma-worktrees/${slug}"
done
```

The merges *will* conflict on the four shared files — that is expected and
benign (each branch appended different entries). Resolve by keeping all
appends, then run the reconciliation passes in §4 to make them consistent.

> The built-in `Agent` tool with `isolation: "worktree"` does the same thing
> from inside an interactive Claude session, if you'd rather drive it that way
> than from the shell — one agent per article, each in its own worktree.

### Mode C — `/batch` skill

```
/batch model=opus-4.8 effort=max parallel=5 prompts=prompts/drafting/article-prompt-0[7-9]*.txt,prompts/drafting/article-prompt-1[0-1]*.txt
```

Use only for articles in the *same* batch (no cross-dependencies), and prefer
the worktree mode above for the shared-file safety. Confirm `/batch` flags with
`/batch --help`.

## 3. After each batch of 3–5 articles

Run the two workflow passes (from `prompts/workflow/`), in this order:

```bash
# 1. Consistency: terminology, style, structure, substance, source diversity,
#    Hungarian-baseline thread. Fixes mechanical issues, flags the rest.
scripts/run-drafting-one.sh prompts/workflow/consistency-pass.txt   # (or run interactively)

# 2. Cross-reference audit: treat cross_refs_out as authoritative, regenerate
#    cross_refs_in, update CROSS-REFS.md.
scripts/run-drafting-one.sh prompts/workflow/cross-reference-audit.txt
```

(These two are not per-article, so the `run-drafting-one.sh` slug naming is
cosmetic — they still just pipe the prompt to `claude`. Run them in-tree,
serially, never in parallel with drafting.)

## 4. After the full draft exists

```bash
# Seven adversarial personas, parallel, one review file each:
scripts/run-drafting-one.sh prompts/workflow/adversarial-review.txt
# (or spawn 7 worktree agents, one per persona A–G)
```

Then assemble `constitution.md` from `articles/`, and only then start the
Hungarian translation phase (PLAN §6) and the website (below).

## 5. If a session fails or stalls

```bash
# Re-run one article (idempotent — overwrites its articles/NN-slug.md):
scripts/run-drafting-one.sh prompts/drafting/article-prompt-24-general-limitations.txt
```

Drafting sessions are idempotent at the article-file level. If a session
committed partial scaffolding edits before failing, `git show --stat HEAD` to see
what it touched and amend/revert as needed before re-running.

## 6. Cost / time estimate

Per article (Opus 4.8, max effort): ~10–30 min wall-clock, reads the scaffolding
(~100 KB) + 1–3 topic files + the article's primary-source texts (Constitute API
or first-pass quotes). 103 articles serially ≈ a long but finite run; in worktree
parallel batches of 5, the critical path is Batch 1 (serial, ~9 anchors) plus
~5 parallel waves.

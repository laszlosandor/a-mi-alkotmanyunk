#!/usr/bin/env bash
# Draft one article non-interactively from its generated prompt.
#
# Usage:
#   scripts/run-drafting-one.sh <prompt-file> [--worktree]
#
# Examples:
#   # In-tree (serial use — for Batch 1 anchors):
#   scripts/run-drafting-one.sh prompts/drafting/article-prompt-24-general-limitations.txt
#
#   # Isolated git worktree (parallel use — for later batches):
#   scripts/run-drafting-one.sh prompts/drafting/article-prompt-32-environment.txt --worktree
#
# Each drafting session writes ONE article file plus updates to the SHARED
# scaffolding (GLOSSARY, DECISIONS, CROSS-REFS, HANDOFF) and commits. Because
# those four files are shared write targets, running multiple sessions in the
# SAME working tree in parallel will corrupt them. Two safe modes:
#
#   * serial in-tree  — omit --worktree; run one at a time (Batch 1).
#   * parallel worktree — pass --worktree; each session gets its own branch +
#     worktree, so shared-file edits never collide. Merge the branches after,
#     then run the consistency-pass and cross-reference-audit workflows to
#     reconcile the shared files. (See prompts/drafting/RUNNER.md.)

set -euo pipefail

prompt="${1:?usage: $0 <prompt-file> [--worktree]}"
mode="${2:-in-tree}"
name="$(basename "$prompt" .txt)"          # e.g. article-prompt-24-general-limitations
slug="${name#article-prompt-}"             # e.g. 24-general-limitations
log_dir="logs/drafting"
log="${log_dir}/${slug}.log"
mkdir -p "$log_dir"

run_claude() {
  # --effort max: top thinking tier for Opus 4.8.
  # --dangerously-skip-permissions: unattended; the session edits the repo and
  #   commits. Review the resulting commit/diff afterwards.
  claude \
      --model claude-fable-5 \
      --effort auto \
      --print \
      --output-format json \
      --dangerously-skip-permissions \
      < "$prompt"
}

echo "[$(date -Iseconds)] drafting $slug (mode=$mode)" | tee -a "$log"

if [[ "$mode" == "--worktree" ]]; then
  branch="draft/${slug}"
  wt="../uma-worktrees/${slug}"
  mkdir -p ../uma-worktrees
  git worktree add -b "$branch" "$wt" HEAD >>"$log" 2>&1
  ( cd "$wt" && run_claude ) >>"$log" 2>&1
  status=$?
  echo "[$(date -Iseconds)] $slug done in worktree $wt on branch $branch (exit $status)" | tee -a "$log"
  echo "  → review, then: git merge $branch   (and delete the worktree: git worktree remove $wt)" | tee -a "$log"
else
  run_claude >>"$log" 2>&1
  status=$?
  echo "[$(date -Iseconds)] $slug done in-tree (exit $status)" | tee -a "$log"
fi

exit "$status"

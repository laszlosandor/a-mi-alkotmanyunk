#!/usr/bin/env bash
# Run one pass-2 research session non-interactively.
#
# Usage:   scripts/run-pass2-one.sh <prompt-file>
# Example: scripts/run-pass2-one.sh prompts/research/pass-2/session-pass2-11-amendment-procedures.txt
#
# Designed to be invoked one-at-a-time by xargs -P N (or a for-loop).
# Keeping the per-prompt logic in its own script avoids the macOS
# "xargs: command line cannot be assembled, too long" error that
# fires when -I{} substitutes a long inline bash payload.

set -euo pipefail

prompt="${1:?usage: $0 <prompt-file>}"
name="$(basename "$prompt" .txt)"
log_dir="logs/pass2"
log="${log_dir}/${name}.log"
mkdir -p "$log_dir"

echo "[$(date -Iseconds)] starting $name" | tee -a "$log"

# --effort max is the CLI shortcut for the model's max thinking-effort
# tier. No explicit token budget — let the CLI pick the current ceiling
# for the selected model.
#
# --dangerously-skip-permissions runs without per-tool prompts; needed
# for unattended batch use. The sessions only touch the local repo
# working tree (read CCP CSVs, write one pass-2 file, append to
# HANDOFF, commit). Review the diff after the batch completes.
claude \
    --model claude-opus-4-8 \
    --effort extra \
    --print \
    --output-format json \
    --dangerously-skip-permissions \
    < "$prompt" \
    >> "$log" 2>&1

status=$?
echo "[$(date -Iseconds)] finished $name (exit $status)" | tee -a "$log"
exit "$status"

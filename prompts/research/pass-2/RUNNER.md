# Batch runner for pass-2 research

The 16 second-pass research prompts in this folder are independent and
can run in parallel. The user has stipulated **Claude Opus 4.8 at the
"max" thinking-effort tier**.

## Estimated cost / time

Per session (Opus 4.8, max effort, conservative estimate):
- Reads ~50–200 MB of local CSV (filtered, never loaded whole).
- ~20–50 K input tokens (codebook excerpts, first-pass file, SKELETON).
- ~15–40 K output tokens (the pass-2 file ranges 5–15 K words plus
  HANDOFF append).
- ~10–25 minutes wall-clock.

For all 16 in parallel: 25 minutes wall-clock, ~600 K input + ~500 K
output tokens. Easily inside one Pro/Max session window if run from a
single terminal.

## Three viable runners

Pick one. They are listed in order of operational simplicity.

### Option 1 — Headless `claude` CLI in a parallel shell loop (recommended)

The same `claude` CLI you use interactively has a non-interactive mode
(`claude -p` / `--print`). To dispatch all 16 in parallel without
tripping the macOS `xargs: command line cannot be assembled, too long`
error, keep the per-prompt logic in a tiny wrapper script and have
xargs invoke that with just the filename:

```bash
cd /Users/laszlosandor/Documents/GitHub/hungarian-constitution

# Sanity check: list the 16 prompt files
ls prompts/research/pass-2/session-pass2-*.txt

# Run all 16 in parallel.
ls prompts/research/pass-2/session-pass2-16*.txt | \
  xargs -P 1 -n 1 scripts/run-pass2-one.sh
```

The wrapper (`scripts/run-pass2-one.sh`) is short and editable. It
calls `claude --model claude-opus-4-8 --effort max --print
--output-format json --dangerously-skip-permissions` against the prompt
file passed as `$1` and tees stdout/stderr into `logs/pass2/`. Inspect
the script to confirm the flags match your install — adjust the model
alias (`claude model list` to check what's exposed locally) or remove
`--dangerously-skip-permissions` if you prefer to confirm tool use
interactively. `--effort` picks the thinking-effort tier; no explicit
token budget is needed.

**Why a separate script.** macOS `xargs` has a tight cap on the argv
space when `-I{}` substitutes a multi-line `bash -c` payload. The
previous version of this runner inlined the per-prompt logic and hit
that cap. Extracting it to a script keeps xargs's substitution down to
a single filename, which always fits.

**Equivalent plain `for` loop** if you don't want xargs at all:

```bash
mkdir -p logs/pass2
for prompt in prompts/research/pass-2/session-pass2-*.txt; do
  scripts/run-pass2-one.sh "$prompt" &
done
wait
echo "all 16 finished"
```

This forks 16 background `claude` processes in one go and waits for
them. Same effect as `xargs -P 16`, with no xargs.

**HANDOFF race condition.** Each session writes a different
`research/topics/<topic>-pass2.md`, so those files do not collide. The
only shared write target is `research/HANDOFF.md`, which Step 8 of
`_TEMPLATE.md` instructs every session to append to. With 16 parallel
appenders, interleaved writes are likely. Two clean responses:

- *Recommended for first batch:* run sessions serially (`xargs -P 4` or
  even `-P 1`) so HANDOFF appends are ordered. ~25 min serial → ~100 min
  at `-P 4`, but no merge work afterwards.
- *Fastest:* run `-P 16`, then `git diff research/HANDOFF.md` after the
  batch and resolve any duplicate / interleaved entries manually. Each
  session's append is 5–10 lines under a dated heading, so resolution
  is quick.

A future iteration of the pass-2 template could write per-session
deltas to `research/handoff-pending/<topic>.md` and consolidate
post-batch — see "Post-batch consolidation" below.

### Option 2 — GitHub Actions matrix

For an audit-trail-friendly run that does not need a local Mac to stay
awake:

```yaml
# .github/workflows/research-pass2.yml
name: research pass-2
on:
  workflow_dispatch:
jobs:
  pass2:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      max-parallel: 8
      matrix:
        session:
          - 01-preamble-and-state-identity
          - 02-fundamental-rights-and-freedoms
          - 03-social-and-economic-rights
          - 04-structure-of-government-separation-of-powers
          - 05-the-legislature
          - 06-the-executive
          - 07-the-judiciary-and-constitutional-court
          - 08-local-government
          - 09-elections-and-referenda
          - 10-emergency-powers
          - 11-amendment-procedures
          - 12-eu-integration-and-international-law
          - 13-public-finances-and-fiscal-rules
          - 14-ombudsman-and-oversight-bodies
          - 15-transitional-provisions
          - 16-misc-provisions
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install claude SDK
        run: pip install anthropic
      - name: Run pass-2 session
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          python scripts/run-pass2-session.py \
              prompts/research/pass-2/session-pass2-${{ matrix.session }}.txt
      - name: Open PR with results
        uses: peter-evans/create-pull-request@v6
        with:
          branch: research/pass2-${{ matrix.session }}
          commit-message: "research: pass-2 quantitative complement for ${{ matrix.session }}"
          title: "Pass-2 research: ${{ matrix.session }}"
          body: "Automated pass-2 quantitative complement."
```

Each session runs in its own VM, writes its output to a branch, opens a
PR. Merge them serially after review. The HANDOFF conflicts get
resolved at merge time.

The `scripts/run-pass2-session.py` script is sketched in §3 below.

### Option 3 — `/batch` skill from this Claude session

If the user prefers to drive the batch from inside an interactive
Claude session, invoke `/batch` and point it at the 16 prompt files.
This is the option chosen if you want to inspect each session's output
as it lands without setting up a CI pipeline.

```
/batch model=opus-4.8 effort=max parallel=16 prompts=prompts/research/pass-2/session-pass2-*.txt
```

(Exact `/batch` flags depend on the runtime version. Check `/batch
--help`.)

## Post-batch consolidation

Whichever runner is used, the post-batch step is the same:

1. **Confirm all 16 output files exist** at `research/topics/<topic>-pass2.md`.
2. **Run the HANDOFF consolidator** if multiple sessions wrote to
   HANDOFF in parallel (Option 1) — the file may have duplicate or
   misordered entries; sort and de-duplicate by date and topic.
3. **Open a single PR** that introduces all 16 pass-2 files and the
   consolidated HANDOFF, so a human review reads them side by side.
4. **Spawn the reconciliation pass** — analogous to
   `research/reviews/scaffolding-reconciliation.md` but for the new
   findings. This produces the next batch of human decisions on
   SKELETON / DECISIONS edits.

## A minimal `run-pass2-session.py` for Option 2

The pass-2 sessions need **read and write access to the repo** (read
CCP CSVs, write `research/topics/<topic>-pass2.md`, append to HANDOFF,
git-commit). The plain `anthropic` SDK does not expose
Read/Write/Bash tools; the **Claude Agent SDK** does. Use the latter:

```python
#!/usr/bin/env python3
"""Run one pass-2 research session via the Claude Agent SDK."""
import sys, json
from pathlib import Path
from claude_agent_sdk import Agent

PROMPT_PATH = Path(sys.argv[1])
prompt = PROMPT_PATH.read_text()

# Opus 4.8 at max thinking effort. The Agent SDK accepts the same
# --effort levels exposed by the CLI, so no explicit token budget is
# needed — the SDK picks the current ceiling for the chosen model.
agent = Agent(
    model="claude-opus-4-8",
    effort="max",
    tools=["Read", "Write", "Edit", "Bash"],
    permission_mode="acceptAll",     # unattended; review the diff afterwards
)
result = agent.run(prompt)

# Persist transcript for audit
out_dir = Path("logs/pass2")
out_dir.mkdir(parents=True, exist_ok=True)
out_dir.joinpath(PROMPT_PATH.stem + ".json").write_text(
    json.dumps(result.to_dict(), indent=2)
)
```

(Adjust `permission_mode` to `"prompt"` if you want interactive
confirmation per tool call — incompatible with unattended GitHub
Actions runs, but useful for the first session as a sanity check.)

If you have no need to inspect transcripts and just want the side
effects (the files on disk and the commits), the wrapper script
`scripts/run-pass2-one.sh` is simpler — it shells out to the `claude`
CLI and lets the CLI handle tools natively.

## What to do if a session fails

Each session writes to a single output file and (in Options 1 and 3)
to HANDOFF. To re-run a failed session:

```bash
# Re-run session 07 only
scripts/run-pass2-one.sh \
    prompts/research/pass-2/session-pass2-07-the-judiciary-and-constitutional-court.txt
```

The pass-2 prompts are idempotent at the file level — re-running
overwrites the same `<topic>-pass2.md` file. The HANDOFF append should
be guarded by a "skip if already present" check in the prompt itself
(currently the template's Step 8 does not enforce this; consider
adding a `grep -q "Pass-2 quantitative findings for <topic>"
research/HANDOFF.md` check before appending).

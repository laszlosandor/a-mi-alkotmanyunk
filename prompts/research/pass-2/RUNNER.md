# Batch runner for pass-2 research

The 16 second-pass research prompts in this folder are independent and
can run in parallel. The user has stipulated **Claude Opus 4.7 at the
"max" thinking-effort tier**.

## Estimated cost / time

Per session (Opus 4.7, max effort, conservative estimate):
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
(`claude -p` for "prompt" / "print"). Combined with `xargs -P 16` this
is the simplest possible batch runner.

```bash
cd /Users/laszlosandor/Documents/GitHub/hungarian-constitution

# Sanity check: list the 16 prompt files
ls prompts/research/pass-2/session-pass2-*.txt

# Run all 16 in parallel.
ls prompts/research/pass-2/session-pass2-*.txt | \
  xargs -I{} -P 16 -n 1 bash -c '
    name=$(basename "{}" .txt)
    log="logs/pass2-${name}.log"
    mkdir -p logs
    echo "[$(date -Iseconds)] starting $name"
    claude \
        --model claude-opus-4-7-20260415 \
        --max-thinking-tokens 32000 \
        --print \
        --output-format json \
        < "{}" \
        > "$log" 2>&1
    echo "[$(date -Iseconds)] finished $name (exit $?)"
  '
```

Adjust the model identifier to match the Opus 4.7 alias your install
exposes (`claude model list` to check). The exact `--max-thinking-tokens`
budget for the "max" effort tier should match the published headline
number for Opus 4.7 (currently 32 K or 64 K — confirm in `claude config
show`).

Each session writes its output (the pass-2 file + HANDOFF append +
commit) inside the same repo working tree. Because the sessions touch
*different* output files (`research/topics/<topic>-pass2.md`), the only
shared file they all write to is `research/HANDOFF.md`. Run them with
`--allow-tools "Bash(git*)"` or queue the HANDOFF appends serially via
a post-batch consolidator (see Step 3 below).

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
/batch model=opus-4.7 effort=max parallel=16 prompts=prompts/research/pass-2/session-pass2-*.txt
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

```python
#!/usr/bin/env python3
"""Run one pass-2 research session via the Anthropic SDK."""
import sys, os, json
from pathlib import Path
from anthropic import Anthropic

PROMPT_PATH = Path(sys.argv[1])
prompt = PROMPT_PATH.read_text()

client = Anthropic()  # ANTHROPIC_API_KEY from env

# Opus 4.7 with max-effort thinking budget.
resp = client.messages.create(
    model="claude-opus-4-7-20260415",
    max_tokens=64000,
    thinking={"type": "enabled", "budget_tokens": 32000},
    messages=[{"role": "user", "content": prompt}],
)

# Persist transcript for audit
out_dir = Path("logs/pass2")
out_dir.mkdir(parents=True, exist_ok=True)
out_dir.joinpath(PROMPT_PATH.stem + ".json").write_text(
    json.dumps(resp.model_dump(), indent=2)
)
```

This version assumes the prompt is self-contained (which the pass-2
prompts are — they reference local files by path, which the SDK
session can read with its built-in file-read tool when enabled).
For true read/write access (which the sessions need, since they write
the output file and commit), use the **Claude Agent SDK** (`from
claude_agent_sdk import …`) instead of the plain `anthropic` SDK; the
Agent SDK exposes the same Read/Write/Bash tools the interactive CLI
has.

## What to do if a session fails

Each session writes to a single output file and (in Options 1 and 3)
to HANDOFF. To re-run a failed session:

```bash
# Re-run session 07 only
claude --model claude-opus-4-7-20260415 \
       --max-thinking-tokens 32000 \
       --print \
    < prompts/research/pass-2/session-pass2-07-the-judiciary-and-constitutional-court.txt
```

The pass-2 prompts are idempotent at the file level — re-running
overwrites the same `<topic>-pass2.md` file. The HANDOFF append should
be guarded by a "skip if already present" check in the prompt itself
(currently the template's Step 8 does not enforce this; consider
adding a `grep -q "Pass-2 quantitative findings for <topic>"
research/HANDOFF.md` check before appending).

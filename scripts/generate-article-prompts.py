#!/usr/bin/env python3
"""
generate-article-prompts.py

Reads research/SKELETON.md and produces one Claude Code prompt file per
article in prompts/drafting/. Matches the format of the first-pass research
prompts in prompts/research/pass-1/session-NN-*.txt.

Usage:
    python scripts/generate-article-prompts.py

Re-run whenever SKELETON.md changes. The script is idempotent — it overwrites
existing prompt files. If you have customized a prompt manually and want to
keep your version, move it out before re-running.
"""

import re
import sys
from pathlib import Path

# Try yaml; if not available, fall back to a tiny inline parser sufficient
# for the SKELETON.md format we control.
try:
    import yaml
    def parse_yaml(text):
        return yaml.safe_load(text)
except ImportError:
    def parse_yaml(text):
        """Minimal YAML parser for our controlled SKELETON.md format."""
        result = {}
        current_list = None
        current_dict = None
        for line in text.splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            # nested list item under primary_sources
            m = re.match(r"^  - (\w+): (.*)$", line)
            if m and current_list is not None:
                key, val = m.group(1), m.group(2).strip()
                current_dict = {key: _coerce(val)}
                current_list.append(current_dict)
                continue
            m = re.match(r"^    (\w+): (.*)$", line)
            if m and current_dict is not None:
                key, val = m.group(1), m.group(2).strip()
                current_dict[key] = _coerce(val)
                continue
            # top-level key: value. The value may be empty (e.g.
            # "primary_sources:" opens a nested list on the following lines),
            # so the space after the colon must be optional — otherwise the
            # key is never recognised and its block is silently dropped.
            m = re.match(r"^(\w+):\s*(.*)$", line)
            if m:
                key, val = m.group(1), m.group(2).strip()
                if val == "":
                    result[key] = []
                    current_list = result[key]
                    current_dict = None
                else:
                    result[key] = _coerce(val)
                    current_list = None
                    current_dict = None
        return result

    def _coerce(val):
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                return []
            return [_coerce(x.strip()) for x in inner.split(",")]
        if val.lower() in ("yes", "true"):
            return True
        if val.lower() in ("no", "false"):
            return False
        if val.startswith('"') and val.endswith('"'):
            return val[1:-1]
        try:
            return int(val)
        except ValueError:
            return val


REPO_ROOT = Path(__file__).resolve().parent.parent
SKELETON_PATH = REPO_ROOT / "research" / "SKELETON.md"
OUTPUT_DIR = REPO_ROOT / "prompts" / "drafting"


def extract_articles(skeleton_text):
    """Pull (yaml_block, summary_paragraph) tuples from SKELETON.md."""
    # Find all yaml code blocks
    pattern = re.compile(r"```yaml\n(.*?)\n```\n+(.+?)(?=\n---|\n```yaml|\Z)",
                         re.DOTALL)
    out = []
    for match in pattern.finditer(skeleton_text):
        yaml_block = match.group(1)
        summary = match.group(2).strip()
        meta = parse_yaml(yaml_block)
        out.append((meta, summary))
    return out


PROMPT_TEMPLATE = """# Claude Code Session: Article {id_label} — {title}

## Session Name
{session_name}

## Resume Command
To resume this session later, run:
  claude --resume {session_name}

---

## Task

Draft **Article {id_label}: {title}** of the proposed Hungarian constitution.

This article belongs to Part {part}.

### Required reading (in this exact order, before writing any prose)

1. `CLAUDE.md` — project conventions
2. `research/PLAN.md` — overall research plan
3. `research/STYLE.md` — drafting style guide
4. `research/SKELETON.md` — full article outline; locate this article and
   confirm the summary and metadata are still current
5. `research/GLOSSARY.md` — defined terms
6. `research/DECISIONS.md` — prior decisions that constrain this article
7. `research/CROSS-REFS.md` — what this article references and is referenced by
8. `research/HANDOFF.md` — current project state
9. `research/hungarian-baseline.md` — Hungarian constitutional history
10. The following topic research files:
{topic_files}
11. Previously drafted articles in `articles/` that this article references:
{ref_articles}

### Primary source constitutions (per SKELETON.md)

{primary_sources}

### Hungarian baseline use

{hungarian_baseline_block}

### Skeleton summary for this article

> {summary}

### Drafting instructions

Draft the article in `articles/{filename}`. Begin the file with this YAML
frontmatter (filled in by you):

```yaml
---
article: {id_for_yaml}
title: {title}
part: {part}
primary_sources:
{primary_sources_yaml}
hungarian_baseline_used: {hungarian_baseline}
references_articles: {refs_out}
referenced_by_articles: {refs_in}
status: draft-v1
---
```

Then the article text itself. Follow STYLE.md without exception. Use only
defined terms from GLOSSARY.md (if you must introduce a new defined term,
add it to GLOSSARY.md and document the choice in DECISIONS.md).

Stay within the scope of the skeleton summary. If your drafting reveals that
the summary is wrong or incomplete, do NOT silently expand the scope — flag
the issue in HANDOFF.md and ask for a human decision before exceeding the
summary.

### Subagent Instructions

You are encouraged to **freely spawn subagents** for parallelizable subtasks,
for example:
- A subagent to fetch the exact text of the primary source articles from the
  Constitute Project and produce a brief comparison
- A subagent to verify the draft does not contradict any existing article in
  `articles/`
- A subagent to check compatibility with current Hungarian ordinary law
  (election code, criminal code, civil code, administrative procedure code,
  cardinal Acts) and flag any provision that would invalidate existing law
  that should reasonably survive

Use your judgment about which parts benefit from parallel execution.

### Post-draft discipline (CRITICAL)

After writing the article and before declaring completion:

1. **Update `research/GLOSSARY.md`** if you introduced any new defined term.
2. **Append to `research/DECISIONS.md`** any non-obvious drafting choice with
   a one-sentence rationale.
3. **Update `research/CROSS-REFS.md`** if cross-references shifted from the
   plan.
4. **Update `research/HANDOFF.md`** with: what was just completed, what should
   come next, and any concerns flagged for human attention.

Commit with message: `feat(article-{id_label}): draft {title}`

### Self-review pass

Before declaring done, re-read the article and verify:
- It does not contradict any existing article in `articles/`
- It uses only terms in `GLOSSARY.md`
- It does not invalidate Hungarian ordinary law that should reasonably survive
- Tone and structure match the examples in `STYLE.md`
- It is free of provisions on the "avoid contentious" list in `DECISIONS.md`

---

## Output

- Primary output file: `articles/{filename}`
- Updates: `research/GLOSSARY.md`, `research/DECISIONS.md`, `research/CROSS-REFS.md`, `research/HANDOFF.md` as needed
- Confirm completion by printing: "Article {id_label} complete: {title}"
"""


def format_topic_files(topics):
    if not topics:
        return "    (none)"
    return "\n".join(f"    - `research/topics/{t}.md`" for t in topics)


def format_ref_articles(refs):
    if not refs:
        return "    (none — this article references no others)"
    return "\n".join(f"    - `articles/{r:02d}-*.md` (Article {r})"
                     for r in refs if isinstance(r, int))


def format_primary_sources(sources):
    if not sources:
        return "(none specified)"
    out = []
    for s in sources:
        country = s.get("country", "?")
        article = s.get("article", "?")
        why = s.get("why", "")
        out.append(f"- {country}, Article {article}: {why}")
    return "\n".join(out)


def format_primary_sources_yaml(sources):
    if not sources:
        return "  []"
    out = []
    for s in sources:
        out.append(f"  - country: {s.get('country', '?')}")
        out.append(f"    article: {s.get('article', '?')}")
        why = s.get("why", "")
        out.append(f"    why: {why}")
    return "\n".join(out)


def format_hungarian_baseline_block(baseline):
    if baseline is True:
        return ("Hungarian constitutional tradition has a workable provision\n"
                "on this topic. Adapt and modernize rather than starting from\n"
                "scratch. The baseline file documents what to keep and what\n"
                "to discard.")
    elif baseline is False or baseline == "no":
        return ("Hungarian constitutional tradition is not a useful baseline\n"
                "here. Draw from the primary source constitutions listed above.")
    elif str(baseline).lower() == "partial":
        return ("Hungarian tradition partially informs this article. Take\n"
                "what is workable from the baseline; supplement with the\n"
                "primary source constitutions listed above.")
    else:
        return f"See SKELETON.md (hungarian_baseline: {baseline})"


def main():
    if not SKELETON_PATH.exists():
        print(f"ERROR: {SKELETON_PATH} not found.", file=sys.stderr)
        sys.exit(1)
    skeleton = SKELETON_PATH.read_text(encoding="utf-8")
    articles = extract_articles(skeleton)
    if not articles:
        print("ERROR: No articles found in SKELETON.md. Check the file format.",
              file=sys.stderr)
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for meta, summary in articles:
        article_id = meta.get("id", "?")
        slug = meta.get("slug", "untitled")
        title = meta.get("title", "Untitled")
        part = meta.get("part", "?")
        topics = meta.get("topics", []) or []
        primary_sources = meta.get("primary_sources", []) or []
        refs_out = meta.get("cross_refs_out", []) or []
        refs_in = meta.get("cross_refs_in", []) or []
        baseline = meta.get("hungarian_baseline", "no")

        if article_id == "P":
            id_label = "P (Preamble)"
            id_for_yaml = "Preamble"
            session_name = "constitution-draft-preamble"
            filename = "00-preamble.md"
            prompt_filename = "article-prompt-00-preamble.txt"
        else:
            # Accept integer ids (1, 2, …) and integer-with-suffix ids (42a, 42b).
            m = re.match(r"^(\d+)([a-z]?)$", str(article_id))
            if not m:
                print(f"WARN: skipping article with unrecognised id: {article_id}",
                      file=sys.stderr)
                continue
            n, suffix = int(m.group(1)), m.group(2)
            id_label = f"{n}{suffix}"
            id_for_yaml = id_label
            session_name = f"constitution-draft-{n:02d}{suffix}-{slug}"
            filename = f"{n:02d}{suffix}-{slug}.md"
            prompt_filename = f"article-prompt-{n:02d}{suffix}-{slug}.txt"

        content = PROMPT_TEMPLATE.format(
            id_label=id_label,
            id_for_yaml=id_for_yaml,
            title=title,
            part=part,
            session_name=session_name,
            filename=filename,
            topic_files=format_topic_files(topics),
            ref_articles=format_ref_articles(refs_out),
            primary_sources=format_primary_sources(primary_sources),
            primary_sources_yaml=format_primary_sources_yaml(primary_sources),
            hungarian_baseline=baseline,
            hungarian_baseline_block=format_hungarian_baseline_block(baseline),
            refs_out=refs_out,
            refs_in=refs_in,
            summary=summary.replace("\n", " "),
        )

        out_path = OUTPUT_DIR / prompt_filename
        out_path.write_text(content, encoding="utf-8")
        written += 1

    print(f"Wrote {written} article prompts to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

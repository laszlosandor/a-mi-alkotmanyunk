#!/usr/bin/env python3
"""
generate-article-prompts.py

Reads research/SKELETON.md and produces one drafting brief per article in
prompts/drafting/. The briefs serve targeted (re)drafts of single articles;
batch drafting reads the scaffolding directly (see prompts/drafting/RUNNER.md).

Usage:
    python scripts/generate-article-prompts.py

Re-run whenever SKELETON.md changes or article statuses move. Idempotent —
overwrites existing prompt files. If you have customized a prompt manually
and want to keep your version, move it out before re-running.

Status/durability/baseline behaviour: if articles/<file> already exists, the
brief embeds its current `status` and `durability` so a re-draft session
does not regress them; `hungarian_baseline` (yes/no/partial in SKELETON) is
mapped to the article-schema values full/none/partial.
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
ARTICLES_DIR = REPO_ROOT / "articles"
TOPICS_DIR = REPO_ROOT / "research" / "topics"
OUTPUT_DIR = REPO_ROOT / "prompts" / "drafting"


def extract_articles(skeleton_text):
    """Pull (yaml_block, summary_paragraph) tuples from SKELETON.md."""
    pattern = re.compile(r"```yaml\n(.*?)\n```\n+(.+?)(?=\n---|\n```yaml|\Z)",
                         re.DOTALL)
    out = []
    for match in pattern.finditer(skeleton_text):
        yaml_block = match.group(1)
        summary = match.group(2).strip()
        meta = parse_yaml(yaml_block)
        out.append((meta, summary))
    return out


PROMPT_TEMPLATE = """# Drafting brief — Article {id_label}: {title}

This brief serves a targeted draft or re-draft of one article. For batch
work, follow `prompts/drafting/RUNNER.md` and read the scaffolding directly.

---

## Task

Draft **Article {id_label}: {title}** of the proposed Hungarian constitution.

This article belongs to Part {part}. Current file status: **{status}**
(write your output at this status or bump it by one; never regress it).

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
9. `research/topics/hungarian-baseline.md` — Hungarian constitutional history
10. The topic research files (first pass AND the pass-2 quantitative
    complement where it exists):
{topic_files}
11. The drafted articles this article references (and, when re-drafting, the
    article's own current file in `articles/`):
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
durability: {durability}
references_articles: {refs_out}
referenced_by_articles: {refs_in}
status: {status}
---
```

Then the article text itself. Follow STYLE.md without exception. Use only
defined terms from GLOSSARY.md (if you must introduce a new defined term,
add it to GLOSSARY.md and document the choice in DECISIONS.md).

Stay within the scope of the skeleton summary. If your drafting reveals that
the summary is wrong or incomplete, do NOT silently expand the scope — flag
the issue in HANDOFF.md and ask for a human decision before exceeding the
summary.

Work inline in this session — read everything yourself rather than
delegating; the scaffolding files are the context that keeps 102 articles
consistent.

### Post-draft discipline (CRITICAL)

After writing the article and before declaring completion:

1. **Update `research/GLOSSARY.md`** if you introduced any new defined term.
2. **Append to `research/DECISIONS.md`** any non-obvious drafting choice with
   a one-sentence rationale.
3. **Update `research/CROSS-REFS.md`** and the SKELETON edges if
   cross-references shifted from the plan.
4. **Update `research/HANDOFF.md`** with: what was just completed, what should
   come next, and any concerns flagged for human attention.
5. **Run** `scripts/check-cross-refs.py` and
   `scripts/assemble-constitution.py`; both must pass.

Commit a first draft with `feat({commit_label}): draft {title}`; commit a
revision with `fix({commit_label}): <short summary of the change>`.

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
    lines = []
    for t in topics:
        lines.append(f"    - `research/topics/{t}.md`")
        if (TOPICS_DIR / f"{t}-pass2.md").exists():
            lines.append(f"    - `research/topics/{t}-pass2.md`")
    return "\n".join(lines)


def format_ref_articles(refs):
    if not refs:
        return "    (none — this article references no others)"
    lines = []
    for r in refs:
        m = re.match(r"^(\d+)([a-z]?)$", str(r))
        if not m:
            continue
        n, suffix = int(m.group(1)), m.group(2)
        lines.append(f"    - `articles/{n:02d}{suffix}-*.md` (Article {n}{suffix})")
    return "\n".join(lines) if lines else "    (none — this article references no others)"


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


def map_baseline(baseline):
    """SKELETON yes/no/partial -> article-schema full/none/partial."""
    if baseline is True:
        return "full"
    if baseline is False or str(baseline).lower() == "no":
        return "none"
    return str(baseline).lower()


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


def read_existing(filename):
    """Return (status, durability) from an existing article file, if any."""
    path = ARTICLES_DIR / filename
    if not path.exists():
        return "draft-v1", "TBD — record the pass-2 verdict or 'uncoded'"
    fm = path.read_text(encoding="utf-8").split("---", 2)[1]
    status_m = re.search(r"^status:\s*(.+)$", fm, re.M)
    dur_m = re.search(r"^durability:\s*(.+)$", fm, re.M)
    status = status_m.group(1).strip() if status_m else "draft-v1"
    durability = dur_m.group(1).strip() if dur_m else \
        "TBD — record the pass-2 verdict or 'uncoded'"
    return status, durability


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
            commit_label = "preamble"
            filename = "00-preamble.md"
            prompt_filename = "article-prompt-00-preamble.txt"
        else:
            m = re.match(r"^(\d+)([a-z]?)$", str(article_id))
            if not m:
                print(f"WARN: skipping article with unrecognised id: {article_id}",
                      file=sys.stderr)
                continue
            n, suffix = int(m.group(1)), m.group(2)
            id_label = f"{n}{suffix}"
            id_for_yaml = id_label
            commit_label = f"article-{id_label}"
            filename = f"{n:02d}{suffix}-{slug}.md"
            prompt_filename = f"article-prompt-{n:02d}{suffix}-{slug}.txt"

        status, durability = read_existing(filename)

        content = PROMPT_TEMPLATE.format(
            id_label=id_label,
            id_for_yaml=id_for_yaml,
            title=title,
            part=part,
            commit_label=commit_label,
            filename=filename,
            status=status,
            durability=durability,
            topic_files=format_topic_files(topics),
            ref_articles=format_ref_articles(refs_out),
            primary_sources=format_primary_sources(primary_sources),
            primary_sources_yaml=format_primary_sources_yaml(primary_sources),
            hungarian_baseline=map_baseline(baseline),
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

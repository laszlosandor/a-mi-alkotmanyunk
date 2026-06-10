#!/usr/bin/env python3
"""Generate one translation brief per drafted article in prompts/translation/.

Each brief embeds the full English article (frontmatter + body), the
GLOSSARY terminology table, and the STYLE-HU discipline, so a translation
session needs no other context beyond the two reference constitutions.

Idempotent; re-run after any article or GLOSSARY change.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
GLOSSARY = ROOT / "research" / "GLOSSARY.md"
OUTPUT = ROOT / "prompts" / "translation"

TEMPLATE = """# Translation brief — {label}: {title}

## Task

Translate **{label} ({title})** into Hungarian, producing
`translation/{filename}`.

### Required reading (in this order)

1. `research/STYLE-HU.md` — the translation style guide (binding)
2. `research/GLOSSARY.md` — the Hungarian column is the binding terminology
3. The reference constitutions per STYLE-HU §1 (Alaptörvény 2011; 1989 text)
4. The article's entries in `research/DECISIONS.md` (search "Article {num}")
   — they explain wording choices the translation must not flatten
5. The English original, embedded below (status: {status})

### Output

`translation/{filename}` — frontmatter copied from the original plus
`translated_from: {status}` and `translation_status: hu-v1`; body mirrors the
English structure exactly (same paragraphs, same items). Commit:
`feat(translation-{commitnum}): translate {title}`.

### Discipline

- GLOSSARY Hungarian column is authoritative; to change a term, change the
  GLOSSARY first in a separate commit.
- Where the 1989 and 2011 texts diverge, PLAN §6b(3) decides (1989 for
  politicised framings; 2011 for technical modernity).
- Log any grammar-forced sentence split in the commit message.

---

## GLOSSARY terminology (English → Hungarian)

{glossary_table}

---

## English original (translate this; do not edit it here)

````markdown
{article_text}
````
"""


def glossary_rows():
    rows = []
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*([^|]+?)\s*\|[^|]*\|\s*([^|]+?)\s*\|[^|]*\|$", line)
        if m and m.group(1) not in ("Term", "------"):
            rows.append(f"| {m.group(1)} | {m.group(2)} |")
    return "| English | Hungarian |\n|---|---|\n" + "\n".join(rows)


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    table = glossary_rows()
    written = 0
    for f in sorted(ARTICLES.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        fm = text.split("---", 2)[1]
        num = re.search(r"^article:\s*(.+)$", fm, re.M).group(1).strip().strip("'\"")
        title = re.search(r"^title:\s*(.+)$", fm, re.M).group(1).strip()
        status = re.search(r"^status:\s*(.+)$", fm, re.M).group(1).strip()
        label = "the Preamble" if num == "Preamble" else f"Article {num}"
        commitnum = "preamble" if num == "Preamble" else num
        out = OUTPUT / f"translation-prompt-{f.stem}.txt"
        out.write_text(TEMPLATE.format(
            label=label, title=title, num=num, status=status,
            filename=f.name, commitnum=commitnum,
            glossary_table=table, article_text=text.strip(),
        ), encoding="utf-8")
        written += 1
    print(f"Wrote {written} translation briefs to {OUTPUT}")


if __name__ == "__main__":
    main()

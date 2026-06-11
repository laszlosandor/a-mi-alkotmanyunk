#!/usr/bin/env python3
"""One-off pre-adoption consolidation: renumber Article 42a to Article 43
and shift Articles 43-100 to 44-101 (HANDOFF pin 3; DECISIONS 2026-06-10
"final-consolidation plans"; executed 2026-06-11).

Mapping: Preamble and Articles 1-42 unchanged; 42a -> 43; N -> N+1 for
43 <= N <= 100. Total stays 102 units (Preamble + Articles 1-101).

Scope (live files only):
  articles/*.md        frontmatter article/reference lists; English body refs;
                       filenames
  translation/*.md     same, plus Hungarian body refs and the 42/A heading;
                       filenames (translation/README.md body handled too)
  research/SKELETON.md yaml ids and cross_refs lists; English prose summaries
  research/CROSS-REFS.md  the two reference tables (history notes untouched)
  research/GLOSSARY.md definitions ("Article N") and "Appears in" cells
  kozertheto-kiadas.md Hungarian refs
  CONTRIBUTING.md      Hungarian refs

Deliberately NOT touched (historical record keeps the old numbering):
  research/DECISIONS.md, research/HANDOFF-archive.md, research/topics/,
  research/reviews/, research/PLAN.md, prompts/ (regenerated instead).

After running: regenerate prompts and SOURCES.md, reassemble both master
documents, and run scripts/check-cross-refs.py (see the DECISIONS entry of
2026-06-11 for the full consolidation checklist).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def map_token(t: str) -> str:
    """Map one article token under the consolidation."""
    if t in ("42a", "42A", "42/A"):
        return "43"
    if t.isdigit():
        n = int(t)
        if 43 <= n <= 100:
            return str(n + 1)
    return t


# --- English prose: "Article 24", "Articles 87 to 90", "Articles 43 and 44" ---
EN_SPAN = re.compile(
    r"(Articles?\s+)"
    r"((?:\d+[a-z]?)(?:(?:\s*(?:,|and|to|–|—|-)\s*)+\d+[a-z]?)*)"
)


def en_pass(text: str) -> str:
    def repl(m):
        mapped = re.sub(r"\d+[a-z]?", lambda t: map_token(t.group()), m.group(2))
        return m.group(1) + mapped
    return EN_SPAN.sub(repl, text)


# --- Hungarian prose ---------------------------------------------------------
# 1. "42/A. cikk" -> "43. cikk" (also covers the "## 42/A. cikk — " heading)
HU_42A = re.compile(r"42/A\.(?=\s*cikk)")
# 2. dash ranges: "87–90. cikk"
HU_RANGE = re.compile(r"(\d+)(\s*[–—-]\s*)(\d+)(?=\.\s*cikk)")
# 3. chains ending in "cikk": "a 76. cikk", "87., 88., 89. és 90. cikk",
#    "az 59. és a 60. cikkben"
HU_CHAIN = re.compile(r"(?:\d+\s*\.\s*,?\s*(?:és\s+az?\s+|és\s+|az?\s+)?)+cikk")


def hu_pass(text: str) -> str:
    text = HU_42A.sub("43.", text)
    text = HU_RANGE.sub(
        lambda m: map_token(m.group(1)) + m.group(2) + map_token(m.group(3)), text
    )
    return HU_CHAIN.sub(
        lambda m: re.sub(r"\d+", lambda t: map_token(t.group()), m.group()), text
    )


# --- Frontmatter / yaml-block fields ----------------------------------------
LIST_LINE = re.compile(
    r"^((?:references_articles|referenced_by_articles|cross_refs_out|cross_refs_in):\s*)\[(.*?)\]\s*$",
    re.M,
)
ART_LINE = re.compile(r"^(article:\s*)(\S+)\s*$", re.M)
ID_LINE = re.compile(r"^(id:\s*)(\S+)\s*$", re.M)


def map_list_line(m):
    items = [x.strip().strip("'\"") for x in m.group(2).split(",") if x.strip()]
    mapped = sorted({map_token(x) for x in items}, key=int)
    return m.group(1) + "[" + ", ".join(mapped) + "]"


def fm_pass(text: str) -> str:
    text = LIST_LINE.sub(map_list_line, text)
    text = ART_LINE.sub(lambda m: m.group(1) + map_token(m.group(2)), text)
    return text


# --- Per-file handlers --------------------------------------------------------
def do_article_dir(dirpath: Path, hungarian: bool):
    for p in sorted(dirpath.glob("*.md")):
        if p.name == "README.md":
            continue
        fm_raw, body = split_fm(p)
        fm_new = fm_pass(fm_raw)
        body_new = hu_pass(body) if hungarian else en_pass(body)
        write_fm(p, fm_new, body_new)
    # Renames, descending so 100->101 lands before 99->100, 42a->43 last.
    files = [p for p in dirpath.glob("*.md") if re.match(r"\d", p.name)]
    files.sort(key=lambda p: int(re.match(r"(\d+)", p.name).group(1)), reverse=True)
    for p in files:
        m = re.match(r"(\d+)(a?)-(.*)$", p.name)
        old = m.group(1) + m.group(2)
        new = map_token(old)
        if new != old:
            p.rename(p.with_name(f"{new}-{m.group(3)}"))


def split_fm(p: Path):
    parts = p.read_text(encoding="utf-8").split("---", 2)
    if len(parts) < 3:
        sys.exit(f"missing frontmatter in {p}")
    return parts[1], parts[2]


def write_fm(p: Path, fm: str, body: str):
    p.write_text(f"---{fm}---{body}", encoding="utf-8")


def do_skeleton():
    p = ROOT / "research" / "SKELETON.md"
    text = p.read_text(encoding="utf-8")
    # Map yaml blocks (ids + cross_refs lists) and prose segments separately.
    out, pos = [], 0
    for m in re.finditer(r"```yaml\n.*?\n```", text, re.S):
        out.append(en_pass(text[pos:m.start()]))
        block = m.group()
        block = ID_LINE.sub(lambda x: x.group(1) + map_token(x.group(2)), block)
        block = LIST_LINE.sub(map_list_line, block)
        out.append(block)
        pos = m.end()
    out.append(en_pass(text[pos:]))
    p.write_text("".join(out), encoding="utf-8")


def do_crossrefs():
    p = ROOT / "research" / "CROSS-REFS.md"
    text = p.read_text(encoding="utf-8")
    idx = text.find("## Outbound references")
    head, tables = text[:idx], text[idx:]

    def map_row(m):
        src = map_token(m.group(1).strip())
        targets = re.sub(r"\d+[a-z]?", lambda t: map_token(t.group()), m.group(2))
        nature = en_pass(m.group(3)).replace("42a", "43")
        return f"| {src} | {targets.strip()} | {nature.strip()} |"

    tables = re.sub(
        r"^\|\s*(\d+[a-z]?)\s*\|([^|]*)\|([^|]*)\|\s*$", map_row, tables, flags=re.M
    )
    p.write_text(head + tables, encoding="utf-8")


def do_glossary():
    p = ROOT / "research" / "GLOSSARY.md"
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    for i, line in enumerate(lines):
        cells = line.split("|")
        if len(cells) >= 5 and cells[1].strip() not in ("Term", "------", ""):
            cells[2] = en_pass(cells[2])
            if "passim" not in cells[4]:
                cells[4] = re.sub(
                    r"\d+[a-z]?", lambda t: map_token(t.group()), cells[4]
                )
            lines[i] = "|".join(cells)
        else:
            lines[i] = en_pass(line)
    p.write_text("".join(lines), encoding="utf-8")


def do_plain(path: Path, hungarian: bool):
    text = path.read_text(encoding="utf-8")
    path.write_text(hu_pass(text) if hungarian else en_pass(text), encoding="utf-8")


def main():
    do_article_dir(ROOT / "articles", hungarian=False)
    do_article_dir(ROOT / "translation", hungarian=True)
    do_skeleton()
    do_crossrefs()
    do_glossary()
    do_plain(ROOT / "kozertheto-kiadas.md", hungarian=True)
    do_plain(ROOT / "CONTRIBUTING.md", hungarian=True)
    do_plain(ROOT / "translation" / "README.md", hungarian=True)
    print("renumbered: 42a -> 43; 43..100 -> 44..101 (see module docstring "
          "for scope; run the regeneration checklist next)")


if __name__ == "__main__":
    main()

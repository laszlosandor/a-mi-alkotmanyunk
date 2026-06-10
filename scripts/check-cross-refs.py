#!/usr/bin/env python3
"""Mechanical cross-reference checker for the drafted articles.

Checks, across every file in articles/:
  1. prose <-> frontmatter: every "Article N" mentioned in an article body
     appears in its `references_articles`, and vice versa;
  2. dangling targets: every referenced article exists as a drafted file;
  3. inbound regeneration: `referenced_by_articles` matches the inbound set
     mechanically derived from all `references_articles` (the CROSS-REFS.md
     authority rule: outbound is authoritative, inbound is derived);
  4. master document: constitution.md contains every article heading and
     nothing stale.

Exit code 0 = clean; 1 = findings printed.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
MASTER = ROOT / "constitution.md"


def norm(x) -> str:
    return str(x).strip().strip("'\"")


def parse(path: Path):
    text = path.read_text(encoding="utf-8")
    fm, body = text.split("---", 2)[1], text.split("---", 2)[2]
    num = norm(re.search(r"^article:\s*(.+)$", fm, re.M).group(1))

    def fm_list(key):
        m = re.search(rf"^{key}:\s*\[(.*?)\]", fm, re.M | re.S)
        if not m or not m.group(1).strip():
            return set()
        return {norm(x) for x in m.group(1).split(",")}

    # Strip paragraph designators (24(3) -> 24), then collect every article
    # number cited in the body, including "Articles X and Y" enumerations.
    body_clean = re.sub(r"(\d+[a-z]?)\(\d+\)", r"\1", body)
    prose = set()
    for m in re.finditer(
        r"Articles?\s+(\d+[a-z]?(?:(?:,\s+|,?\s+and\s+)\d+[a-z]?)*)", body_clean
    ):
        prose.update(re.findall(r"\d+[a-z]?", m.group(1)))
    prose.discard(num)

    return num, fm_list("references_articles"), fm_list("referenced_by_articles"), prose


def main():
    findings = []
    out_refs, declared_in, prose_refs = {}, {}, {}

    files = {p: parse(p) for p in sorted(ARTICLES.glob("*.md"))}
    nums = {num for num, *_ in files.values()}

    for path, (num, out, inn, prose) in files.items():
        out_refs[num], declared_in[num], prose_refs[num] = out, inn, prose
        if prose != out:
            findings.append(
                f"{path.name}: prose refs {sorted(prose)} != frontmatter {sorted(out)}"
            )
        for t in out | inn:
            if t not in nums:
                findings.append(f"{path.name}: dangling reference to Article {t}")

    derived_in = {n: set() for n in nums}
    for src, targets in out_refs.items():
        for t in targets:
            if t in derived_in:
                derived_in[t].add(src)
    for n in sorted(nums):
        if declared_in[n] != derived_in[n]:
            findings.append(
                f"Article {n}: referenced_by {sorted(declared_in[n])} "
                f"!= derived inbound {sorted(derived_in[n])}"
            )

    if MASTER.exists():
        master = MASTER.read_text(encoding="utf-8")
        for num in nums:
            tag = "## Preamble" if num == "Preamble" else f"### Article {num} —"
            if tag not in master:
                findings.append(f"constitution.md: missing {tag}")
        master_count = len(re.findall(r"^### Article ", master, re.M))
        if master_count != len(nums) - 1:
            findings.append(
                f"constitution.md: {master_count} article headings vs "
                f"{len(nums) - 1} drafted articles"
            )
    else:
        findings.append("constitution.md missing")

    if findings:
        print(f"{len(findings)} finding(s):")
        for f in findings:
            print("  -", f)
        sys.exit(1)
    print(f"clean: {len(nums)} units, prose/frontmatter/inbound/master all consistent")


if __name__ == "__main__":
    main()

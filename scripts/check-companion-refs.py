#!/usr/bin/env python3
"""Check that every article and paragraph cited in tartalom/*.md exists in the Hungarian text.

The companion pages explain the draft; they must not cite a provision that is
not there. This checks references only ("42. cikk", "24. cikk (6) bekezdés",
"88–91. cikk"), not whether the explanation is right. Exit code 1 on findings.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from constitution_tools import load_units  # noqa: E402

units = load_units(ROOT / "translation")
paragraphs = {unit: set(re.findall(r"^\((\d+)\)", data["body"], re.M)) for unit, data in units.items()}

findings = []
for path in sorted((ROOT / "tartalom").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    for match in re.finditer(r"(\d+)\.?\s*[–-]\s*(\d+)\. cikk", text):
        for number in (match.group(1), match.group(2)):
            if number not in units:
                findings.append("{}: no Article {} ({!r})".format(path.name, number, match.group(0)))
    for match in re.finditer(r"(?<![–\d-])(\d+)\. cikk(?:\s*\((\d+)\) bekezdés)?", text):
        article, paragraph = match.group(1), match.group(2)
        if article not in units:
            findings.append("{}: no Article {}".format(path.name, article))
        elif paragraph and paragraph not in paragraphs[article]:
            findings.append("{}: Article {} has no paragraph ({})".format(path.name, article, paragraph))
    for match in re.finditer(r"((?:\d+\.,\s*)+(?:\d+\.\s*és\s*)?)(\d+)\. cikk", text):
        for number in re.findall(r"\d+", match.group(1)):
            if number not in units:
                findings.append("{}: no Article {} in list {!r}".format(path.name, number, match.group(0)))

if findings:
    print("{} finding(s):".format(len(findings)))
    for finding in findings:
        print("  - " + finding)
    raise SystemExit(1)
print("clean: every article and paragraph cited in tartalom/ exists")

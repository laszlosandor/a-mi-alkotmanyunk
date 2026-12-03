#!/usr/bin/env python3
"""Check that every article and paragraph cited in tartalom/*.md exists in the Hungarian text.

The companion pages explain the draft; they must not cite a provision that is
not there. This checks references only ("42. cikk", "24. cikk (6) bekezdés",
"88–91. cikk"), not whether the explanation is right. Following
site/src/lib/remark-article-refs.mjs, external Markdown links
([foreign provision](https://...)) and code spans are excluded so foreign
constitutional citations are not mistaken for our own draft. Exit code 1 on findings.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from constitution_tools import load_units  # noqa: E402


def strip_external_links_and_code(text: str) -> str:
    """Exclude fenced code, inline code, and external links to foreign texts."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"\[[^\]]*\]\(https?://[^)\s]+(?:\s+\"[^\"]*\")?\)", "", text)
    return text


def check_companion_refs(root: Path) -> list[str]:
    units = load_units(root / "translation")
    paragraphs = {
        unit: set(re.findall(r"^\((\d+)\)", data["body"], re.M))
        for unit, data in units.items()
    }

    findings = []
    for path in sorted((root / "tartalom").glob("*.md")):
        text = strip_external_links_and_code(path.read_text(encoding="utf-8"))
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
    return findings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args()
    findings = check_companion_refs(args.root.resolve())
    if findings:
        print("{} finding(s):".format(len(findings)))
        for finding in findings:
            print("  - " + finding)
        raise SystemExit(1)
    print("clean: every article and paragraph cited in tartalom/ exists")


if __name__ == "__main__":
    main()

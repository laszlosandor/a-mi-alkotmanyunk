#!/usr/bin/env python3
"""Reading aid for the Hungarian full read: paired paragraphs and register flags.

It does not judge the translation. It puts each English paragraph beside its
Hungarian counterpart and marks the places a reader should look at first:
paragraph markers that do not mirror, long sentences, a length ratio far from
the rest of the text, and words that STYLE-HU asks us to avoid (officialese and
echoes of the pre-1989 register). A flag is a prompt to read, not a defect.

Usage
  hu_review.py 1-20        paired paragraphs for units 1 to 20 (0 is the Preamble)
  hu_review.py --flags     only the flagged paragraphs, across all 102 units
  hu_review.py --summary   one line per unit: paragraphs, flags, statuses
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = re.compile(r"^\((\d+|[a-z])\)\s")
MAX_WORDS = 30
# pattern -> what to consider instead (STYLE-HU §2-4 and §8)
WATCH = [
    (r"\b\w+(?:ásra|ésre|ásba|ésbe) kerül|\bkerül(?:nek|t|tek|het)?\b[^.]*\b\w+(?:ásra|ésre)\b", "kerül + -ásra/-ésre: use the verb"),
    (r"\bamennyiben\b", "amennyiben: ha"),
    (r"\billetőleg\b|\billetve\b", "illetve/illetőleg: és, vagy"),
    (r"\btekintetében\b|\bvonatkozásában\b", "tekintetében/vonatkozásában: say it directly"),
    (r"\bfoganatosít\w*|\beszközöl\w*|\bhatályosul\w*", "officialese verb"),
    (r"\bdolgozó(?:k|i)?\b|\bnépgazdaság\w*|\btársadalmi szervezet\w*|\bállami szerv(?:ek)?\b", "pre-1989 echo"),
    (r"\bműhely\w*", "never 'műhely'"),
    (r"\bbiztosításra\b|\bmegvalósításra\b|\bvégrehajtásra\b", "nominal chain"),
]


def load(folder):
    units = {}
    for path in sorted((ROOT / folder).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue                                  # a README, not a unit
        _, front, body = text.split("---", 2)
        number = re.search(r"^article:\s*(.+)$", front, re.M).group(1).strip()
        key = 0 if number == "Preamble" else int(number)
        status = (re.search(r"^translation_status:\s*(.+)$", front, re.M)
                  or re.search(r"^status:\s*(.+)$", front, re.M))
        paragraphs = []          # the files are hard-wrapped: rebuild logical paragraphs
        fresh = True
        for line in body.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                fresh = True
                continue
            if fresh or MARKER.match(line):
                paragraphs.append(line)
            else:
                paragraphs[-1] += " " + line
            fresh = False
        units[key] = {"path": path, "paragraphs": paragraphs, "status": status.group(1).strip() if status else ""}
    return units


def markers(paragraphs):
    return [m.group(1) for p in paragraphs if (m := MARKER.match(p))]


def flags_for(english, hungarian, ratio_band):
    found = []
    longest = max((len(s.split()) for s in re.split(r"(?<=[.;:])\s+", hungarian)), default=0)
    if longest > MAX_WORDS:
        found.append("sentence of {} words".format(longest))
    for pattern, advice in WATCH:
        if re.search(pattern, hungarian, re.I):
            found.append(advice)
    if len(re.findall(r"\bvalamint\b", hungarian, re.I)) >= 2:
        found.append("valamint twice")
    if english:
        ratio = len(hungarian.split()) / max(1, len(english.split()))
        if not ratio_band[0] <= ratio <= ratio_band[1] and len(english.split()) >= 8:
            found.append("length ratio {:.2f}".format(ratio))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("range", nargs="?", help="unit or range, e.g. 7 or 7-23")
    parser.add_argument("--flags", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    english, hungarian = load("articles"), load("translation")
    if not (args.range or args.flags or args.summary):
        parser.error("give a range, --flags or --summary")
    low, high = 0, 101
    if args.range:
        first, _, last = args.range.partition("-")
        low, high = int(first), int(last or first)
    band = (0.42, 1.30)          # Hungarian runs at 0.5 to 1.1 of the English word count; flag only outliers
    total = 0
    for key in sorted(english):
        if not low <= key <= high:
            continue
        en, hu = english[key]["paragraphs"], hungarian[key]["paragraphs"]
        unit_flags = []
        if markers(en) != markers(hu) or len(en) != len(hu):
            unit_flags.append(("", "paragraph markers do not mirror: EN {} / HU {}".format(len(en), len(hu)), ""))
        for index, paragraph in enumerate(hu):
            partner = en[index] if index < len(en) and len(en) == len(hu) else ""
            for flag in flags_for(partner, paragraph, band):
                unit_flags.append((paragraph[:4].strip(), flag, paragraph))
        total += len(unit_flags)
        if args.summary:
            print("{:>3} {:2} paragraphs {:2} flags  {}  {}".format(
                key, len(hu), len(unit_flags), hungarian[key]["status"], hungarian[key]["path"].name))
            continue
        if args.flags:
            for where, flag, paragraph in unit_flags:
                print("{:>3} {:4} {} | {}".format(key, where, flag, paragraph[:150]))
            continue
        print("\n" + "=" * 6 + " {} {}".format(key, hungarian[key]["path"].name))
        for where, flag, _ in unit_flags:
            print("  ! {} {}".format(where, flag))
        for index in range(max(len(en), len(hu))):
            print("EN " + (en[index] if index < len(en) else "—"))
            print("HU " + (hu[index] if index < len(hu) else "—"))
    print("\n{} flags".format(total), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

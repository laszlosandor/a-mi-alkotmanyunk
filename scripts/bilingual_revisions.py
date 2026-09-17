#!/usr/bin/env python3
"""Record the exact EN/HU source pairs inspected during a bilingual review.

Hashes establish which files a record covers; they do not certify legal meaning
or native proofreading. The initial import explicitly makes no new review claim.

Usage after actually reviewing the current pair(s):
  python scripts/bilingual_revisions.py record --article 1 2 Preamble \
    --reviewer 'Reviewer name' --note 'What was checked and any limitations'
Metadata-only changes may use --kind metadata-review, which refuses body changes.
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from constitution_tools import EXPECTED_UNITS, ROOT, hashes, load_units, unit_key

LEDGER_PATH = Path("research/bilingual-revisions.json")


def pair_record(root, unit, english, hungarian, kind, reviewer, note):
    return {
        "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "kind": kind,
        "reviewer": reviewer,
        "note": note,
        "en": {"path": str(english["path"].relative_to(root)), **hashes(english)},
        "hu": {"path": str(hungarian["path"].relative_to(root)), **hashes(hungarian)},
    }


def check_ledger(root, english, hungarian):
    findings = []
    path = root / LEDGER_PATH
    try:
        ledger = json.loads(path.read_text(encoding="utf-8"))
        if ledger.get("schema_version") != 1:
            raise ValueError("unsupported schema_version")
        units = ledger["units"]
        if not isinstance(units, dict) or set(units) != EXPECTED_UNITS:
            raise ValueError("must contain exactly Preamble and Articles 1–101")
        for unit in sorted(EXPECTED_UNITS, key=unit_key):
            history = units[unit]["revisions"]
            if not isinstance(history, list) or not history:
                raise ValueError("Article {} has no revision records".format(unit))
            record = history[-1]
            if record["kind"] not in ("baseline-import", "bilingual-review", "metadata-review"):
                raise ValueError("Article {} has an invalid review kind".format(unit))
            if not record["reviewer"].strip() or not record["note"].strip() or not record["recorded_at"]:
                raise ValueError("Article {} lacks review attribution or note".format(unit))
            for language, source in (("en", english[unit]), ("hu", hungarian[unit])):
                expected = {"path": str(source["path"].relative_to(root)), **hashes(source)}
                if record[language] != expected:
                    findings.append("Article {}: {} source/body hashes differ from the recorded bilingual pair; "
                                    "review both texts, then record the pair (draft status is not a source revision)"
                                    .format(unit, language.upper()))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        findings.append("{}: invalid or missing ledger: {}".format(LEDGER_PATH, error))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    commands = parser.add_subparsers(dest="command", required=True)
    baseline = commands.add_parser("import-baseline", help="one-time import of a committed pair, without claiming new review")
    baseline.add_argument("--ref", default="HEAD")
    record = commands.add_parser("record", help="append an attributable record after inspecting both language versions")
    record.add_argument("--article", nargs="+", required=True)
    record.add_argument("--reviewer", required=True)
    record.add_argument("--note", required=True)
    record.add_argument("--kind", choices=("bilingual-review", "metadata-review"), default="bilingual-review")
    commands.add_parser("check", help="read-only check of the currently recorded file pairs")
    args = parser.parse_args()
    root = args.root.resolve()
    path = root / LEDGER_PATH
    try:
        english, hungarian = load_units(root / "articles"), load_units(root / "translation")
        if args.command == "check":
            findings = check_ledger(root, english, hungarian)
            if findings:
                sys.exit("\n".join(findings))
            print("clean: all 102 bilingual source pairs match their recorded hashes (not a semantic certification)")
            return
        if args.command == "import-baseline":
            if path.exists():
                raise ValueError("baseline ledger already exists; append actual reviews with record")
            commit = subprocess.check_output(["git", "rev-parse", "--verify", args.ref + "^{commit}"], cwd=root, text=True).strip()
            def committed(source):
                return subprocess.check_output(["git", "show", commit + ":" + str(source.relative_to(root))], cwd=root, text=True)
            english = load_units(root / "articles", committed)
            hungarian = load_units(root / "translation", committed)
            ledger = {
                "schema_version": 1,
                "purpose": "Exact paired source revisions; hashes are mechanical evidence, not proof of semantic equivalence or native review.",
                "baseline_commit": commit,
                "units": {},
            }
            for unit in sorted(EXPECTED_UNITS, key=unit_key):
                ledger["units"][unit] = {"revisions": [pair_record(root, unit, english[unit], hungarian[unit],
                    "baseline-import", "Mechanical import of existing committed draft",
                    "Baseline import, not new semantic/native review. Existing hu-v2 status is preserved; final native proofreading remains pending.")]}
        else:
            if not args.reviewer.strip() or not args.note.strip():
                raise ValueError("reviewer and note must describe an actual review")
            ledger = json.loads(path.read_text(encoding="utf-8"))
            if ledger.get("schema_version") != 1:
                raise ValueError("unsupported ledger schema")
            requested = set(args.article)
            if requested - EXPECTED_UNITS:
                raise ValueError("unknown article(s): " + ", ".join(sorted(requested - EXPECTED_UNITS)))
            for unit in sorted(requested, key=unit_key):
                history = ledger["units"][unit]["revisions"]
                new = pair_record(root, unit, english[unit], hungarian[unit], args.kind, args.reviewer.strip(), args.note.strip())
                if args.kind == "metadata-review":
                    if any(new[language]["body_sha256"] != history[-1][language]["body_sha256"] for language in ("en", "hu")):
                        raise ValueError("Article {}: body changed; a bilingual-review is required".format(unit))
                history.append(new)
        # Write once, after validating every requested pair; avoid partial updates.
        path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Recorded {} in {}".format(args.command, LEDGER_PATH))
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Re-derive the load-bearing pass-2 statistics from the local CCP data.

The pass-2 research (logs/pass2_*_prevalence.py) computed score-weighted
EU-26 prevalence ("EUw") for hundreds of variables; a handful of those
numbers were decision-critical for the drafted text. This script re-derives
those numbers with the same methodology (latest in-force row per country,
year >= 1990 snapshot, composite scores from research/country-weights.md)
and PASS/FAILs them against the values quoted in DECISIONS/HANDOFF.

Also (re)writes research/country-weights-extract.csv (the machine-readable
weights table PLAN §10b references).

Requires data/characteristics/ccpcnc_v5.csv locally (gitignored; see
data/characteristics/manifest.txt).
"""

import csv
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data" / "characteristics" / "ccpcnc_v5.csv"
EXTRACT = ROOT / "research" / "country-weights-extract.csv"

# Composite scores, research/country-weights.md (PLAN §2c); names as in CCP.
EU_SCORE = {
    "Ireland": .751, "Malta": .726, "Austria": .721, "Germany": .711,
    "Luxembourg": .701, "Finland": .697, "Slovenia": .678,
    "Slovak Republic": .671, "Sweden": .668, "Denmark": .661,
    "Greece": .651, "Spain": .643, "Portugal": .642, "Poland": .635,
    "Netherlands": .629, "Lithuania": .627, "Estonia": .618,
    "Czech Republic": .616, "Latvia": .597, "Cyprus": .591,
    "Croatia": .569, "Romania": .559, "France": .555, "Italy": .547,
    "Bulgaria": .537, "Belgium": .536,
}

# (label, column, value(s), quoted EUw %, tolerance pp, where quoted)
CLAIMS = [
    ("voting age 18 (VOTEMIN=1)", "votemin", [1], 73, 3, "DECISIONS 2026-06-08 D1"),
    ("limited immunity (IMMUNITY=2)", "immunity", [2], 100, 3, "HANDOFF topic 05"),
    ("four-year term (LHTERM=4)", "lhterm", [4], 69, 3, "HANDOFF topics 05/09"),
    ("electoral commission (OVERSGHT=1)", "oversght", [1], 20, 3, "DECISIONS 2026-06-08 C3"),
    ("12-year CC term (CONTERM=12)", "conterm", [12], 5.4, 1.5, "HANDOFF topic 07"),
    ("emergency regime (EM=1)", "em", [1], 81, 3, "HANDOFF topic 10"),
    ("eternity clause (UNAMEND=1)", "unamend", [1], 37, 3, "HANDOFF topic 11"),
    ("two-thirds amendment (AMNDAPCT=3)", "amndapct", [3], 50, 3, "HANDOFF topic 11"),
    ("referendum mechanism (REFEREN=1)", "referen", [1], 85, 3, "HANDOFF topic 09"),
    ("environment clause (ENV=1)", "env", [1], 88, 3, "HANDOFF topic 03"),
]


def main():
    if not CSV.exists():
        sys.exit(f"ERROR: {CSV} not found — download per the manifest first.")

    df = pd.read_csv(CSV, low_memory=False)
    df.columns = [c.lower() for c in df.columns]
    latest = (df[df["c_inforce"] == 1]
              .sort_values("year")
              .drop_duplicates("cowcode", keep="last"))
    n = latest[latest["year"] >= 1990].copy()

    missing = [c for c in EU_SCORE if c not in set(n["country"])]
    if missing:
        sys.exit(f"ERROR: EU pool names missing from CCP data: {missing}")

    eu = n[n["country"].isin(EU_SCORE)].copy()
    eu["score"] = eu["country"].map(EU_SCORE)
    totw = eu["score"].sum()

    EXTRACT.parent.mkdir(exist_ok=True)
    with EXTRACT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["country", "score", "status"])
        for c, s in sorted(EU_SCORE.items(), key=lambda kv: -kv[1]):
            w.writerow([c, s, "EU"])
    print(f"wrote {EXTRACT.relative_to(ROOT)} ({len(EU_SCORE)} EU rows)\n")

    print(f"{'claim':<38} {'quoted':>7} {'derived':>8}  verdict  (source)")
    print("-" * 90)
    failures = 0
    for label, col, vals, quoted, tol, src in CLAIMS:
        if col not in eu.columns:
            print(f"{label:<38} {quoted:>6}% {'n/a':>8}  COLUMN MISSING ({src})")
            failures += 1
            continue
        # CCP columns load with mixed dtypes; compare numerically.
        series = pd.to_numeric(eu[col], errors="coerce")
        derived = 100 * eu.loc[series.isin(vals), "score"].sum() / totw
        ok = abs(derived - quoted) <= tol
        verdict = "PASS" if ok else "FAIL"
        if not ok:
            failures += 1
        print(f"{label:<38} {quoted:>6}% {derived:>7.1f}%  {verdict}     ({src})")

    print("-" * 90)
    if failures:
        print(f"{failures} claim(s) did not verify — investigate before relying on them.")
        sys.exit(1)
    print("All quoted pass-2 statistics re-derived within tolerance.")


if __name__ == "__main__":
    main()

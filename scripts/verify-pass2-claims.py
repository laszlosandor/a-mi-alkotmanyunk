#!/usr/bin/env python3
"""Verify the decision-relevant CCP v5 statistics without rewriting history.

This is a reproduction of dated constitutional-text coding, not a census of
current institutions. The 26 EU peers exclude Hungary. Whole-peer rates retain
all 26 observations in the denominator; conditional rates are labelled.

Requires the restricted local Characteristics CSV (see its manifest). Normal
runs only check; --write-extract deliberately regenerates the public peer
crosswalk. --json provides the same evidence, including code distributions.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data/characteristics/ccpcnc_v5.csv"
EXTRACT = ROOT / "research/country-weights-extract.csv"
WEIGHTS = ROOT / "research/country-weights.md"
PINNED_SHA256 = "11a3e203676edae97dbaa54d6d8008fb80fac95cd3149c59d587953013958ccf"
REFERENCE_YEAR = 2023

# Table label -> (CCP name, polity identifier). Hungary is a separate baseline.
EU_PEERS = {
    "Ireland": ("Ireland", 205), "Malta": ("Malta", 338),
    "Austria": ("Austria", 305), "Germany": ("Germany", 260),
    "Luxembourg": ("Luxembourg", 212), "Finland": ("Finland", 375),
    "Slovenia": ("Slovenia", 349), "Slovakia": ("Slovak Republic", 317),
    "Sweden": ("Sweden", 380), "Denmark": ("Denmark", 390),
    "Greece": ("Greece", 350), "Spain": ("Spain", 230),
    "Portugal": ("Portugal", 235), "Poland": ("Poland", 290),
    "Netherlands": ("Netherlands", 210), "Lithuania": ("Lithuania", 368),
    "Estonia": ("Estonia", 366), "Czech Rep.": ("Czech Republic", 316),
    "Latvia": ("Latvia", 367), "Cyprus": ("Cyprus", 352),
    "Croatia": ("Croatia", 344), "Romania": ("Romania", 360),
    "France": ("France", 220), "Italy": ("Italy", 325),
    "Bulgaria": ("Bulgaria", 355), "Belgium": ("Belgium", 211),
}

# label, variable, numerator code, quoted rounded %, denominator, source.
# Historical integer rounding permits at most half a percentage point, not
# the former arbitrary 3 pp. One-decimal claims permit at most 0.05 pp.
CLAIMS = [
    ("Voting age 18", "votemin", 1, "73", "EU-26", "DECISIONS 2026-06-08 D1"),
    ("Limited immunity", "immunity", 2, "100", "EU-26", "HANDOFF archive topic 05"),
    ("Four-year legislative term", "lhterm", 4, "69", "EU-26", "HANDOFF archive topics 05/09"),
    ("Electoral commission", "oversght", 1, "20", "EU-26", "DECISIONS 2026-06-08 C3"),
    ("12-year CC term (whole peer pool)", "conterm", 12, "4.1", "EU-26", "September 2026 errata"),
    ("12-year CC term (CC states)", "conterm", 12, "5.4", "EU-CC", "judiciary pass-2 §2c"),
    ("Emergency regime", "em", 1, "81", "EU-26", "HANDOFF archive topic 10"),
    ("Eternity clause", "unamend", 1, "37", "EU-26", "HANDOFF archive topic 11"),
    ("Two-thirds amendment threshold", "amndapct", 3, "50", "EU-26", "HANDOFF archive topic 11"),
    ("Referendum mechanism", "referen", 1, "85", "EU-26", "HANDOFF archive topic 09"),
    ("Environment clause", "env", 1, "88", "EU-26", "HANDOFF archive topic 03"),
]
ELIGIBILITY = {"votemin": ("voteres", 1), "conterm": ("judcrts_2", 1),
               "amndapct": ("amndamaj", 1)}


def peer_rows():
    rows = []
    for line in WEIGHTS.read_text(encoding="utf-8").splitlines():
        cells = [v.strip() for v in line.strip().strip("|").split("|")]
        if len(cells) != 10 or not re.fullmatch(r"\d+", cells[0]) or cells[-1] != "EU":
            continue
        name, code = EU_PEERS[cells[1]]
        rows.append({"country": name, "cowcode": code, "score": cells[2], "status": "EU"})
    if len(rows) != 26 or len({row["cowcode"] for row in rows}) != 26:
        raise ValueError("Expected exactly 26 distinct EU peers in country-weights.md")
    return rows


def crosswalk_text(rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=["country", "cowcode", "score", "status"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def parse_num(val):
    if val is None or val == "":
        return None
    try:
        f = float(val)
        return int(f) if f == int(f) else f
    except ValueError:
        return None


def weight_sum(records):
    # Decimal preserves the published three-decimal editorial weights exactly.
    return sum((Decimal(str(row["score"])) for row in records), Decimal(0))


def code_distribution(records, column):
    parsed = [(row, parse_num(row.get(column))) for row in records]
    unique_vals = sorted({val for _, val in parsed if val is not None})
    result = {}
    for value in unique_vals:
        subset = [row for row, val in parsed if val == value]
        key = str(int(value)) if isinstance(value, int) or value == int(value) else str(value)
        result[key] = {"n": len(subset), "weight": str(weight_sum(subset))}
    missing = [row for row, val in parsed if val is None]
    if missing:
        result["missing"] = {"n": len(missing), "weight": str(weight_sum(missing))}
    return result


def check_claim(records, claim):
    label, column, value, expected, pool, source = claim
    denominator = records if pool == "EU-26" else [r for r in records if parse_num(r.get("judcrts_2")) == 1]
    numerator = [r for r in denominator if parse_num(r.get(column)) == value]
    numerator_weight, denominator_weight = weight_sum(numerator), weight_sum(denominator)
    derived = Decimal(100) * numerator_weight / denominator_weight
    target = Decimal(expected)
    rounded = derived.quantize(target, rounding=ROUND_HALF_UP)
    eligibility = None
    if column in ELIGIBILITY:
        gate, answer = ELIGIBILITY[column]
        eligible = [r for r in records if parse_num(r.get(gate)) == answer]
        eligibility = {"condition": f"{gate}={answer}", "n": len(eligible),
                       "weight": str(weight_sum(eligible))}
    return {"claim": label, "variable": column, "code": value, "source": source,
            "pool": pool, "numerator_n": len(numerator), "denominator_n": len(denominator),
            "numerator_weight": str(numerator_weight), "denominator_weight": str(denominator_weight),
            "derived_percent": str(derived), "expected_rounded_percent": expected,
            "pass": rounded == target, "code_distribution": code_distribution(denominator, column),
            "conditional_eligibility": eligibility}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-extract", action="store_true")
    parser.add_argument("--json", action="store_true", help="print verification details as JSON")
    args = parser.parse_args()
    if not CSV.exists():
        sys.exit(f"ERROR: {CSV} not found; restore it privately per the manifest.")
    actual_hash = digest(CSV)
    if actual_hash != PINNED_SHA256:
        sys.exit("ERROR: Characteristics CSV differs from the verified v5 input. Review the version and errata before updating the pin.")
    peers = peer_rows()
    expected_extract = crosswalk_text(peers)
    if args.write_extract:
        EXTRACT.write_text(expected_extract, encoding="utf-8")
    elif not EXTRACT.exists() or EXTRACT.read_text(encoding="utf-8") != expected_extract:
        sys.exit("ERROR: peer extract differs from country-weights.md; review and run --write-extract.")
    needed_cols = {"country", "cowcode", "year", "c_inforce", "coding_available", "coding_imputed",
                   "judcrts_2", "voteres", "amndamaj"} | {claim[1] for claim in CLAIMS}
    rows = []
    pair_counts = Counter()
    with CSV.open("r", encoding="utf-8", errors="replace", newline="") as fh:
        reader = csv.reader(fh)
        header = [col.lower() for col in next(reader)]
        col_idx = {col: idx for idx, col in enumerate(header) if col in needed_cols}
        for raw in reader:
            rec = {col: raw[idx] for col, idx in col_idx.items() if idx < len(raw)}
            rec["cowcode"] = int(rec["cowcode"])
            rec["year"] = int(rec["year"])
            rec["c_inforce_num"] = parse_num(rec.get("c_inforce"))
            pair_counts[(rec["cowcode"], rec["year"])] += 1
            rows.append(rec)

    inforce = [r for r in rows if r["c_inforce_num"] == 1]
    max_year_by_cow = {}
    for r in inforce:
        c = r["cowcode"]
        if c not in max_year_by_cow or r["year"] > max_year_by_cow[c]:
            max_year_by_cow[c] = r["year"]
    terminal = [r for r in inforce if r["year"] == max_year_by_cow[r["cowcode"]]]
    term_pairs = Counter((r["cowcode"], r["year"]) for r in terminal)
    if any(v > 1 for v in term_pairs.values()):
        sys.exit("ERROR: duplicate terminal polity-year observations; choose the appropriate event explicitly.")

    latest_by_cow = {}
    for r in sorted(inforce, key=lambda x: (x["year"], x["cowcode"])):
        latest_by_cow[r["cowcode"]] = r
    latest = list(latest_by_cow.values())
    historical = [r for r in latest if r["year"] >= 1990]
    current = [r for r in latest if r["year"] == REFERENCE_YEAR]

    peer_by_key = {(p["cowcode"], p["country"]): p for p in peers}
    eu = []
    for r in current:
        key = (r["cowcode"], r["country"])
        if key in peer_by_key:
            merged = dict(r)
            merged.update(peer_by_key[key])
            eu.append(merged)
    if len(eu) != 26:
        sys.exit("ERROR: not all 26 named EU peers have in-force 2023 observations.")

    records = [check_claim(eu, claim) for claim in CLAIMS]
    dup_rows = sum(v for v in pair_counts.values() if v > 1)
    result = {"source_sha256": actual_hash, "reference_year": REFERENCE_YEAR,
              "source_rows": len(rows), "historical_duplicate_polity_year_rows": dup_rows,
              "terminal_inforce_polities": len(latest),
              "historical_post1990_polities": len(historical), "reference_year_polities": len(current),
              "historical_terminal_years": {str(k): int(v) for k, v in sorted(Counter(r["year"] for r in historical).items())},
              "historical_pre2023_members": [{"cowcode": r["cowcode"], "country": r["country"], "year": r["year"]}
                                             for r in historical if r["year"] < REFERENCE_YEAR],
              "eu_peer_n": len(eu), "eu_peer_weight": str(weight_sum(eu)),
              "eu_coding_available": code_distribution(eu, "coding_available"),
              "eu_coding_imputed": code_distribution(eu, "coding_imputed"),
              "claims": records}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"CCP v5 SHA-256: {actual_hash}")
        print(f"{len(rows)} rows; {len(latest)} terminal in-force polities; {len(historical)} terminal years >=1990; {len(current)} in {REFERENCE_YEAR}.")
        print(f"EU peers: {len(eu)}, excluding Hungary; weight {weight_sum(eu)}. Constitutional-text coding, not institutional prevalence.")
        print(f"EU coding available: {result['eu_coding_available']}; imputed: {result['eu_coding_imputed']}")
        for record in records:
            verdict = "PASS" if record["pass"] else "FAIL"
            print(f"{verdict} {record['claim']}: {Decimal(record['derived_percent']):.4f}% ({record['numerator_n']}/{record['denominator_n']}; weighted {record['numerator_weight']}/{record['denominator_weight']}; {record['pool']}), rounds to {record['expected_rounded_percent']}%.")
            print(f"     codes: {record['code_distribution']}")
            if record["conditional_eligibility"]:
                print(f"     eligibility: {record['conditional_eligibility']} (whole-pool and conditional rates must not be confused)")
        print("No chronology-based survival counts or post-2023 legal changes are verified by this script.")
    return 0 if all(record["pass"] for record in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Reproduce the 1 January 2026 Fundamental Law comparison on the frozen 368 items."""
import csv
from collections import Counter
from pathlib import Path

from peer_alignment import agreement, build_items, load_rows, weighted_mean
from ranked_peers import load_weights


REVIEWS = Path(__file__).resolve().parents[1] / "research" / "reviews"
CODING = REVIEWS / "hungary-2026-01-01-coding.csv"
FROZEN_ITEMS = REVIEWS / "weighted-alignment-items-2026-11-22.csv"
SOURCE = "https://njt.jog.gov.hu/jogszabaly/2011-4301-02-00.23"
NONBINARY = {"other", "deferred", "unspecified", "unresolved"}


def january_profile(items):
    """Return comparable cell values for items from peer_alignment.build_items.

    Binary answers are integers (1/0), single-choice codes are strings and an
    unresolved answer is None. Variables outside the audited 227 are unscored.
    """
    with CODING.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    crosswalk = {row["variable"]: row for row in rows}
    if len(crosswalk) != len(rows):
        raise ValueError("Duplicate January coding variable")
    result = {}
    for item, kind, var, _ in items:
        row = crosswalk.get(var)
        if row is None:
            result[item] = None
            continue
        if row["kind"] != kind:
            raise ValueError(f"Inconsistent question type for {var}")
        answer = row["answer"]
        if kind == "yn":
            if answer not in {"yes", "no"} | NONBINARY:
                raise ValueError(f"Invalid binary coding for {var}: {answer}")
            result[item] = {"yes": 1, "no": 0}.get(answer)
        elif kind == "single":
            result[item] = answer if answer.isdecimal() else None
        else:
            if answer in NONBINARY:
                result[item] = None
            else:
                codes = set() if answer == "none" else set(answer.split())
                if any(not code.isdecimal() for code in codes):
                    raise ValueError(f"Invalid checkbox coding for {var}: {answer}")
                result[item] = int(item.rsplit("_", 1)[1] in codes)
    return result


def main():
    ranked = load_weights()
    names = {p["name"] for p in ranked}
    header, rows = load_rows(names | {"Hungary"})
    with FROZEN_ITEMS.open(encoding="utf-8", newline="") as handle:
        frozen = list(csv.DictReader(handle))
    # Use the published draft choices for this release even if the live draft
    # subsequently changes. Both runs use the shared peer decoder.
    groups = {}
    for row in frozen:
        groups.setdefault(row["variable"], []).append(row)
    coding = []
    for variable, group in groups.items():
        first = group[0]
        kind = first["kind"]
        if kind == "yn":
            value = {"1": "1", "0": "2"}[first["draft"]]
        elif kind == "multi":
            value = " ".join(r["item"].rsplit("_", 1)[1] for r in group if r["draft"] == "1")
        else:
            value = first["draft"]
        coding.append({"variable": variable, "kind": kind, "value": value})

    items, draft, modern = build_items(coding, header, rows)
    _, _, legacy = build_items(coding, header, rows, harmonized=False)
    ids = [r["item"] for r in frozen]
    if len(ids) != 368 or len(set(ids)) != 368 or set(ids) != draft.keys():
        raise ValueError("November 22 question list changed")
    if any(str(draft[r["item"]]) != r["draft"] for r in frozen):
        raise ValueError("November 22 answer did not round-trip")
    january = january_profile(items)

    def show(label, profile, peers, table, eligible):
        scores, coverage, matches = [], [], []
        for peer in peers:
            answers = table[peer["name"]]
            score, n = agreement(profile, answers, eligible)
            scores.append(score)
            coverage.append(n)
            matches.append(sum(profile[i] is not None and profile[i] == answers[i] for i in eligible))
        mean = weighted_mean(scores, [p["weight"] for p in peers])
        print(f"{label}: {mean:.4%}; {sum(matches)}/{sum(coverage)} unweighted cells; pair n={min(coverage)}–{max(coverage)}")

    print(f"Published list: {len(items)} items; {len(set(i[2] for i in items))} variables")
    print("Historical CCP row: " + ", ".join(f"{k}={rows['Hungary'][k]}" for k in
          ["year", "evntyear", "coding_available", "coding_imputed", "imputed_evntyear", "imputed_evntid"]))
    show("Published historical coding and original decoder", legacy["Hungary"], ranked, legacy, ids)
    show("Published draft and original decoder", draft, ranked, legacy, ids)
    hu = modern["Hungary"]
    common = [i for i in ids if hu[i] is not None and january[i] is not None and draft[i] is not None]
    for title, pool in (("ranked", ranked), ("EU", [p for p in ranked if p["status"] == "EU"])):
        for name, profile in (("adoption coding", hu), ("January", january), ("draft", draft)):
            show(f"{title} harmonised all / {name}", profile, pool, modern, ids)
            show(f"{title} harmonised common / {name}", profile, pool, modern, common)
    changes = Counter("same" if hu[i] == january[i] else "newly scored" if hu[i] is None else
                      "now unscored" if january[i] is None else "different" for i in ids)
    print(f"Historical nonmissing {sum(x is not None for x in hu.values())}; January nonmissing {sum(x is not None for x in january.values())}; common {len(common)}")
    print("Items:", dict(changes))
    print("Historic -> January, both scored:", " ".join(i for i in ids if i in common and hu[i] != january[i]))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Two-way alignment of the draft with the ranked peers on the CCP questionnaire.

The draft is coded by hand on the same questions the Comparative Constitutions
Project asked of every constitution (`research/reviews/draft-ccp-coding-2026-11.csv`,
one row per variable with the article that carries the answer). This script
compares that coding with the 2023 CCP rows of the ranked countries, cell by cell,
so that "a peer has it and the draft does not" counts exactly as much as the
reverse. Two benchmarks come from the same data: how far each peer agrees with
the other peers, and how far the 2011 Fundamental Law does.

What this measures: presence or absence of a feature as CCP defines it. It does
not measure wording, strength or practice, and the peer rows carry CCP's own
coding choices (many are carried forward from earlier years).

Usage
  peer_alignment.py                 compare all 50 published weights
  peer_alignment.py --pool eu       reproduce the EU-26 benchmark and its item universe
  peer_alignment.py --items eu      compare the full pool on the EU benchmark items
  peer_alignment.py --csv PATH      also write one row per compared item
  peer_alignment.py --countries-csv PATH  write the country comparisons and denominators
  peer_alignment.py --lists         print both difference lists in full
"""
import argparse
import csv
import math
import re
import statistics
from pathlib import Path

from ranked_peers import load_weights

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/characteristics/ccpcnc_v5.csv"
CODING = ROOT / "research/reviews/draft-ccp-coding-2026-11.csv"
YEAR = "2023"
NOT_ASKED = {"", "97", "99"}          # unable to determine, not applicable
SPECIAL = {"90", "96", "97", "98", "99"}
# The draft's binary answers express whether a feature is present. Several CCP
# questions distinguish types of presence. The v5 codebook supplies these keys.
YES_NO = {"1": 1, "2": 0}
BINARY_OPTIONS = {
    **dict.fromkeys(("forinves", "lhelsys", "judretir", "resenex"), {"1": 1, "2": 1, "3": 1, "4": 0}),
    "atgen": {"1": 1, "2": 1, "3": 1, "4": 1, "5": 1, "6": 0},
    **dict.fromkeys(("strike", "marriage", "censor", "achighed"), {"1": 1, "2": 1, "3": 0}),
    "hosimm": {"1": 1, "2": 1, "3": 0, "98": 0},  # Does the text grant immunity?
    # These ten questions use 98 for an unspecified provision and have no
    # separate "no" category. Elsewhere 98 is rarely interchangeable with no.
    **dict.fromkeys(("hosstaff", "legsupr", "override", "pubmin", "quorum", "judprec",
                     "judfin", "partrght", "presinoc", "binding"), {"1": 1, "98": 0}),
}


def binary_answer(variable, code, harmonized=True):
    mapping = BINARY_OPTIONS.get(variable, YES_NO) if harmonized else YES_NO
    return mapping.get(code)
# CCP questionnaire order, cut into the blocks a reader would recognise
BLOCKS = [
    ("General and amendment", "tranprov", "amndapct"),
    ("Executive", "execindp", "agap"),
    ("Emergency", "em", "emother"),
    ("Legislature", "legisl", "commit"),
    ("Courts and review", "levjud", "judretir"),
    ("Territory, parties, elections", "fedunit", "census"),
    ("Independent bodies, international law", "ombuds", "treatst"),
    ("Duties and criminal procedure", "provwork", "debtors"),
    ("Citizenship and rights", "bankrupt", "achighed"),
]


def load_rows(names):
    csv.field_size_limit(10 ** 9)
    if not DATA.exists():
        raise SystemExit("Needs data/characteristics/ccpcnc_v5.csv (not redistributable).")
    rows = {}
    with DATA.open(encoding="utf-8", errors="replace", newline="") as handle:
        reader = csv.reader(handle)
        header = [column.lower() for column in next(reader)]
        country, year, in_force = (header.index(key) for key in ("country", "year", "c_inforce"))
        for raw in reader:
            if raw[year].split(".")[0] == YEAR and raw[in_force].split(".")[0] == "1" and raw[country] in names:
                if raw[country] in rows:
                    raise ValueError(f"Multiple in-force CCP observations for {raw[country]} in {YEAR}")
                rows[raw[country]] = {key: value.split(".")[0] for key, value in zip(header, raw)}
    for name in names - rows.keys():
        rows[name] = {}  # retain an explicitly unscorable country in the coverage ledger
    return header, rows


def load_coding():
    with CODING.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def build_items(coding, header, rows, item_countries=None, harmonized=True):
    """Return (items, draft, table): item ids, the draft's answers, each country's answers."""
    items, draft, table = [], {}, {name: {} for name in rows}
    selection = rows.keys() if item_countries is None else item_countries
    for entry in coding:
        var, kind, value = entry["variable"], entry["kind"], entry["value"].strip()
        if kind == "yn":
            # Score the shared binary questionnaire only where the draft gives
            # a binary answer. CCP codes sociocultural autonomy as 96 (other).
            if var not in header or value not in {"1", "2"}:
                continue
            items.append((var, kind, var, entry))
            draft[var] = 1 if value == "1" else 0
            for name, row in rows.items():
                table[name][var] = binary_answer(var, row.get(var, ""), harmonized)
        elif kind == "single":
            if var not in header:
                continue
            items.append((var, kind, var, entry))
            draft[var] = value
            for name, row in rows.items():
                answer = row.get(var, "")
                table[name][var] = None if answer in NOT_ASKED else answer
        elif kind == "multi":
            mine = set(value.split())
            columns = sorted((c for c in header if re.fullmatch(re.escape(var) + r"_\d+", c)),
                             key=lambda c: int(c.rsplit("_", 1)[1]))
            options = [c for c in columns if c.rsplit("_", 1)[1] not in SPECIAL]
            skipped = {name for name, row in rows.items()
                       if row.get(var + "_99") == "1" or row.get(var + "_97") == "1"}
            for column in options:
                code = column.rsplit("_", 1)[1]
                answers = {name: None if name in skipped else {"0": 0, "1": 1}.get(row.get(column))
                           for name, row in rows.items()}
                if code not in mine and not any(answers[name] == 1 for name in selection):
                    continue                      # nobody has it: carries no information
                items.append((column, kind, var, entry))
                draft[column] = 1 if code in mine else 0
                # In the wide file an inapplicable question can put 99 in
                # every option cell. Only literal 0 and 1 are observations.
                for name, answer in answers.items():
                    table[name][column] = answer
    return items, draft, table


def agreement(first, second, ids):
    same = total = 0
    for item in ids:
        a, b = first.get(item), second.get(item)
        if a is None or b is None:
            continue
        total += 1
        same += a == b
    return (same / total if total else float("nan")), total


def weighted_mean(values, weights):
    pairs = [(v, w) for v, w in zip(values, weights) if not math.isnan(v)]
    if not pairs:
        return float("nan")
    return sum(v * w for v, w in pairs) / sum(w for _, w in pairs)


def majority(table, peers, item, kind):
    """(share of weighted peers with the feature or the modal value, modal value, n answering)."""
    answers = [(table[p["name"]].get(item), p["weight"]) for p in peers]
    answers = [(a, w) for a, w in answers if a is not None]
    total = sum(w for _, w in answers)
    if not total:
        return None, None, 0
    if kind == "single":
        tally = {}
        for a, w in answers:
            tally[a] = tally.get(a, 0) + w
        mode = max(tally, key=tally.get)
        return tally[mode] / total, mode, len(answers)
    share = sum(w for a, w in answers if a == 1) / total
    return share, (1 if share >= 0.5 else 0), len(answers)


def write_country_csv(path, peers, rows, table, draft, hungary, ids, peer_typicality):
    probes = peers + [{"name": "Singapore", "code": "SG", "rank": "", "weight": "", "status": "unranked"}]
    countries = []
    for p in probes:
        name = p["name"]
        row = table[name]
        shared = [i for i in ids if row.get(i) is not None and hungary.get(i) is not None]
        share, answered = agreement(draft, row, ids)
        matches = sum(draft[i] == row.get(i) for i in ids if row.get(i) is not None)
        countries.append({
            "rank": p["rank"], "code": p["code"], "country": name, "group": p["status"],
            "consultation_weight": p["weight"], "cowcode": rows[name].get("cowcode", ""),
            "coding_available": rows[name].get("coding_available", ""), "coding_imputed": rows[name].get("coding_imputed", ""),
            "items": len(ids), "draft_matches": matches, "draft_observed": answered, "draft_missing": len(ids) - answered,
            "draft_agreement": round(share, 6) if answered else "",
            "common_with_hu_observed": len(shared), "common_draft_matches": sum(draft[i] == row[i] for i in shared),
            "common_hu_matches": sum(hungary[i] == row[i] for i in shared),
            "peer_with_others": round(peer_typicality[p["code"]], 6) if p["code"] in peer_typicality and answered else "",
        })
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=countries[0])
        writer.writeheader()
        writer.writerows(countries)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", help="write one row per compared item to this path")
    parser.add_argument("--countries-csv", help="write country agreement, coverage and weight to this path")
    parser.add_argument("--pool", choices=("ranked", "eu"), default="ranked", help="pool of weighted peers (default: ranked)")
    parser.add_argument("--items", choices=("pool", "eu"), default="pool",
                        help="admit checkbox options seen in this pool or in the historic EU benchmark")
    parser.add_argument("--lists", action="store_true", help="print both difference lists in full")
    parser.add_argument("--legacy-v1", action="store_true", help="use the binary coding conventions of the dated November 22 review")
    args = parser.parse_args()

    ranked = load_weights()
    eu = [p for p in ranked if p["status"] == "EU"]
    peers = eu if args.pool == "eu" else ranked
    group = "26 EU peers" if args.pool == "eu" else "50 ranked peers"
    min_answers = math.ceil(len(peers) / 2)
    # The unranked Singapore comparison gets no influence on item admission or weights.
    header, rows = load_rows({p["name"] for p in peers} | {"Hungary", "Singapore"})
    position = {column: index for index, column in enumerate(header)}
    item_peers = eu if args.items == "eu" else peers
    item_countries = {p["name"] for p in item_peers} | {"Hungary"}
    items, draft, table = build_items(load_coding(), header, rows, item_countries, harmonized=not args.legacy_v1)
    ids = [item for item, _, _, _ in items]
    top = [p for p in peers if p["rank"] <= 10]
    hungary = table["Hungary"]

    def with_peers(profile, subset, skip=None):
        chosen = [p for p in subset if p["name"] != skip]
        return weighted_mean([agreement(profile, table[p["name"]], ids)[0] for p in chosen],
                             [p["weight"] for p in chosen])

    peer_typicality = {p["code"]: with_peers(table[p["name"]], peers, skip=p["name"]) for p in peers}
    ordered = sorted(x for x in peer_typicality.values() if math.isfinite(x))
    draft_all, hu_all = with_peers(draft, peers), with_peers(hungary, peers)
    print("Items compared: {} (from {} coded variables); peers: {}; CCP year {}".format(
        len(ids), len({v for _, _, v, _ in items}), len(peers), YEAR))
    print(f"\nWeighted mean agreement with the {group}")
    print("  draft                     {:.1%}   (top-10 peers: {:.1%})".format(draft_all, with_peers(draft, top)))
    print("  2011 Fundamental Law      {:.1%}   (top-10 peers: {:.1%})".format(hu_all, with_peers(hungary, top)))
    print("  a peer with the other {}  median {:.1%}, range {:.1%} to {:.1%}".format(
        len(peers) - 1, statistics.median(ordered), ordered[0], ordered[-1]))
    print("  peers that are less typical of the group than the draft: {} of {}".format(
        sum(1 for v in ordered if v < draft_all), len(ordered)))

    # agreement with the weighted majority answer
    profile = {}
    for item, kind, _, _ in items:
        share, mode, n = majority(table, peers, item, kind)
        profile[item] = mode if n else None

    def with_majority(candidate, skip=None):
        if skip is None:
            return agreement(candidate, profile, ids)[0]
        others = [p for p in peers if p["name"] != skip]
        own = {item: majority(table, others, item, kind)[1] for item, kind, _, _ in items}
        return agreement(candidate, own, ids)[0]

    peer_majority = sorted(x for p in peers if math.isfinite(x := with_majority(table[p["name"]], skip=p["name"])))
    print("\nShare of items on which the weighted majority answer is also the answer of")
    print("  draft                     {:.1%}".format(with_majority(draft)))
    print("  2011 Fundamental Law      {:.1%}".format(with_majority(hungary)))
    print("  a peer (against the rest) median {:.1%}, range {:.1%} to {:.1%}".format(
        statistics.median(peer_majority), peer_majority[0], peer_majority[-1]))

    differ = [(item, draft[item], profile[item]) for item, kind, _, _ in items
              if kind != "single" and profile[item] is not None and draft[item] != profile[item]]
    print("  where the draft departs from the majority: it has what most lack on {}, lacks what most have on {}".format(
        sum(1 for _, mine, _ in differ if mine == 1), sum(1 for _, mine, _ in differ if mine == 0)))

    print("\nBy block (items; draft; 2011 text; median peer with the others)")
    def place(name):
        return position.get(name, position.get(name + "_1", -1))

    for label, first, last in BLOCKS:
        low, high = place(first), place(last)
        block = [item for item, _, var, _ in items if low <= place(var) <= high]
        if not block:
            continue
        def block_score(candidate, skip=None):
            chosen = [q for q in peers if q["name"] != skip]
            return weighted_mean([agreement(candidate, table[q["name"]], block)[0] for q in chosen],
                                 [q["weight"] for q in chosen])
        peer_scores = [block_score(table[q["name"]], skip=q["name"]) for q in peers]
        own = statistics.median(score for score in peer_scores if not math.isnan(score))
        print("  {:38} {:>3}  {:.1%}  {:.1%}  {:.1%}".format(label, len(block), block_score(draft), block_score(hungary), own))

    print("\nPeer by peer (rank, weight, draft, 2011 text, the peer with the other peers, items)")
    for p in peers:
        share, n = agreement(draft, table[p["name"]], ids)
        print("  {:>2} {} {:.3f}  {:.1%}  {:.1%}  {:.1%}  n={}".format(
            p["rank"], p["code"], p["weight"], share, agreement(hungary, table[p["name"]], ids)[0],
            peer_typicality[p["code"]], n))

    print("\nAdditional comparisons on the same item list")
    subsets = [("EU peers", eu), ("directly coded peers", [p for p in peers if rows[p["name"]].get("coding_imputed") == "0" and rows[p["name"]].get("coding_available") == "1"])]
    if args.pool == "ranked":
        subsets.append(("ranked peers outside EU", [p for p in peers if p["status"] != "EU"]))
    for label, subset in subsets:
        print("  {} ({}): draft {:.1%}, 2011 text {:.1%}".format(
            label, len(subset), with_peers(draft, subset), with_peers(hungary, subset)))
    sg_agree, sg_count = agreement(draft, table["Singapore"], ids)
    print("  Singapore (unweighted): draft {:.1%}, {} observed items".format(sg_agree, sg_count))
    if args.countries_csv:
        write_country_csv(args.countries_csv, peers, rows, table, draft, hungary, ids, peer_typicality)

    missing, extra, records = [], [], []
    for item, kind, var, entry in items:
        share, mode, n = majority(table, peers, item, kind)
        if not n:
            continue
        top_share, _, top_n = majority(table, top, item, kind)
        mine = draft[item]
        if kind == "single":
            differs = mine != mode
            record = (item, kind, "{:.0%} answer {}".format(share, mode), "draft {}".format(mine))
            if differs and share >= 0.5 and n >= min_answers and mode != "98":
                missing.append((share, item, n, top_share, top_n, hungary.get(item), entry, "peers {} / draft {}".format(mode, mine)))
        else:
            if mine == 0 and n >= min_answers and (share >= 0.5 or (top_share or 0) >= 0.6):
                missing.append((share, item, n, top_share, top_n, hungary.get(item), entry, ""))
            if mine == 1 and n >= min_answers and share <= 0.25:
                extra.append((share, item, n, top_share, top_n, hungary.get(item), entry, ""))
        records.append({"item": item, "kind": kind, "variable": var, "peers_answering": n,
                        "weighted_share": round(share, 3), "majority_answer": mode,
                        "top10_share": "" if top_share is None else round(top_share, 3),
                        "draft": mine, "fundamental_law_2011": "" if hungary.get(item) is None else hungary.get(item),
                        "article": entry["article"], "note": entry["note"]})
    print("\nDifferences listed only where at least {} peers answer the question".format(min_answers))
    print("Most peers, or most of the top ten, have it and the draft does not: {} items".format(len(missing)))
    print("The draft has it and at most a quarter of the peers do: {} items".format(len(extra)))
    if args.lists:
        for title, rows_ in (("PEERS HAVE, DRAFT LACKS", sorted(missing, reverse=True, key=lambda r: r[0])),
                             ("DRAFT HAS, PEERS LACK", sorted(extra, key=lambda r: r[0]))):
            print("\n" + title)
            for share, item, n, top_share, top_n, hu, entry, extra_note in rows_:
                print("  {:>4.0%} of {:>2} | top-10 {} | HU2011={} | {} | {} {} {}".format(
                    share, n, "-" if top_share is None else "{:.0%}".format(top_share),
                    "-" if hu is None else hu, item, entry["article"], entry["note"], extra_note).rstrip())
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        print("\nWrote {} items to {}".format(len(records), args.csv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

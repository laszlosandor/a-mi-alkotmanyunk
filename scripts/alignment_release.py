#!/usr/bin/env python3
"""Publish aggregate constitutional comparisons and track the edition they describe.

generate requires the private CCP file. status, review-text and defer are offline.
After a wording change, inspect the new EN/HU texts against the entire coding
sheet (an unmapped feature may have appeared). When every response and citation
remains valid, use review-text --article N --note '...' --date YYYY-MM-DD.
If further review is needed, defer --note '...' --date YYYY-MM-DD explicitly
allows publication with a pending notice for the exact outstanding changes.
When answers change, edit the coding sheet, generate a new snapshot, then
record the review of the affected text. Dated research reports stay intact.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

from constitution_tools import EXPECTED_UNITS, ROOT, load_units, unit_key
from historical_baseline import CODING as JANUARY_CODING
from historical_baseline import SOURCE as JANUARY_SOURCE, january_profile
from peer_alignment import CODING, DATA, YEAR, agreement, build_items, load_coding, load_rows, weighted_mean
from ranked_peers import WEIGHTS, load_weights

RELEASE = ROOT / "site/public/data/alignment.json"
STATUS = ROOT / "site/public/data/alignment-status.json"
LEDGER = ROOT / "research/alignment-review.json"
LABELS = ROOT / "research/reviews/alignment-question-labels.tsv"
SOURCE_SHA256 = "11a3e203676edae97dbaa54d6d8008fb80fac95cd3149c59d587953013958ccf"

# UN M49 European states, including the Holy See, plus the six boundary cases
# and the separately coded Kosovo record listed in the November 27 methods note.
# Names are CCP lookup keys; clients localize the region codes for display.
EUROPE = {
    "AD": "Andorra", "AL": "Albania", "AM": "Armenia", "AT": "Austria",
    "AZ": "Azerbaijan", "BA": "Bosnia and Herzegovina", "BE": "Belgium",
    "BG": "Bulgaria", "BY": "Belarus", "CH": "Switzerland", "CY": "Cyprus",
    "CZ": "Czech Republic", "DE": "Germany", "DK": "Denmark", "EE": "Estonia",
    "ES": "Spain", "FI": "Finland", "FR": "France", "GB": "United Kingdom",
    "GE": "Georgia", "GR": "Greece", "HR": "Croatia", "HU": "Hungary",
    "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "KZ": "Kazakhstan",
    "LI": "Liechtenstein", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia",
    "MC": "Monaco", "MD": "Moldova", "ME": "Montenegro", "MK": "North Macedonia",
    "MT": "Malta", "NL": "Netherlands", "NO": "Norway", "PL": "Poland",
    "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "RU": "Russia",
    "SE": "Sweden", "SI": "Slovenia", "SK": "Slovak Republic", "SM": "San Marino",
    "TR": "Turkey", "UA": "Ukraine", "VA": "Holy See", "XK": "Kosovo",
}


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def file_digest(path):
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    content = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        return
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as tmp:
        tmp.write(content)
        os.chmod(tmp.name, 0o644)
    os.replace(tmp.name, path)


def input_hashes():
    try:
        ranking_digest = digest(load_weights())
    except ValueError:
        # A new or renamed country can arrive before its CCP crosswalk. Keep
        # the historical release visible and pending; generation needs a match.
        ranking_digest = "unresolved:" + file_digest(WEIGHTS)
    return {
        "draftCoding": file_digest(CODING),
        "januaryCoding": file_digest(JANUARY_CODING),
        "januaryRules": file_digest(ROOT / "scripts/historical_baseline.py"),
        "weights": ranking_digest,
        "labels": file_digest(LABELS),
        "scoring": file_digest(ROOT / "scripts/peer_alignment.py"),
        "releaseRules": file_digest(Path(__file__)),
        "source": SOURCE_SHA256,
    }


def text_hashes():
    # Ignore frontmatter and layout-only rewrapping. A newly introduced feature
    # may change a previously uncited answer, so monitor every article in both languages.
    en, hu = (load_units(ROOT / directory) for directory in ("articles", "translation"))
    return {key: digest([" ".join(units[key]["body"].split()) for units in (en, hu)])
            for key in sorted(EXPECTED_UNITS, key=unit_key)}


def article_links(citation):
    """Parse the editorial citation column only. Paragraph numbers and notes are not article links."""
    clean = re.sub(r"\([^()]*\)", "", citation).replace("–", "-").replace("—", "-")
    refs = set()
    for chunk in clean.split(","):
        chunk = chunk.strip().strip("-")
        if chunk in EXPECTED_UNITS:
            refs.add(chunk)
        elif re.fullmatch(r"\d+-\d+", chunk):
            first, last = map(int, chunk.split("-"))
            if first > last or first < 1 or last > 101:
                raise ValueError(f"Invalid article range: {citation}")
            refs.update(str(n) for n in range(first, last + 1))
        elif chunk not in {"", "Part"}:
            raise ValueError(f"Unrecognised article citation: {citation}")
    return refs


def article_results(coding, items, draft, table, peers, labels):
    result = {unit: {"questions": [], "omitted": 0} for unit in sorted(EXPECTED_UNITS, key=unit_key)}
    scored = {item for item, _, _, _ in items}
    total_weight = sum(p["weight"] for p in peers)
    for entry in coding:
        refs = article_links(entry["article"])
        if not refs:
            continue
        var, kind = entry["variable"], entry["kind"]
        # Joint attribution gives an answer for a combination of provisions;
        # several checkboxes from one question could count the same rule repeatedly.
        for unit in refs:
            result[unit]["omitted"] += 1
        if len(refs) != 1 or var not in scored or kind not in {"yn", "single"}:
            continue
        label = labels.get((var, "*" if kind == "yn" else entry["value"]))
        if not label:
            continue
        respondents = [p for p in peers if table[p["name"]].get(var) is not None]
        respondent_weight = sum(p["weight"] for p in respondents)
        if len(respondents) * 2 < len(peers) or respondent_weight < total_weight / 2:
            continue
        matches = [p for p in respondents if table[p["name"]][var] == draft[var]]
        exact_share = sum(p["weight"] for p in matches) / respondent_weight
        own_yes = draft[var] == 1
        question = {
            "id": var, "labelHu": label["labelHu"], "labelEn": label["labelEn"],
            "answerHu": ("Igen" if own_yes else "Nem") if kind == "yn" else label["answerHu"],
            "answerEn": ("Yes" if own_yes else "No") if kind == "yn" else label["answerEn"],
            "agreement": round(exact_share, 8), "matching": len(matches), "observed": len(respondents),
        }
        unit = refs.pop()
        result[unit]["questions"].append(question)
        result[unit]["omitted"] -= 1
    return result


def mean_with_peers(profile, peers, table, ids):
    values = [agreement(profile, table[p["name"]], ids)[0] for p in peers]
    return weighted_mean(values, [p["weight"] for p in peers])


def fraction(value):
    return round(value, 8) if math.isfinite(value) else None


def european_results(draft, table, rows):
    countries = []
    for code, name in EUROPE.items():
        row = rows[name]
        result = {
            "code": code, "status": "no-record", "matches": None, "observed": None,
            "missing": None, "agreement": None, "codedYear": None, "eventYear": None, "imputed": None,
        }
        if code == "HU":
            result["status"] = "origin"
        elif row:
            imputed = row["coding_imputed"] == "1"
            direct = row["coding_available"] == "1"
            event_year = int(row["evntyear"])
            coded_year = int(row["imputed_evntyear"]) if imputed else (event_year if direct else None)
            rate, observed = agreement(draft, table[name], draft)
            if observed and coded_year is None:
                raise ValueError(f"{name} has comparable answers but no CCP source event for its coding")
            result.update(status="scored" if observed else "no-comparable",
                          matches=sum(table[name].get(i) == draft[i] for i in draft) if observed else None,
                          observed=observed, missing=len(draft) - observed, agreement=fraction(rate),
                          eventYear=event_year, codedYear=coded_year, imputed=imputed)
        countries.append(result)
    return {"ccpYear": int(YEAR), "items": len(draft), "countries": countries}


def calculate(edition):
    if not DATA.exists() or file_digest(DATA) != SOURCE_SHA256:
        raise ValueError(f"Install the pinned CCP Characteristics v5 CSV at {DATA}; expected SHA-256 {SOURCE_SHA256}")
    peers = load_weights()
    selected = {p["name"] for p in peers} | {"Hungary"}
    # European records add rows to score. Only the ranked peers, the Hungarian
    # baseline and the draft can admit questionnaire options into the release.
    header, rows = load_rows(selected | {"Singapore"} | set(EUROPE.values()))
    coding = load_coding()
    items, draft, table = build_items(coding, header, rows, selected)
    ids = list(draft)
    profiles = {"draft": draft, "adoption": table["Hungary"], "january": january_profile(items)}
    common = [i for i in ids if all(profile.get(i) is not None for profile in profiles.values())]
    january_pair = [i for i in ids if draft.get(i) is not None and profiles["january"].get(i) is not None]
    countries = []
    for peer in peers + [{"rank": None, "code": "SG", "name": "Singapore", "weight": None}]:
        name = peer["name"]
        rate, observed = agreement(draft, table[name], ids)
        matches = sum(table[name].get(i) == draft[i] for i in ids)
        typicality = None
        if peer["rank"] is not None:
            typicality = fraction(mean_with_peers(table[name], [p for p in peers if p["name"] != name], table, ids))
        observed_common = [i for i in common if table[name].get(i) is not None]
        comparison = {label + "Matches": sum(profile[i] == table[name][i] for i in observed_common)
                      for label, profile in profiles.items()}
        observed_pair = [i for i in january_pair if table[name].get(i) is not None]
        countries.append({
            "code": peer["code"], "name": name, "rank": peer["rank"], "weight": peer["weight"],
            "matches": matches, "observed": observed, "missing": len(ids) - observed,
            "agreement": fraction(rate), "peerAgreement": typicality,
            "imputed": {"0": False, "1": True}.get(rows[name].get("coding_imputed")),
            "commonComparison": {"observed": len(observed_common), **comparison},
            "januaryPair": {
                "observed": len(observed_pair),
                "draftMatches": sum(draft[i] == table[name][i] for i in observed_pair),
                "januaryMatches": sum(profiles["january"][i] == table[name][i] for i in observed_pair),
            },
        })
    with LABELS.open(encoding="utf-8", newline="") as handle:
        labels = {(r["variable"], r["code"]): r for r in csv.DictReader(handle, delimiter="\t")}
    articles = article_results(coding, items, draft, table, peers, labels)
    eu = [p for p in peers if p["status"] == "EU"]
    common_rates = {label + "Agreement": fraction(mean_with_peers(profile, peers, table, common))
                    for label, profile in profiles.items()}
    return {
        "schemaVersion": 1, "releaseDate": edition, "ccpYear": int(YEAR),
        "source": {"project": "Comparative Constitutions Project", "dataset": "Characteristics of National Constitutions v5",
                   "url": "https://comparativeconstitutionsproject.org/download-data/", "sha256": SOURCE_SHA256},
        "summary": {
            "peers": len(peers), "items": len(ids), "questions": len({var for _, _, var, _ in items}),
            "agreement": fraction(mean_with_peers(draft, peers, table, ids)),
            "euAgreementSameItems": fraction(mean_with_peers(draft, eu, table, ids)),
            "fundamentalLawAgreement": fraction(mean_with_peers(table["Hungary"], peers, table, ids)),
            "januaryAgreement": fraction(mean_with_peers(profiles["january"], peers, table, ids)),
            "januaryEdition": "2026-01-01", "januarySource": JANUARY_SOURCE,
            "commonComparison": {
                "items": len(common),
                "observed": sum(c["commonComparison"]["observed"] for c in countries if c["rank"] is not None),
                **common_rates,
            },
            "januaryPair": {
                "items": len(january_pair),
                "observed": sum(c["januaryPair"]["observed"] for c in countries if c["rank"] is not None),
                "draftAgreement": fraction(mean_with_peers(draft, peers, table, january_pair)),
                "januaryAgreement": fraction(mean_with_peers(profiles["january"], peers, table, january_pair)),
            },
            "imputed": sum(row["imputed"] is True for row in countries if row["rank"] is not None),
            "articleQuestionsShown": sum(len(detail["questions"]) for detail in articles.values()),
            "unitsWithQuestions": sum(bool(detail["questions"]) for detail in articles.values()),
        },
        "countries": countries, "articles": articles, "europe": european_results(draft, table, rows),
    }


def freshness(ledger, inputs, texts):
    changed = [unit for unit in sorted(EXPECTED_UNITS, key=unit_key) if ledger["texts"].get(unit) != texts[unit]]
    input_changes = sorted(k for k in ledger["inputs"].keys() | inputs.keys()
                           if ledger["inputs"].get(k) != inputs.get(k))
    pending = {"inputs": {key: inputs.get(key) for key in input_changes}, "texts": {key: texts[key] for key in changed}}
    return {"current": not (changed or input_changes), "changedArticles": changed,
            "inputsChanged": bool(input_changes), "changedInputs": input_changes}, digest(pending)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    generate = sub.add_parser("generate", help="recalculate aggregate results using the pinned private data")
    generate.add_argument("--date", required=True, type=date.fromisoformat)
    generate.add_argument("--initialize-reviewed-text", action="store_true",
                          help="first import only: establish the previously coded text baseline")
    check = sub.add_parser("status", help="publish freshness information from public inputs only")
    check.add_argument("--guard", action="store_true", help="reject an unacknowledged pending review")
    check.add_argument("--strict", action="store_true", help="require the numbers to be current")
    review = sub.add_parser("review-text", help="after review, record that wording leaves the coding and citations valid")
    review.add_argument("--article", nargs="+", required=True)
    defer = sub.add_parser("defer", help="mark this exact change as pending and allow its text to publish")
    for cmd in (review, defer):
        cmd.add_argument("--note", required=True)
        cmd.add_argument("--date", required=True, type=date.fromisoformat)
    sub.add_parser("verify", help="recalculate and compare the whole public snapshot with the private source")
    args = parser.parse_args()
    inputs, texts = input_hashes(), text_hashes()
    if args.command == "generate":
        if LEDGER.exists():
            if args.initialize_reviewed_text:
                raise ValueError("A release exists. Use review-text for changed constitutional wording.")
            ledger = read_json(LEDGER)
        elif args.initialize_reviewed_text:
            ledger = {"schemaVersion": 1, "baseline": {"date": str(args.date),
                      "note": "Import of the project's existing draft coding and corresponding EN/HU texts."},
                      "texts": texts, "textReviews": []}
        else:
            raise ValueError("First generation requires --initialize-reviewed-text after establishing the coded baseline.")
        result = calculate(str(args.date))
        write_json(RELEASE, result)
        ledger.update(inputs=inputs, releaseDigest=digest(result))
        write_json(LEDGER, ledger)
    else:
        ledger = read_json(LEDGER)
        if ledger["releaseDigest"] != digest(read_json(RELEASE)):
            raise ValueError("Public alignment snapshot differs from the recorded release; regenerate from the pinned dataset.")
    status, token = freshness(ledger, inputs, texts)
    if args.command == "verify":
        current = read_json(RELEASE)
        if calculate(current["releaseDate"]) != current:
            raise ValueError("Published alignment differs from a fresh run on the local CCP file.")
    if args.command in {"review-text", "defer"}:
        note = args.note.strip()
        if not note:
            raise ValueError("Supply a note describing the review or the reason it is pending.")
        if args.command == "defer":
            if status["current"]:
                raise ValueError("The snapshot is already current.")
            ledger["deferred"] = {"fingerprint": token, "date": str(args.date), "note": note}
        else:
            if status["inputsChanged"]:
                raise ValueError("Scoring inputs changed. Regenerate from the private dataset or record a deferral.")
            units = set(args.article)
            if units - set(status["changedArticles"]):
                raise ValueError("Only changed article keys may be acknowledged: " + ", ".join(status["changedArticles"]))
            for key in units:
                ledger["texts"][key] = texts[key]
            ledger["textReviews"].append({"date": str(args.date), "articles": sorted(units, key=unit_key), "note": note})
        write_json(LEDGER, ledger)
        status, token = freshness(ledger, inputs, texts)
    write_json(STATUS, status)
    if args.command in {"generate", "status"}:
        from europe_map import export_maps
        export_maps(RELEASE, STATUS)
    if status["current"]:
        print("Public alignment is current for the tracked coding, weights, rules and draft text.")
    else:
        print("Alignment review pending. Changed articles: {}. Changed inputs: {}.".format(
            ", ".join(status["changedArticles"]) or "none", ", ".join(status["changedInputs"]) or "none"))
        if args.command == "status" and (args.strict or (args.guard and ledger.get("deferred", {}).get("fingerprint") != token)):
            raise ValueError("Review unchanged coding with review-text, regenerate changed data, or explicitly mark this change with defer.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))

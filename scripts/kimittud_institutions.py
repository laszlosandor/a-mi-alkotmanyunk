#!/usr/bin/env python3
"""Classify KiMitTud's public directory profiles by their relevance to the draft.

Read saved public HTML pages. The optional named CSV is a local adaptation of
Átlátszó's directory (CC BY-NC-SA 4.0), not part of the repository's research
licence. No profile pages, contact details or request correspondence are read.
"""
import argparse
import csv
import hashlib
import html
import re
from collections import Counter
from pathlib import Path


# A family describes an editorial disposition, never a finding of legal status.
# Each row also retains the rule/evidence and every institutional tag.
FAMILIES = {
    "national institutions": ("existing", "37–46, 47–52, 60–64, 66–70, 76, 80, 82–84"),
    "independent data supervision": ("existing", "12(3), 85"),
    "judiciary": ("existing", "60–63"),
    "prosecution": ("existing", "64"),
    "bar self-government": ("existing", "65"),
    "nationality self-government": ("existing", "5(5)"),
    "territorial self-government": ("existing", "71–74"),
    "government ministries": ("existing", "53–59"),
    "party or parliamentary group": ("existing", "16, 37–41"),
    "learned academy": ("possible", "25(5)–(6)"),
    "research institution": ("possible", "25(5)–(6)"),
    "higher education": ("possible", "25"),
    "delegated professional governance": ("possible", "19–20, 23, 59, 65"),
    "public-task foundation or trustee": ("possible", "14(5), 25, 79, 83"),
    "sports governance": ("possible", "14(5), 16, 19–20, 23, 79"),
    "public-service media": ("ordinary", "14(2)–(5), 79"),
    "public administration or regulator": ("ordinary", "12, 19–20, 23, 58–59, 86"),
    "law enforcement": ("ordinary", "9–11, 20–21, 46, 58–59"),
    "schools and education services": ("ordinary", "25, 73"),
    "culture and collections": ("ordinary", "25(5)–(6), 73"),
    "health and social services": ("ordinary", "26, 28, 30–31, 73"),
    "utility or service provider": ("ordinary", "14(5), 19, 73, 79, 83"),
    "public company or asset manager (tag)": ("ordinary", "14(5), 19, 79, 83"),
    "central-bank foundation group": ("ordinary", "14(5), 79, 82–83"),
    "public foundation (directory designation)": ("ordinary", "14(5), 79, 83"),
    "environment and public land": ("ordinary", "32, 59, 79"),
    "standardisation body": ("ordinary", "19, 23, 59"),
    "other listing, mandate unverified": ("unresolved", "—"),
    "civil association or foundation": ("private/conditional", "14(5), 16, 79"),
    "religious community": ("private/conditional", "13–14, 16"),
    "trade union": ("private/conditional", "16, 27(3)"),
    "business, ownership unverified": ("unresolved", "14(5), 19, 79"),
    "sports listing, mandate unverified": ("unresolved", "14(5), 16, 19, 79"),
    "individual or test listing": ("unresolved", "—"),
    "insufficient identifying evidence": ("unresolved", "—"),
}

# Exceptions use stable directory keys. Recognition of a function does not
# constitutionalise the named institution, an auxiliary office, or a former name.
NAMED = {
    "national institutions": {
        "ab": "66–70", "allami_szamvevoszek": "83", "ajbh": "84", "mnb": "82",
        "koltsegvetesi_tanacs": "80(3)", "kria": "61", "obt": "63",
        "fenntarthato_fejlodes_bizottsag": "41, 46", "orszaggyules_gazdasagi_bizottsag": "41, 46",
        "igazsagugyi_es_alkotmanyugyi_bizottsag": "41, 46", "orszaggyules": "37–46", "keh": "47–52", "nemzeti_valasztasi_iroda": "76",
    },
    "standardisation body": {"mszt": "19, 23, 59"},
    "religious community": {"hit_gyulekezete": "13–14, 16"},
    "independent data supervision": {"naih": "12(3), 85"},
    "learned academy": {"mta": "25(5)–(6)", "mma": "25(5)–(6)"},
    "higher education": {"szpa": "25"},
    "research institution": {"hun_ren_kozpont": "25(5)–(6)"},
    "party or parliamentary group": dict.fromkeys(
        "dk jobbik kdnp lmp mszp momentum tisza ketfarku_kutya_part osszefogas_part parbeszed_magyarorszagert".split(), "16"),
    "public-service media": dict.fromkeys(
        "kozszolgalati_kozalapitvany mtva".split(), "14(2)–(5), 79"),
    "sports governance": dict.fromkeys("mob mlsz magyar_kezilabda_szovetseg".split(), "14(5), 16, 19–20, 23, 79"),
    "public-task foundation or trustee": dict.fromkeys(
        "mcc moholy_nagy_muveszeti_egyetemert_alapitvany".split(), "14(5), 25, 79, 83"),
    "public administration or regulator": dict.fromkeys(
        "obh pszf gvh nmhh mediatanacs integritas_hatosag kozbeszerzesi_hatosag mekh".split(), "14(5), 19–20, 23, 58–59, 86"),
    "civil association or foundation": dict.fromkeys("coka okotars_alapitvany".split(), "14(5), 16, 79"),
    "individual or test listing": dict.fromkeys("test tesztgazda farkas_florian cser_palkovics_andras_polgarmester".split(), "—"),
}

# Ordered priority resolves overlaps. A service provider may be a company;
# all tags remain available in the output for a different analysis.
RULES = [
    ("party or parliamentary group", r"országgyűlési képviselőcsoport|^fidesz.{0,5}magyar polgári szövetség$|\bpárt$", ""),
    ("bar self-government", r"ügyvédi kamara", ""),
    ("delegated professional governance", r"\bkamara\b|iparkamara|agrárkamara|mérnöki kamara", "kamara"),
    ("nationality self-government", r"(?:nemzetiségi|kisebbségi|roma|cigány|német|lengyel|román|ruszin|szlovák|szerb|görög|örmény|horvát|ukrán|bolgár|szlovén) önkormányzat", ""),
    ("central-bank foundation group", r"^pallas athéné", ""),
    ("public foundation (directory designation)", r"közalapítvány", "közalapítványok közalapítvány"),
    ("public-task foundation or trustee", r"egyetemért alapítvány", ""),
    ("civil association or foundation", r"alapítvány", ""),
    ("trade union", r"szakszervezet", ""),
    ("civil association or foundation", r"egyesület", ""),
    ("government ministries", r"minisztérium$", ""),
    ("judiciary", r"bíróság$|törvényszék$|ítélőtábla$", "bíróság"),
    ("prosecution", r"ügyészség$", "ügyészség"),
    ("utility or service provider", "", "közszolg"),
    ("public company or asset manager (tag)", "", "gazd"),
    ("business, ownership unverified", r"\b(?:[nz]?rt|kft|kht|bt)\b|korlátolt felelősségű társaság|részvénytársaság|betéti társaság|közhasznú társaság", ""),
    ("territorial self-government", r"önkormányzata?$|polgármesteri hivatal$|önkormányzati hivatal$|önkormányzat képviselő-testülete$", "önkormányzat"),
    ("environment and public land", r"nemzeti park igazgatóság", ""),
    ("law enforcement", r"rendészeti igazgatóság|önkormányzati rendészet|rendőrkapitányság|büntetés-végrehajtási|rendőr-főkapitányság", "rend"),
    ("higher education", r"\bfőiskola\b|egyetem\b|teológiai akadémia$", ""),
    ("schools and education services", r"iskola|gimnázium|óvoda|tankerület|kollégium", ""),
    ("research institution", r"kutatóintézet|kutató intézet|kutatóközpont", ""),
    ("religious community", r"egyházközség|egyházmegye|hitközség|püspökség|\begyház$", ""),
    ("public administration or regulator", r"hatóság|kormányhivatal|járási hivatal", "központi hatóság külképviselet"),
    ("culture and collections", r"múzeum|könyvtár|színház|levéltár|művelődési ház", "kultúra kult"),
    ("health and social services", r"kórház|egészség|rendelőintézet|szakrendelő", "egészségügy eüellátó eü szociális"),
    ("schools and education services", "", "oktatás"),
    ("civil association or foundation", r"szövetség", "alapítványok alapítvány"),
    ("sports listing, mandate unverified", "", "sport"),
    ("other listing, mandate unverified", "", "egyéb"),
]


def classify(key, name, tags):
    for family, keys in NAMED.items():
        if key in keys:
            return family, keys[key], "named profile"
    if "sport" in tags and "szövetség" in name.casefold():
        return "sports governance", FAMILIES["sports governance"][1], "sport tag and federation name"
    for family, pattern, tag_names in RULES:
        if pattern and re.search(pattern, name, re.IGNORECASE):
            return family, FAMILIES[family][1], "name pattern"
        overlap = tags.intersection(tag_names.split())
        if overlap:
            return family, FAMILIES[family][1], "directory tag: " + ", ".join(sorted(overlap))
    return "insufficient identifying evidence", "—", "no matching rule"


LISTING = re.compile(r'<div class="body_listing(?:\s+([^"]*))?">')
HEADER = re.compile(r'<div class="head body-listing__header">\s*<a href="(/body/[^"]+)">([^<]+)</a>')
SOURCE = "Átlátszó / KiMitTud, https://kimittud.hu/body, CC BY-NC-SA 4.0"


def read_directory(directory):
    paths = sorted(directory.glob("huc-kimittud-page-*.html"), key=lambda p: int(p.stem.split("-")[-1]))
    if not paths:
        raise ValueError("no saved pages matching huc-kimittud-page-N.html")
    rows, totals, seen = [], set(), set()
    fingerprint = hashlib.sha256()
    for page, path in enumerate(paths, start=1):
        document = path.read_text(encoding="utf-8")
        current = re.search(r'<em class="current"[^>]*>(\d+)</em>', document)
        total = re.search(r'(\d+) adatgazdát találtunk', document)
        if not current or int(current[1]) != page or not total:
            raise ValueError(f"missing or inconsistent page or count in {path}")
        totals.add(int(total[1]))
        sections = LISTING.split(document)
        for css, body in zip(sections[1::2], sections[2::2]):
            match = HEADER.search(body)
            if not match:
                raise ValueError(f"cannot read profile header in {path}")
            profile, name = (html.unescape(value) for value in match.groups())
            if profile in seen:
                raise ValueError(f"repeated profile {profile}; reacquire a consistent snapshot")
            seen.add(profile)
            raw = sorted(tag[5:] for tag in (css or "").split() if tag.startswith("tag--"))
            fingerprint.update((profile + "\t" + ",".join(raw) + "\n").encode())
            tags = {tag.rstrip(",") for tag in raw} - {"missing_email", "http", "https"}
            name = " ".join(name.split())
            family, anchors, basis = classify(profile.removeprefix("/body/"), name, tags)
            rows.append((len(rows) + 1, name, "https://kimittud.hu" + profile, "; ".join(sorted(tags)),
                         FAMILIES[family][0], family, anchors, basis, SOURCE))
    if totals != {len(rows)}:
        raise ValueError(f"read {len(rows)} unique profiles; advertised totals {totals}")
    return rows, fingerprint.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", type=Path, help="directory holding huc-kimittud-page-N.html")
    parser.add_argument("--csv", type=Path, help="write local named crosswalk")
    args = parser.parse_args()
    rows, fingerprint = read_directory(args.pages)
    print(f"{len(rows)} profiles; ordered directory fingerprint {fingerprint}")
    for family, count in sorted(Counter(row[5] for row in rows).items()):
        print(f"{FAMILIES[family][0]:20} {count:5}  {family}")
    for route, count in sorted(Counter(row[4] for row in rows).items()):
        print(f"{route} total: {count}")
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8-sig") as out:
            writer = csv.writer(out)
            writer.writerow(("index", "name", "profile_url", "institutional_tags", "disposition",
                             "institutional_family", "draft_articles", "classification_basis", "source"))
            writer.writerows(rows)


if __name__ == "__main__":
    main()

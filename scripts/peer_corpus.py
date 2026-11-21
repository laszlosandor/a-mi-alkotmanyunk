#!/usr/bin/env python3
"""Offline, topic-tagged peer-constitution corpus built from the Constitute API.

One `/service/html` call per constitution returns the full English text with
Constitute's per-section topic tags (`data-topics`). `sync` caches those
responses under gitignored `data/constitute_cache/` (CC BY-NC 3.0 — do not
redistribute); every other command then runs offline.

The pool is read from `research/country-weights.md`: the 26 EU peers plus the
three top-ranked non-EU peers, with Hungary's current text as a baseline row.
Peers are resolved by exact Constitute `country_id`, never by substring
(substring matching resolved "Ireland" to the United Kingdom).

Commands
  sync                      fetch or refresh the cached full texts
  peers                     show the resolved pool
  matrix [--min N]          topic x peer presence, weighted EU-26 prevalence
  topic KEY [KEY ...]       print the sections tagged with a topic
  search REGEX              regex search over the cached texts
  resolve [--csv PATH]      look up every source cited in article frontmatter
  read RANGE                print each draft article beside the text of every
                            provision it cites (the source-reading tool)
  gaps [--min N]            yes/no CCP features common among the EU peers
                            (the reverse check: what peers have, to compare
                            by hand with what the draft has)
"""
import argparse
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from constitute_client import CACHE_DIR, ROOT, XML_DIR, fetch_constitutions, fetch_html  # noqa: E402

WEIGHTS_PATH = ROOT / "research/country-weights.md"
ONTOLOGY = "http://www.constituteproject.org/ontology/"
RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
RDFS = "{http://www.w3.org/2000/01/rdf-schema#}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

# country-weights.md label -> (ISO-ish short code, Constitute country_id)
POOL = {
    "Ireland": ("IE", "Ireland"), "Malta": ("MT", "Malta"), "Austria": ("AT", "Austria"),
    "Germany": ("DE", "Germany"), "Luxembourg": ("LU", "Luxembourg"), "Finland": ("FI", "Finland"),
    "Slovenia": ("SI", "Slovenia"), "Slovakia": ("SK", "Slovakia"), "Sweden": ("SE", "Sweden"),
    "Denmark": ("DK", "Denmark"), "Greece": ("GR", "Greece"), "Spain": ("ES", "Spain"),
    "Portugal": ("PT", "Portugal"), "Poland": ("PL", "Poland"), "Netherlands": ("NL", "Netherlands_the"),
    "Lithuania": ("LT", "Lithuania"), "Estonia": ("EE", "Estonia"), "Czech Rep.": ("CZ", "Czech_Republic_the"),
    "Latvia": ("LV", "Latvia"), "Cyprus": ("CY", "Cyprus"), "Croatia": ("HR", "Croatia"),
    "Romania": ("RO", "Romania"), "France": ("FR", "France"), "Italy": ("IT", "Italy"),
    "Bulgaria": ("BG", "Bulgaria"), "Belgium": ("BE", "Belgium"),
    "Switzerland": ("CH", "Switzerland"), "Iceland": ("IS", "Iceland"), "Norway": ("NO", "Norway"),
}
BASELINE = ("HU", "Hungary")


def load_pool():
    """Return pool rows in consultation order, each with its live Constitute id."""
    index = [c for c in fetch_constitutions() if c.get("in_force") and not c.get("is_draft")]
    by_country = {}
    for entry in index:
        by_country.setdefault(entry["country_id"], []).append(entry)

    def resolve(country_id):
        entries = by_country.get(country_id)
        if not entries:
            raise SystemExit("No in-force Constitute text for country_id {!r}".format(country_id))
        return max(entries, key=lambda e: int(e.get("year_revised") or e.get("year_enacted") or 0))

    rows = []
    for line in WEIGHTS_PATH.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 10 or not cells[0].isdigit() or cells[1] not in POOL:
            continue
        code, country_id = POOL[cells[1]]
        entry = resolve(country_id)
        rows.append({"code": code, "label": cells[1], "rank": int(cells[0]), "weight": float(cells[2]),
                     "status": cells[9], "cons_id": entry["id"], "revised": entry.get("year_revised")})
    if len(rows) != len(POOL):
        raise SystemExit("country-weights.md does not list every pool member")
    entry = resolve(BASELINE[1])
    rows.append({"code": BASELINE[0], "label": "Hungary (in force)", "rank": 0, "weight": 0.0,
                 "status": "baseline", "cons_id": entry["id"], "revised": entry.get("year_revised")})
    return rows


class SectionParser(HTMLParser):
    """Flatten Constitute's nested section markup (`div` and `li`) into parent-linked nodes."""

    VOID = {"br", "hr", "img", "input", "meta", "link", "col", "wbr", "area", "base", "source"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.nodes = []
        self.tag_stack = []      # (tag, node index or None)
        self.section_stack = []
        self.in_heading = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        attributes = dict(attrs)
        index = None
        if (attributes.get("id") or "").startswith("section/"):
            topics = [uri.rsplit("/", 1)[-1] for uri in (attributes.get("data-topics") or "").split(",") if uri]
            number = re.search(r"list-style-type:\s*'([^']*)'", attributes.get("style") or "")
            parent = self.section_stack[-1] if self.section_stack else None
            self.nodes.append({"parent": parent, "topics": topics, "heading": [], "text": [],
                               "number": number.group(1).strip() if number else ""})
            index = len(self.nodes) - 1
            self.section_stack.append(index)
        self.tag_stack.append((tag, index))
        if re.fullmatch(r"h[1-6]", tag):
            self.in_heading += 1

    def handle_endtag(self, tag):
        if tag in self.VOID or not any(open_tag == tag for open_tag, _ in self.tag_stack):
            return
        while self.tag_stack:
            open_tag, index = self.tag_stack.pop()
            if index is not None:
                self.section_stack.pop()
            if re.fullmatch(r"h[1-6]", open_tag) and self.in_heading:
                self.in_heading -= 1
            if open_tag == tag:
                break

    def handle_data(self, data):
        if self.section_stack and data.strip():
            node = self.nodes[self.section_stack[-1]]
            node["heading" if self.in_heading else "text"].append(data.strip())


def load_sections(cons_id):
    cache_file = CACHE_DIR / "html_{}_en.json".format(cons_id)
    if not cache_file.exists():
        raise SystemExit("Missing {} — run `peer_corpus.py sync` first.".format(cache_file.name))
    parser = SectionParser()
    parser.feed(json.loads(cache_file.read_text(encoding="utf-8"))["html"])
    nodes = parser.nodes
    for node in nodes:
        node["heading"] = " ".join(node["heading"])
        node["text"] = " ".join(node["text"])
        node["children"] = []
    for index, node in enumerate(nodes):
        if node["parent"] is not None:
            nodes[node["parent"]]["children"].append(index)
    return nodes


def marker(node):
    """A node's own label: its heading, or a short lead-in such as 'Article 198'."""
    return node["heading"] or node["number"] or (node["text"] if len(node["text"]) <= 60 else "")


def breadcrumb(nodes, index):
    parts = []
    cursor = nodes[index]["parent"]
    while cursor is not None:
        label = marker(nodes[cursor])
        if label:
            parts.append(label)
        cursor = nodes[cursor]["parent"]
    own = nodes[index]["heading"] or nodes[index]["number"]
    return " > ".join(list(reversed(parts)) + ([own] if own else []))


def full_text(nodes, index):
    node = nodes[index]
    return " ".join(part for part in [node["text"]] + [full_text(nodes, child) for child in node["children"]] if part)


def topic_labels():
    path = XML_DIR / "topics.xml"
    if not path.exists():
        raise SystemExit("Missing topics.xml — run `constitute_client.py sync-xml` first.")
    labels = {}
    for topic in ET.parse(path).getroot():
        key = topic.attrib.get(RDF + "about", "").replace(ONTOLOGY, "")
        label = next((el.text for el in topic.findall(RDFS + "label") if el.attrib.get(XML_LANG) == "en"), "")
        parent = topic.find(RDFS + "subClassOf")
        group = parent.attrib.get(RDF + "resource", "").replace(ONTOLOGY, "") if parent is not None else ""
        labels[key] = {"label": (label or "").strip(), "group": group}
    return labels


def select(pool, spec):
    if spec == "eu":
        return [p for p in pool if p["status"] == "EU"]
    if spec == "all":
        return pool
    wanted = {code.strip().upper() for code in spec.split(",")}
    unknown = wanted - {p["code"] for p in pool}
    if unknown:
        raise SystemExit("Unknown pool codes: {}".format(", ".join(sorted(unknown))))
    return [p for p in pool if p["code"] in wanted]


def clip(text, limit):
    return text if limit <= 0 or len(text) <= limit else text[:limit].rstrip() + " […]"


def cmd_sync(pool, args):
    for peer in pool:
        fetch_html(peer["cons_id"], use_cache=not args.refresh)
        print("{:3} {:28} {} sections".format(peer["code"], peer["cons_id"], len(load_sections(peer["cons_id"]))))


def cmd_peers(pool, args):
    for peer in pool:
        print("{rank:>2} {code:3} {weight:.3f} {status:8} {cons_id}".format(**peer))


def cmd_matrix(pool, args):
    labels = topic_labels()
    eu = [p for p in pool if p["status"] == "EU"]
    total_weight = sum(p["weight"] for p in eu)
    present = {}
    for peer in pool:
        for node in load_sections(peer["cons_id"]):
            for key in node["topics"]:
                present.setdefault(key, set()).add(peer["code"])
    rows = []
    for key, codes in present.items():
        eu_codes = [p for p in eu if p["code"] in codes]
        rows.append({
            "key": key, "label": labels.get(key, {}).get("label", ""), "group": labels.get(key, {}).get("group", ""),
            "eu_n": len(eu_codes), "eu_weighted_pct": round(100 * sum(p["weight"] for p in eu_codes) / total_weight, 1),
            "hu_in_force": "HU" in codes, "non_eu": "".join(c for c in ("CH", "IS", "NO") if c in codes),
            "eu_peers": " ".join(p["code"] for p in eu_codes),
        })
    rows.sort(key=lambda row: (-row["eu_weighted_pct"], row["key"]))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print("Wrote {} topics to {}".format(len(rows), args.csv))
        return
    for row in rows:
        if row["eu_n"] >= args.min:
            print("{eu_n:>2}/26 {eu_weighted_pct:>5}% {hu} {key:12} {label} [{group}]".format(
                hu="HU" if row["hu_in_force"] else "--", **row))


def cmd_topic(pool, args):
    labels = topic_labels()
    for key in args.keys:
        print("\n##### {} — {}".format(key, labels.get(key, {}).get("label", "(unknown key)")))
        for peer in select(pool, args.pool):
            nodes = load_sections(peer["cons_id"])
            hits = [i for i, node in enumerate(nodes) if key in node["topics"]]
            for index in hits[:args.max]:
                print("\n[{}] {}".format(peer["code"], breadcrumb(nodes, index)))
                print("    " + clip(full_text(nodes, index), args.chars))
            if len(hits) > args.max:
                print("    … {} more tagged sections in {}".format(len(hits) - args.max, peer["code"]))


def cmd_search(pool, args):
    pattern = re.compile(args.regex, re.I)
    for peer in select(pool, args.pool):
        nodes = load_sections(peer["cons_id"])
        hits = [i for i, node in enumerate(nodes) if pattern.search(node["text"])]
        for index in hits[:args.max]:
            print("\n[{}] {}".format(peer["code"], breadcrumb(nodes, index)))
            print("    " + clip(nodes[index]["text"], args.chars))
        if len(hits) > args.max:
            print("    … {} more matches in {}".format(len(hits) - args.max, peer["code"]))


LABEL = re.compile(r"^(?:ARTICLE|Article|Art\.?|Section|Sec\.?|§)?\s*\.?\s*([0-9]+(?:-[0-9]+)?(?:bis|ter|quater|[a-zA-Z])?|[IVXLC]+|[A-Z])\b")
HYPHENATED = re.compile(r"^(\d+-\d)\b(?!\d)")   # French numbering: 47-2, 72-2, 88-1
EXPLICIT = re.compile(r"^(?:ARTICLE|Article|Art\.?|Section|Sec\.?|§)\s*\.?\s*[0-9IVXLCA-Z]")
COMMENT = re.compile(r"\s*\((?=[^)]*[A-Za-z]{3})[^)]*\)")
ITEM = re.compile(r"^(?:Art(?:icles?|\.)?\s*)?(?:(?P<chapter>\d+):)?(?P<art>\d+(?:[a-z]{1,3}|[A-Z])?|[IVXLC]+|[A-Z])\b"
                  r"(?:\((?P<para>\d+[a-z]?)\))?(?:\s*[-–]\s*(?:\(\d+[a-z]?\)|(?P<to>\d+)[a-z]?\b))?")


def depth(nodes, index):
    count, cursor = 0, nodes[index]["parent"]
    while cursor is not None:
        count, cursor = count + 1, nodes[cursor]["parent"]
    return count


def descendants(nodes, index):
    for child in nodes[index]["children"]:
        yield child
        yield from descendants(nodes, child)


def find_article(nodes, token, scope=None, para=None):
    """Index of the article-level node labelled `token`, or None.

    A bare '3' labels both Article 3 and every third paragraph, so an explicit
    'Article/Section/§' prefix wins, then a heading, then the shallowest node,
    then document order. `para` breaks ties between same-named articles
    (Hungary has an Article I in two parts) by preferring one that has it."""
    candidates = []
    pool_indices = descendants(nodes, scope) if scope is not None else range(len(nodes))
    for index in pool_indices:
        label = marker(nodes[index])
        match = LABEL.match(label)
        if match and match.group(1).lower() == token.lower():
            rank = 0 if EXPLICIT.match(label) else (1 if nodes[index]["heading"] else 2)
            has_para = para is not None and find_paragraph(nodes, index, para) is not None
            candidates.append(((rank, 0 if (para is None or has_para) else 1, depth(nodes, index), index), index))
    if not candidates:
        return None
    best = min(candidates)
    return best[1]


def find_paragraph(nodes, article, para):
    for index in descendants(nodes, article):
        if re.fullmatch(r"\(?{}\)?[.°]?".format(re.escape(para)), nodes[index]["number"] or ""):
            return index
    return None


def provision_items(provision, hyphenated=False):
    """Split a frontmatter `article:` value into (chapter, article, paragraph) items.
    '2(2), 104' -> two items; '110-115' -> six; 'IG 2:15' -> chapter 2, article 15.
    With `hyphenated`, '47-2' is one French article, not a range."""
    text = COMMENT.sub("", provision).replace("§", " ").strip()
    text = re.sub(r"^(?:IG|RF|Instrument of Government|Basic Law|Constitution)\s+", "", text)
    items = []
    for piece in re.split(r"\s*(?:,|;|\band\b)\s*", text):
        special = HYPHENATED.match(piece.strip()) if hyphenated else None
        if special:
            items.append((None, special.group(1), None))
            continue
        match = ITEM.match(piece.strip())
        if not match:
            continue
        first, last = match.group("art"), match.group("to")
        if last and first.isdigit() and 0 < int(last) - int(first) <= 8:
            items.extend((match.group("chapter"), str(n), None) for n in range(int(first), int(last) + 1))
        else:
            items.append((match.group("chapter"), first, match.group("para")))
    return items


def locate(nodes, code, item):
    """(article index, paragraph index or None) for one provision item."""
    chapter, token, para = item
    scope = None
    if chapter:
        scope = next((i for i, node in enumerate(nodes)
                      if re.match(r"Chapter {}\b".format(chapter), marker(node))), None)
        if scope is None:
            return None, None
    elif code == "HU" and re.fullmatch(r"[IVX]+", token):
        # Article I exists twice in the Fundamental Law: letter I and Roman one.
        scope = next((i for i, node in enumerate(nodes) if marker(node).upper().startswith("FREEDOM AND")), None)
    article = find_article(nodes, token, scope, para)
    if article is None:
        return None, None
    return article, (find_paragraph(nodes, article, para) if para else None)


def cited_sources():
    """Yield (article, country, provision, why) for every primary_sources entry in articles/."""
    for path in sorted((ROOT / "articles").glob("*.md")):
        front = path.read_text(encoding="utf-8").split("---", 2)[1]
        article = re.search(r"^article:\s*(.+)$", front, re.M).group(1).strip()
        for match in re.finditer(r"-\s*country:\s*[\"']?([A-Za-z ]+?)[\"']?\s*\n\s*article:\s*(.*)(?:\n\s*why:\s*(.*))?", front):
            yield (article, match.group(1).strip(), match.group(2).strip().strip("\"'"),
                   (match.group(3) or "").strip().strip("\"'"))


def resolve_source(pool_by_code, cache, country, provision):
    """Return (status, [(label, text)]) for one cited source."""
    peer = pool_by_code.get(country)
    if not peer:
        return "not in offline corpus", []
    if country == "HU" and "1989" in provision and "2011" not in provision:
        return "1989 text not in corpus", []
    if provision.startswith("Decree of ") or re.match(r"\s*(?:[A-Z][a-z]+ ){1,3}(?:Act|Law|Provisions?|Charter|Protocol)\b", provision):
        return "separate act or unnumbered part", []
    later = [int(year) for year in re.findall(r"\b(20[0-9]{2})\b", provision)]
    if country != "HU" and later and max(later) > int(peer.get("revised") or 0):
        return "newer than offline text", []
    # A Hungarian entry may pair the 2011 text with a 1989 one after a semicolon.
    segments = [seg for seg in provision.split(";") if not (country == "HU" and "1989" in seg)]
    dropped = len(segments) < len(provision.split(";"))
    items = [item for seg in segments for item in provision_items(seg, hyphenated=(country == "FR"))]
    if not items:
        return "no article number", []
    if country not in cache:
        cache[country] = load_sections(peer["cons_id"])
    nodes, found = cache[country], []
    for item in items:
        article, paragraph = locate(nodes, country, item)
        if article is None:
            continue
        label = (breadcrumb(nodes, article) or marker(nodes[article])).split(" > ")[-1]
        if paragraph is not None:
            found.append(("{} ({})".format(label, item[2]), nodes[paragraph]["text"] or full_text(nodes, paragraph)))
        else:
            found.append((label, full_text(nodes, article)))
    if not found:
        return "not found", []
    return ("found" if len(found) == len(items) and not dropped else "partly found"), found


def cmd_resolve(pool, args):
    """Find each cited provision in the offline corpus. Resolution is mechanical:
    it shows that the provision exists and what it says, not that the draft follows it."""
    by_code = {p["code"]: p for p in pool}
    cache, rows = {}, []
    for article, country, provision, why in cited_sources():
        status, found = resolve_source(by_code, cache, country, provision)
        rows.append({"article": article, "country": country, "provision": provision, "status": status,
                     "where": "; ".join(label for label, _ in found),
                     "excerpt": clip(" ‖ ".join(text for _, text in found), 240)})
    counts = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print("{} cited sources: {}".format(len(rows), ", ".join("{} {}".format(v, k) for k, v in sorted(counts.items(), key=lambda kv: -kv[1]))))
    cited = {}
    for row in rows:
        cited.setdefault(row["country"], set()).add(row["article"])
    print("Draft articles citing each EU peer: {}".format(
        " ".join("{}:{}".format(p["code"], len(cited.get(p["code"], ()))) for p in pool if p["status"] == "EU")))
    never = [p["code"] for p in pool if p["status"] == "EU" and p["code"] not in cited]
    print("EU peers never cited: {}".format(" ".join(never) or "none"))


def article_number(value):
    return 0 if value == "Preamble" else int(value)


def cmd_read(pool, args):
    """Print each draft article beside the text of every provision it cites."""
    by_code = {p["code"]: p for p in pool}
    low, _, high = args.range.partition("-")
    low, high = int(low), int(high or low)
    cache, sources = {}, {}
    for article, country, provision, why in cited_sources():
        sources.setdefault(article, []).append((country, provision, why))
    for path in sorted((ROOT / "articles").glob("*.md")):
        _, front, body = path.read_text(encoding="utf-8").split("---", 2)
        article = re.search(r"^article:\s*(.+)$", front, re.M).group(1).strip()
        if not low <= article_number(article) <= high:
            continue
        title = re.search(r"^title:\s*(.+)$", front, re.M).group(1).strip()
        print("\n" + "=" * 8 + " {} — {}".format(article, title))
        if not args.no_body:
            print(clip(" ".join(body.split()), args.body))
        for country, provision, why in sources.get(article, []):
            status, found = resolve_source(by_code, cache, country, provision)
            print("-- {} {} [{}] why: {}".format(country, provision, status, why))
            share = max(160, args.chars // max(1, len(found)))
            for label, text in found:
                print("   {}: {}".format(label, clip(text, share)))


def cmd_gaps(pool, args):
    """Reverse prevalence scan over CCP v5 (2023 rows): yes/no variables coded 'yes' in many EU peers."""
    csv.field_size_limit(10 ** 9)
    data = ROOT / "data/characteristics/ccpcnc_v5.csv"
    codebook = ROOT / "research/raw/codebook_v5.txt"
    if not data.exists() or not codebook.exists():
        raise SystemExit("Needs data/characteristics/ccpcnc_v5.csv and research/raw/codebook_v5.txt (not redistributable).")
    text = codebook.read_text(encoding="utf-8", errors="replace")
    questions = {}
    for match in re.finditer(r"v\d+\.\s*\[([A-Z0-9_]+)\]\s*[–-]\s*(.*?)(?=\n\d+\.\s)", text, re.S):
        if re.match(r"\n1\.\s*Yes", text[match.end():match.end() + 60]):
            questions[match.group(1).lower()] = " ".join(match.group(2).split())
    names = {"IE": "Ireland", "MT": "Malta", "AT": "Austria", "DE": "Germany", "LU": "Luxembourg", "FI": "Finland",
             "SI": "Slovenia", "SK": "Slovak Republic", "SE": "Sweden", "DK": "Denmark", "GR": "Greece", "ES": "Spain",
             "PT": "Portugal", "PL": "Poland", "NL": "Netherlands", "LT": "Lithuania", "EE": "Estonia",
             "CZ": "Czech Republic", "LV": "Latvia", "CY": "Cyprus", "HR": "Croatia", "RO": "Romania", "FR": "France",
             "IT": "Italy", "BG": "Bulgaria", "BE": "Belgium", "HU": "Hungary"}
    by_name = {name: code for code, name in names.items()}
    rows = {}
    with data.open(encoding="utf-8", errors="replace", newline="") as handle:
        reader = csv.reader(handle)
        header = [c.lower() for c in next(reader)]
        country, year = header.index("country"), header.index("year")
        for raw in reader:
            if raw[year].split(".")[0] == "2023" and raw[country] in by_name:
                rows[by_name[raw[country]]] = dict(zip(header, raw))
    eu = [p for p in pool if p["status"] == "EU" and p["code"] in rows]
    total = sum(p["weight"] for p in eu)
    out = []
    for var, question in questions.items():
        yes = [p for p in eu if rows[p["code"]].get(var, "").split(".")[0] == "1"]
        if len(yes) >= args.min:
            out.append((len(yes), 100 * sum(p["weight"] for p in yes) / total, var,
                        rows.get("HU", {}).get(var, "").split(".")[0], question))
    for n, weighted, var, hungary, question in sorted(out, reverse=True):
        print("{:>2}/{} {:5.1f}%  {:10} HU2023={:2}  {}".format(n, len(eu), weighted, var, hungary or "-", question[:100]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_sync = sub.add_parser("sync")
    p_sync.add_argument("--refresh", action="store_true", help="re-download even if cached")
    sub.add_parser("peers")
    p_matrix = sub.add_parser("matrix")
    p_matrix.add_argument("--min", type=int, default=0, help="minimum number of EU-26 peers")
    p_matrix.add_argument("--csv", help="write the full matrix to this path instead of printing")
    p_topic = sub.add_parser("topic")
    p_topic.add_argument("keys", nargs="+")
    p_search = sub.add_parser("search")
    p_search.add_argument("regex")
    p_resolve = sub.add_parser("resolve")
    p_resolve.add_argument("--csv", help="also write one row per cited source to this path")
    p_read = sub.add_parser("read")
    p_read.add_argument("range", help="draft article or range, e.g. 7 or 7-23 (0 is the Preamble)")
    p_read.add_argument("--chars", type=int, default=600, help="characters per cited source")
    p_read.add_argument("--body", type=int, default=0, help="clip the draft body; 0 = whole body")
    p_read.add_argument("--no-body", action="store_true", help="omit the draft body")
    p_gaps = sub.add_parser("gaps")
    p_gaps.add_argument("--min", type=int, default=9, help="minimum number of EU peers coded yes")
    for sub_parser in (p_topic, p_search):
        sub_parser.add_argument("--pool", default="all", help="eu | all | comma-separated codes (default: all)")
        sub_parser.add_argument("--max", type=int, default=3, help="sections shown per constitution")
        sub_parser.add_argument("--chars", type=int, default=600, help="characters per section; 0 = no limit")
    args = parser.parse_args()
    pool = load_pool()
    {"sync": cmd_sync, "peers": cmd_peers, "matrix": cmd_matrix, "topic": cmd_topic, "search": cmd_search,
     "resolve": cmd_resolve, "read": cmd_read, "gaps": cmd_gaps}[args.cmd](pool, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

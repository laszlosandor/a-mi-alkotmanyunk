#!/usr/bin/env python3
"""Constitute Project Services API & Linked Data XML Client.

Implements the four-step protocol from research/RESEARCH-UPDATE-PLAN.md §3.1-3.2:
1. Local caching and parsing of Constitute linked-data XML dumps:
   - https://constituteproject.org/metadata.xml
   - https://constituteproject.org/countries.xml
   - https://constituteproject.org/topics.xml
   - https://constituteproject.org/chronology.xml
2. Dynamic resolution of version-stamped `cons_id` identifiers via metadata.xml
   or GET /service/constitutions?lang=en (preventing stale hardcoded IDs).
3. Validation of hierarchical SKOS topic keys via topics.xml or
   GET /service/topics?lang=en before calling /service/sectionstopicsearch.
4. Multi-cons_id batch requests to /service/sectionstopicsearch and cached
   retrieval of /service/html and /service/textsearch under data/constitute_cache/.
"""
import argparse
import hashlib
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from ranked_peers import load_weights

ROOT = Path(__file__).resolve().parent.parent
XML_DIR = ROOT / "data/constitute"
CACHE_DIR = ROOT / "data/constitute_cache"
SERVICE_BASE = "https://www.constituteproject.org/service"
XML_URLS = {
    "metadata": "https://constituteproject.org/metadata.xml",
    "countries": "https://constituteproject.org/countries.xml",
    "topics": "https://constituteproject.org/topics.xml",
    "chronology": "https://constituteproject.org/chronology.xml",
}

def http_get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "HungarianConstitutionResearchBot/1.0 (+https://amialkotmanyunk.hu)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def sync_xml(names=None) -> dict:
    XML_DIR.mkdir(parents=True, exist_ok=True)
    targets = names or list(XML_URLS.keys())
    saved = {}
    for name in targets:
        url = XML_URLS[name]
        dest = XML_DIR / f"{name}.xml"
        data = http_get(url)
        dest.write_bytes(data)
        saved[name] = {"path": str(dest), "bytes": len(data)}
    return saved


def fetch_constitutions(lang: str = "en", use_cache: bool = True) -> list:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"constitutions_{lang}.json"
    if use_cache and cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))
    url = f"{SERVICE_BASE}/constitutions?lang={urllib.parse.quote(lang)}"
    raw = http_get(url).decode("utf-8")
    data = json.loads(raw)
    cache_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return data


# The Constitute index uses these country identifiers for the ranking labels.
COUNTRY_IDS = {
    "Netherlands": "Netherlands_the",
    "Czech Republic": "Czech_Republic_the",
    "Czech Rep.": "Czech_Republic_the",
    "UK": "United_Kingdom_of_Great_Britain_and_Northern_Ireland__the",
    "USA": "United_States_of_America",
    "South Korea": "Republic_of_Korea__the",
    "N. Macedonia": "The_former_Yugoslav_Republic_of_Macedonia",
}


def resolve_peer_cons_ids(peers=None, lang: str = "en") -> dict:
    """Resolve each country name to its latest in-force cons_id from the live index.

    Matches the exact Constitute `country_id`. Substring matching on the long
    country name resolved "Ireland" to the United Kingdom ("…and Northern Ireland").
    """
    target_peers = [p["label"] for p in load_weights()] if peers is None else peers
    constitutions = fetch_constitutions(lang=lang)
    resolved = {}
    for peer in target_peers:
        country_id = COUNTRY_IDS.get(peer, peer.replace(" ", "_"))
        matches = [c for c in constitutions if c.get("country_id") == country_id
                   and c.get("is_draft") not in (True, "true", 1, "1")]
        in_force = [m for m in matches if m.get("in_force") in (True, "true", 1, "1")]
        if in_force:
            chosen = max(in_force, key=lambda m: int(m.get("year_revised") or m.get("year_enacted") or 0))
            resolved[peer] = {
                "cons_id": chosen.get("id"),
                "country": chosen.get("country"),
                "year_enacted": chosen.get("year_enacted"),
                "year_revised": chosen.get("year_revised"),
                "in_force": chosen.get("in_force"),
            }
        else:
            resolved[peer] = None
    return resolved


def flatten_topics(node_list: list, prefix: str = "") -> dict:
    """Flatten hierarchical /service/topics JSON into {key: {label, path}}."""
    out = {}
    for item in node_list:
        key = item.get("key") or item.get("topic")
        label = item.get("label") or item.get("name") or ""
        path = f"{prefix}/{label}" if prefix else label
        if key:
            out[key] = {"key": key, "label": label, "path": path}
        children = item.get("topics") or item.get("children") or []
        if children:
            out.update(flatten_topics(children, path))
    return out


def fetch_topics(lang: str = "en", use_cache: bool = True) -> dict:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"topics_{lang}.json"
    if use_cache and cache_file.exists():
        raw_list = json.loads(cache_file.read_text(encoding="utf-8"))
        return flatten_topics(raw_list if isinstance(raw_list, list) else raw_list.get("topics", []))

    xml_file = XML_DIR / "topics.xml"
    if use_cache and xml_file.exists():
        tree = ET.parse(xml_file)
        root = tree.getroot()
        out = {}
        for elem in root.iter():
            about = elem.attrib.get("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about", "")
            if "/ontology/" in about or "/topics/" in about:
                key = about.split("#")[-1].split("/")[-1]
                labels = {
                    child.get("{http://www.w3.org/XML/1998/namespace}lang"): (child.text or "").strip()
                    for child in elem if child.tag.endswith(("prefLabel", "label"))
                }
                label = labels.get(lang) or labels.get(None)
                if key and label:
                    out[key] = {"key": key, "label": label, "path": label}
        if out:
            return out

    url = f"{SERVICE_BASE}/topics?lang={urllib.parse.quote(lang)}"
    raw = http_get(url).decode("utf-8")
    data = json.loads(raw)
    cache_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return flatten_topics(data if isinstance(data, list) else data.get("topics", []))


def sections_topic_search(topic_key: str, cons_ids: list, lang: str = "en", use_cache: bool = True) -> dict:
    """Query /service/sectionstopicsearch after validating topic_key."""
    topics = fetch_topics(lang=lang, use_cache=use_cache)
    if topics and topic_key not in topics:
        close = [k for k, v in topics.items() if topic_key.lower() in k.lower() or topic_key.lower() in v["label"].lower()]
        raise ValueError(f"Unknown Constitute topic key '{topic_key}'. Did you mean one of: {close[:10]}?")
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    params = [("key", topic_key), ("lang", lang)] + [("cons_id", cid) for cid in cons_ids]
    query = urllib.parse.urlencode(params)
    cache_file = CACHE_DIR / f"sec_{hashlib.sha256(query.encode()).hexdigest()}.json"
    if use_cache and cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))
    url = f"{SERVICE_BASE}/sectionstopicsearch?{query}"
    data = json.loads(http_get(url).decode("utf-8"))
    cache_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return data


def fetch_html(cons_id: str, lang: str = "en", use_cache: bool = True) -> dict:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"html_{cons_id}_{lang}.json"
    if use_cache and cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))
    query = urllib.parse.urlencode({"cons_id": cons_id, "lang": lang})
    url = f"{SERVICE_BASE}/html?{query}"
    data = json.loads(http_get(url).decode("utf-8"))
    cache_file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sync = sub.add_parser("sync-xml", help="Download Constitute linked-data XML dumps")
    p_sync.add_argument("--only", nargs="*", choices=list(XML_URLS.keys()))

    p_resolve = sub.add_parser("resolve-peers", help="Resolve current edition ids for the published ranking")
    p_resolve.add_argument("--pool", choices=("ranked", "eu"), default="ranked")

    p_top = sub.add_parser("topics", help="Search or list Constitute topic keys")
    p_top.add_argument("--query", default="", help="Substring filter on key or label")

    p_sec = sub.add_parser("sectionstopicsearch", help="Batch-fetch tagged sections across constitutions")
    p_sec.add_argument("--key", required=True, help="Validated Constitute topic key")
    p_sec.add_argument("--cons-id", nargs="*", default=[], help="Explicit cons_id list")
    p_sec.add_argument("--ranked-peers", action="store_true", help="Include all countries in the published ranking")
    p_sec.add_argument("--eu-peers", action="store_true", help="Include all 26 resolved EU peers")

    args = parser.parse_args()
    if args.cmd == "sync-xml":
        res = sync_xml(args.only)
        print(json.dumps(res, indent=2))
    elif args.cmd == "resolve-peers":
        res = resolve_peer_cons_ids([p["label"] for p in load_weights() if args.pool == "ranked" or p["status"] == "EU"])
        print(json.dumps(res, indent=2, ensure_ascii=False))
    elif args.cmd == "topics":
        topics = fetch_topics()
        q = args.query.lower()
        matches = {k: v for k, v in topics.items() if not q or q in k.lower() or q in v["label"].lower()}
        print(json.dumps(matches, indent=2, ensure_ascii=False))
    elif args.cmd == "sectionstopicsearch":
        cids = list(args.cons_id)
        if args.eu_peers or args.ranked_peers:
            peers = resolve_peer_cons_ids([p["label"] for p in load_weights() if args.ranked_peers or p["status"] == "EU"])
            cids.extend(v["cons_id"] for v in peers.values() if v and v.get("cons_id"))
        data = sections_topic_search(args.key, cids)
        print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

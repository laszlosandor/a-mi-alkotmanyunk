#!/usr/bin/env python3
"""Mechanical consistency checker for the drafted articles and scaffolding.

Layers (all read-only by default):
  1. prose <-> frontmatter: every "Article N" mentioned in an article body
     appears in its `references_articles`, and vice versa;
  2. dangling targets: every referenced article exists as a drafted file;
  3. inbound regeneration: `referenced_by_articles` matches the inbound set
     derived from all `references_articles` (outbound is authoritative);
  4. master documents: both complete generated files match their sources;
  5. SKELETON sync: each SKELETON block's cross_refs_out/in equals the
     article frontmatter's references/referenced_by;
  6. CROSS-REFS.md tables: outbound rows equal the frontmatter out-edges;
     inbound rows equal the derived inbound sets;
  7. GLOSSARY "Appears in": every explicitly listed article actually
     contains the term (rows listing "passim" are skipped);
  8. frontmatter schema: status matches draft-vN; hungarian_baseline_used
     is full/partial/none; durability is present and non-placeholder;
  9. translation mirror: every translation/*.md has an English counterpart
     with the same article number; translated_from equals the English
     file's current status (stale = re-verify); translation_status matches
     hu-vN/hu-final; the Hungarian heading is present; the sequence of
     line-start paragraph/item markers mirrors the English exactly.
     Exactly Preamble + Articles 1–101 must exist uniquely in both languages.
 10. Hungarian prose references and both frontmatter reference lists mirror
     the English reference graph (including shared-noun lists and ranges);
 11. the bilingual revision ledger matches the full source and body hashes
     of both language versions. This records review coverage, not meaning.

With --write, regenerates article `referenced_by_articles` in both languages
from English out-edges. SKELETON and CROSS-REFS remain reported, not rewritten.
Regenerate masters and review the metadata changes before recording new hashes.

Exit code 0 = clean; 1 = findings printed.
"""

import argparse
import re
import sys
from pathlib import Path
from importlib import import_module

from constitution_tools import load_units, prose_references, split_frontmatter
from bilingual_revisions import check_ledger

render_master = import_module("assemble-constitution").render_master

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
TRANSLATION = ROOT / "translation"
MASTER = ROOT / "constitution.md"
SKELETON = ROOT / "research" / "SKELETON.md"
CROSSREFS = ROOT / "research" / "CROSS-REFS.md"
GLOSSARY = ROOT / "research" / "GLOSSARY.md"

VALID_BASELINE = {"full", "partial", "none"}


def norm(x) -> str:
    return str(x).strip().strip("'\"")


def fm_list(fm, key):
    m = re.search(rf"^{key}:\s*\[(.*?)\]", fm, re.M | re.S)
    if not m or not m.group(1).strip():
        return set()
    return {norm(x) for x in m.group(1).split(",")}


def parse_article(path: Path):
    text = path.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text, path.name)
    num = norm(re.search(r"^article:\s*(.+)$", fm, re.M).group(1))
    prose = prose_references(body, own_unit=num)
    status = re.search(r"^status:\s*(.+)$", fm, re.M)
    baseline = re.search(r"^hungarian_baseline_used:\s*(.+)$", fm, re.M)
    durability = re.search(r"^durability:\s*(.+)$", fm, re.M)
    return {
        "num": num,
        "out": fm_list(fm, "references_articles"),
        "inn": fm_list(fm, "referenced_by_articles"),
        "prose": prose,
        "body": body,
        "status": status.group(1).strip() if status else None,
        "baseline": norm(baseline.group(1)) if baseline else None,
        "durability": durability.group(1).strip() if durability else None,
    }


def parse_skeleton():
    """id -> (out, in) from SKELETON yaml blocks."""
    text = SKELETON.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"```yaml\n(.*?)\n```", text, re.S):
        block = m.group(1)
        idm = re.search(r"^id:\s*(.+)$", block, re.M)
        if not idm:
            continue
        sid = norm(idm.group(1))
        sid = "Preamble" if sid == "P" else sid
        out[sid] = (fm_list(block, "cross_refs_out"), fm_list(block, "cross_refs_in"))
    return out


def parse_crossrefs_tables():
    text = CROSSREFS.read_text(encoding="utf-8")
    def table_after(heading):
        idx = text.find(heading)
        rows = {}
        for line in text[idx:].splitlines():
            m = re.match(r"\|\s*(\d+[a-z]?)\s*\|\s*([^|]*)\|", line)
            if m:
                targets = {norm(x) for x in re.findall(r"\d+[a-z]?", m.group(2))}
                rows[m.group(1)] = targets
            if line.startswith("## ") and heading not in line and rows:
                break
        return rows
    return (table_after("## Outbound references"),
            table_after("## Inbound references"))


def main():
    global ROOT, ARTICLES, TRANSLATION, MASTER, SKELETON, CROSSREFS, GLOSSARY
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true",
                    help="regenerate derived inbound data from out-edges")
    ap.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = ap.parse_args()
    ROOT = args.root.resolve()
    ARTICLES, TRANSLATION = ROOT / "articles", ROOT / "translation"
    MASTER = ROOT / "constitution.md"
    SKELETON, CROSSREFS, GLOSSARY = (ROOT / "research" / name for name in
                                   ("SKELETON.md", "CROSS-REFS.md", "GLOSSARY.md"))

    findings = []
    try:
        en_units = load_units(ARTICLES)
        hu_units = load_units(TRANSLATION)
    except ValueError as error:
        sys.exit(str(error))
    arts = {}
    for unit in en_units.values():
        p = unit["path"]
        try:
            a = parse_article(p)
        except ValueError as error:
            sys.exit("{}: {}".format(p.name, error))
        a["path"] = p
        arts[a["num"]] = a
    nums = set(arts)

    # Layers 1–2
    for a in arts.values():
        if a["prose"] != a["out"]:
            findings.append(f"{a['path'].name}: prose refs {sorted(a['prose'])} "
                            f"!= frontmatter {sorted(a['out'])}")
        for t in a["out"] | a["inn"]:
            if t not in nums:
                findings.append(f"{a['path'].name}: dangling reference to Article {t}")

    # Layer 3 (+ --write target)
    derived_in = {n: set() for n in nums}
    for a in arts.values():
        for t in a["out"]:
            if t in derived_in:
                derived_in[t].add(a["num"])
    for n in sorted(nums):
        if arts[n]["inn"] != derived_in[n]:
            findings.append(f"Article {n}: referenced_by {sorted(arts[n]['inn'])} "
                            f"!= derived inbound {sorted(derived_in[n])}")

    # Layer 4
    for hu, name in ((False, "constitution.md"), (True, "alkotmany.md")):
        master = ROOT / name
        try:
            expected = render_master(ROOT, hu)
            if not master.exists() or master.read_text(encoding="utf-8") != expected:
                findings.append(f"{name}: differs from complete generated content; regenerate the master")
        except ValueError as error:
            findings.append(f"{name}: {error}")

    # Layer 5
    skel = parse_skeleton()
    for n in sorted(nums):
        if n not in skel:
            findings.append(f"SKELETON: no block for article {n}")
            continue
        s_out, s_in = skel[n]
        if s_out != arts[n]["out"]:
            findings.append(f"SKELETON {n}: cross_refs_out {sorted(s_out)} "
                            f"!= article {sorted(arts[n]['out'])}")
        if s_in != arts[n]["inn"]:
            findings.append(f"SKELETON {n}: cross_refs_in {sorted(s_in)} "
                            f"!= article referenced_by {sorted(arts[n]['inn'])}")

    # Layer 6
    out_table, in_table = parse_crossrefs_tables()
    for n in sorted(nums):
        if n == "Preamble":
            continue
        a_out = arts[n]["out"]
        if a_out and out_table.get(n, set()) != a_out:
            findings.append(f"CROSS-REFS outbound row {n}: {sorted(out_table.get(n, set()))} "
                            f"!= {sorted(a_out)}")
        if not a_out and out_table.get(n):
            # An empty-target row (e.g. "93 | (none — self-contained)") is
            # legitimate documentation; flag only rows that name targets.
            findings.append(f"CROSS-REFS outbound row {n} names targets but article has no out-edges")
        d_in = derived_in[n]
        if d_in and in_table.get(n, set()) != d_in:
            findings.append(f"CROSS-REFS inbound row {n}: {sorted(in_table.get(n, set()))} "
                            f"!= derived {sorted(d_in)}")
        if not d_in and n in in_table:
            findings.append(f"CROSS-REFS inbound row {n} exists but nothing references {n}")

    # Layer 7 — GLOSSARY "Appears in"
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*([^|]+?)\s*\|[^|]*\|[^|]*\|\s*([^|]+?)\s*\|$", line)
        if not m or m.group(1) in ("Term", "------"):
            continue
        term, appears = m.group(1), m.group(2)
        if "passim" in appears:
            continue
        listed = re.findall(r"\d+[a-z]?|Preamble", appears)
        bare = term.removeprefix("the ").removeprefix("this ")
        for n in listed:
            if n not in arts:
                findings.append(f"GLOSSARY '{term}': listed article {n} does not exist")
                continue
            # Collapse whitespace so line-wrapped terms match.
            body = re.sub(r"\s+", " ", arts[n]["body"]).lower()
            if bare.lower() not in body and term.lower() not in body:
                findings.append(f"GLOSSARY '{term}': not found in Article {n}")

    # Layer 8 — schema
    for n, a in sorted(arts.items()):
        if not a["status"] or not re.match(r"draft-v\d+$", a["status"]):
            findings.append(f"Article {n}: bad status {a['status']!r}")
        if a["baseline"] not in VALID_BASELINE:
            findings.append(f"Article {n}: hungarian_baseline_used {a['baseline']!r} "
                            f"not in {sorted(VALID_BASELINE)}")
        if not a["durability"] or a["durability"].startswith("TBD"):
            findings.append(f"Article {n}: durability missing or placeholder")

    # Layer 9 — translation mirror
    def body_markers(body):
        return [m.group(1) for m in re.finditer(r"^\((\d+|[a-z])\)", body, re.M)]

    tr_files = [unit["path"] for unit in hu_units.values()]
    for p in tr_files:
        rel = f"translation/{p.name}"
        if not (ARTICLES / p.name).exists():
            findings.append(f"{rel}: no English counterpart in articles/")
            continue
        parts = p.read_text(encoding="utf-8").split("---", 2)
        if len(parts) < 3:
            findings.append(f"{rel}: missing frontmatter")
            continue
        fm, body = parts[1], parts[2]
        num_m = re.search(r"^article:\s*(.+)$", fm, re.M)
        num = norm(num_m.group(1)) if num_m else None
        a = arts.get(num)
        if a is None or a["path"].name != p.name:
            findings.append(f"{rel}: article field {num!r} does not match its English file")
            continue
        hu_out = fm_list(fm, "references_articles")
        hu_in = fm_list(fm, "referenced_by_articles")
        try:
            hu_prose = prose_references(body, language="hu", own_unit=num)
        except ValueError as error:
            findings.append(f"{rel}: {error}")
            hu_prose = set()
        if hu_prose != hu_out:
            findings.append(f"{rel}: Hungarian prose refs {sorted(hu_prose)} != frontmatter {sorted(hu_out)}")
        if hu_out != a["out"] or hu_in != a["inn"]:
            findings.append(f"{rel}: reference metadata does not mirror English outbound/inbound sets")
        tfrom = re.search(r"^translated_from:\s*(.+)$", fm, re.M)
        tstat = re.search(r"^translation_status:\s*(.+)$", fm, re.M)
        if not tfrom:
            findings.append(f"{rel}: missing translated_from")
        elif norm(tfrom.group(1)) != a["status"]:
            findings.append(f"{rel}: translated_from {norm(tfrom.group(1))!r} stale — "
                            f"English status is {a['status']!r}; re-translate or re-verify")
        if not tstat or not re.match(r"hu-(v\d+|final)$", norm(tstat.group(1))):
            findings.append(f"{rel}: translation_status "
                            f"{norm(tstat.group(1)) if tstat else None!r} not hu-vN/hu-final")
        if num == "Preamble":
            head = r"^## Preambulum"
        else:
            head = rf"^## {num}\. cikk — "
        if not re.search(head, body, re.M):
            findings.append(f"{rel}: Hungarian heading ({head.lstrip('^')}…) missing")
        hu_m, en_m = body_markers(body), body_markers(a["body"])
        if hu_m != en_m:
            div = next((i for i, (x, y) in enumerate(zip(hu_m, en_m)) if x != y),
                       min(len(hu_m), len(en_m)))
            findings.append(f"{rel}: paragraph/item markers diverge from English at "
                            f"position {div} (hu {len(hu_m)} markers {hu_m[:div+1][-3:]}, "
                            f"en {len(en_m)} markers {en_m[:div+1][-3:]})")

    findings.extend(check_ledger(ROOT, en_units, hu_units))

    if args.write:
        # Regenerate article referenced_by + SKELETON cross_refs_in.
        for n, a in arts.items():
            want = sorted(derived_in[n], key=lambda x: (len(x), x))
            rendered = "[" + ", ".join(
                f"'{x}'" if not x.isdigit() else x for x in want) + "]"
            for path in (a["path"], hu_units[n]["path"]):
                text = path.read_text(encoding="utf-8")
                new = re.sub(r"^referenced_by_articles:.*$",
                             f"referenced_by_articles: {rendered}", text, count=1, flags=re.M)
                if new != text:
                    path.write_text(new, encoding="utf-8")
                    print(f"wrote referenced_by for {path.relative_to(ROOT)}")
        print("--write: EN/HU inbound mirrors regenerated; re-run without --write. "
              "SKELETON/CROSS-REFS are not rewritten; review changed metadata and update the bilingual ledger.")

    if findings:
        print(f"{len(findings)} finding(s):")
        for f in findings:
            print("  -", f)
        sys.exit(1)
    print(f"clean: {len(nums)} units, {len(tr_files)} translated; layers 1-11 "
          f"(prose/dangling/inbound/master/SKELETON/CROSS-REFS/GLOSSARY/schema/"
          f"translation/Hungarian-refs/source-hashes) all consistent. "
          "Mechanical consistency does not certify semantic equivalence or native proofreading.")


if __name__ == "__main__":
    main()

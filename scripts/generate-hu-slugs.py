#!/usr/bin/env python3
"""Generate the Hungarian slug crosswalk for the public site.

Reads every article translation in translation/, takes the Hungarian title
from the body's first heading ("## N. cikk — Cím"), and writes
site/src/lib/slugs-hu.json mapping the English file id (the repo filename,
which the site's content layer uses as the collection id) to a Hungarian
URL slug: "<NN>-<cim-ekezetek-nelkul>".

URL stability rule: existing crosswalk entries are NEVER overwritten.
If a title changes and would produce a different slug, the stored slug wins
and a warning is printed — public URLs must not drift. Delete an entry by
hand (pre-launch only) if a slug must genuinely change.

The preamble has no standalone page and is excluded.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSLATION = ROOT / "translation"
OUT = ROOT / "site" / "src" / "lib" / "slugs-hu.json"

ACCENTS = str.maketrans(
    "áéíóöőúüűÁÉÍÓÖŐÚÜŰ",
    "aeiooouuuAEIOOOUUU",
)


def slugify(title: str) -> str:
    s = title.translate(ACCENTS).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def hu_title(path: Path) -> str:
    body = path.read_text(encoding="utf-8")
    # first markdown heading after the frontmatter
    m = re.search(r"^#{1,6}\s+(.+?)\s*$", body.split("---", 2)[-1], re.M)
    if not m:
        sys.exit(f"ERROR: no heading found in {path.name}")
    head = m.group(1)
    parts = head.split("—")
    return (parts[1] if len(parts) > 1 else parts[0]).strip()


def main() -> None:
    existing: dict[str, str] = {}
    if OUT.exists():
        existing = json.loads(OUT.read_text(encoding="utf-8"))

    files = sorted(
        p for p in TRANSLATION.glob("[0-9]*.md") if not p.stem.startswith("00-")
    )
    if not files:
        sys.exit("ERROR: no translation files found")

    crosswalk: dict[str, str] = {}
    fresh, kept, drifted = 0, 0, 0
    for p in files:
        file_id = p.stem                      # e.g. 48-president-status-and-election
        nn = file_id.split("-", 1)[0]         # zero-padded number prefix
        computed = f"{nn}-{slugify(hu_title(p))}"
        if file_id in existing:
            crosswalk[file_id] = existing[file_id]
            kept += 1
            if existing[file_id] != computed:
                drifted += 1
                print(f"KEPT (title drifted): {file_id}\n"
                      f"  stored:   {existing[file_id]}\n"
                      f"  computed: {computed}")
        else:
            crosswalk[file_id] = computed
            fresh += 1

    # entries whose source file vanished (renumbering etc.) — surface, keep out
    for stale in sorted(set(existing) - {p.stem for p in files}):
        print(f"DROPPED (no source file): {stale} → {existing[stale]}")

    OUT.write_text(
        json.dumps(crosswalk, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"\n{OUT.relative_to(ROOT)}: {len(crosswalk)} entries "
          f"({fresh} new, {kept} kept, {drifted} drifted)")

    # readable crosswalk for review
    for file_id, slug in sorted(crosswalk.items()):
        print(f"  {file_id}  →  {slug}")


if __name__ == "__main__":
    main()

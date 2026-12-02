"""Draw the responsive Europe map and the self-contained editorial SVG from one release."""
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "site/src/data"

# A few landmarks keep the print figure legible. Every score is available in the HTML table.
LABELS = {
    "IS": ("Izland", "Iceland", 101, 152), "GB": ("Egyesült Királyság", "United Kingdom", 104, 268),
    "FR": ("Franciaország", "France", 225, 480), "PL": ("Lengyelország", "Poland", 435, 377),
    "FI": ("Finnország", "Finland", 470, 170), "UA": ("Ukrajna", "Ukraine", 576, 389),
    "RU": ("Oroszország", "Russia", 678, 211), "TR": ("Törökország", "Türkiye", 663, 571),
}

COPY = {
    "hu": ("A magyar tervezet európai összevetésben",
           "Az egyező válaszok aránya az egyes országok alkotmányos szabályaival összevetve.",
           "Egyezés az összevethető válaszok között", "Magyarország · a tervezet", "Nincs összevethető adat",
           "Tervezet", "korábbi ellenőrzött változat", "Térképalap", "Vizsgált országok"),
    "en": ("The Hungarian draft across Europe",
           "How often each country’s constitutional provisions agree with the draft on comparable items.",
           "Agreement on comparable answers", "Hungary · draft origin", "No comparable data",
           "Draft", "previously reviewed edition", "Boundaries", "Countries scored"),
}

INK, MUTED, PAPER = "#253b30", "#526257", "#faf9f5"


def pct(row, hu):
    value = f"{100 * row['matches'] / row['observed']:.1f}"
    return (value.replace(".", ",") if hu else value) + "%"


def shade(row, style):
    if row is None:
        return style["context"]
    if row["status"] == "origin":
        return "url(#origin)"
    if row["status"] != "scored":
        return "url(#missing)"
    # The exact ratio assigns the band, including a score on a band edge.
    return next(b["color"] for b in reversed(style["bins"])
                if 100 * row["matches"] >= b["min"] * row["observed"])


def text(x, y, content, size, *, color=INK, anchor="start", weight=400, serif=False):
    family = "Georgia,DejaVu Serif,serif" if serif else "Arial,DejaVu Sans,sans-serif"
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>')


def scene(geo, europe, style, lang):
    rows = {r["code"]: r for r in europe["countries"]}
    shapes = {r["code"]: r for r in geo["countries"]}
    if rows.keys() - shapes.keys():
        raise ValueError(f"Missing European geometries: {sorted(rows.keys() - shapes.keys())}")
    defs = [
        f'<pattern id="origin" width="5" height="5" patternUnits="userSpaceOnUse">'
        f'<rect width="5" height="5" fill="{style["origin"]}"/>'
        '<path d="M-1 1l2-2M0 5l5-5m-1 6l2-2" stroke="#655c3f" stroke-width="1.25"/></pattern>',
        f'<pattern id="missing" width="3" height="3" patternUnits="userSpaceOnUse">'
        f'<rect width="3" height="3" fill="{style["missing"]}"/><circle cx="1" cy="1" r=".5" fill="#615f56"/></pattern>',
    ]
    paint, pins = [], []
    for code, country in shapes.items():
        defs.append(f'<path id="s-{code}" fill-rule="evenodd" d="{country["path"]}"/>')
    for code, country in shapes.items():
        if code == "AX":  # Åland is part of Finland.
            continue
        parts = f'<use href="#s-{code}" xlink:href="#s-{code}"/>'
        if code == "FI" and "AX" in shapes:
            parts += '<use href="#s-AX" xlink:href="#s-AX"/>'
        dot = f'cx="{country["cx"]}" cy="{country["cy"]}"'
        hit = parts + (f'<circle {dot} r="5.2"/>' if code in style["markerCodes"] else "")
        defs.append(f'<g id="hit-{code}">{hit}</g>')
        color = shade(rows.get(code), style)
        paint.append(f'<g fill="{color}" stroke="{PAPER}" stroke-width=".75" stroke-linejoin="round">{parts}</g>')
        if code in style["markerCodes"]:
            pins.append(f'<circle {dot} r="3.1" fill="{color}" stroke="{INK}" stroke-width=".7"/>')
    marks = [f'<rect width="100%" height="100%" fill="{style["water"]}"/>', *paint, *pins]
    marks.append('<path d="M127 282L168 300L191 324" fill="none" stroke="#66766c" stroke-width=".8"/>')
    for code, (hu_name, en_name, x, y) in LABELS.items():
        row = rows[code]
        if row["status"] != "scored":
            continue
        outside = code in {"IS", "GB"}
        color = "#14251c" if outside or shade(row, style) not in [b["color"] for b in style["bins"][-2:]] else "#ffffff"
        marks.append(text(x, y, hu_name if lang == "hu" else en_name, 12.5, color=color, anchor="middle", weight=600))
        marks.append(text(x, y + 15, pct(row, lang == "hu"), 12, color=color, anchor="middle"))
    return "<defs>" + "".join(defs) + "</defs>", "".join(marks)


def svg(width, height, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img" aria-labelledby="title description">\n<title id="title">{escape(title)}</title>'
            f'<desc id="description">{escape(desc)}</desc>\n{body}\n</svg>\n')


def figures(release, fresh, geo, style, lang):
    title, subtitle, key, origin, missing, draft, stale, boundaries, scored = COPY[lang]
    europe = release["europe"]
    count = sum(row["status"] == "scored" for row in europe["countries"])
    year = europe["ccpYear"]
    edition = release["releaseDate"]
    meta = f"{draft} · {edition}" + ("" if fresh else f" ({stale})")
    desc = f"{subtitle} {scored}: {count}. {meta}. CCP v5 · {year}."
    _, _, w, h = geo["viewBox"]
    defs, marks = scene(geo, europe, style, lang)
    plot = svg(w, h, title, desc, defs + marks)
    width, margin, top = w + 80, 40, 106
    bottom = top + h
    height = bottom + 217
    art = [defs, f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
           text(margin, 52, title, 36, serif=True),
           text(margin + 1, 82, subtitle, 16, color=MUTED),
           f'<svg x="{margin}" y="{top}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{marks}</svg>',
           text(margin, bottom + 34, key, 17, weight=600)]
    step = 76
    for i, band in enumerate(style["bins"]):
        x = margin + i * step
        art.append(f'<rect x="{x}" y="{bottom+49}" width="{step-1}" height="12" fill="{band["color"]}"/>')
        label = ("<" + str(style["bins"][1]["min"]) if i == 0 else
                 (str(band["min"]) + "–<" + str(style["bins"][i+1]["min"]) if i+1 < len(style["bins"])
                  else "≥" + str(band["min"]))) + "%"
        art.append(text(x + step / 2, bottom + 81, label, 13, anchor="middle"))
    special = [(bottom + 23, "url(#origin)", origin), (bottom + 49, "url(#missing)", missing),
               (bottom + 75, style["context"], "Az összevetésen kívül" if lang == "hu" else "Outside the comparison")]
    for y, fill, label in special:
        art += [f'<rect x="544" y="{y}" width="20" height="13" fill="{fill}" stroke="#766f60" stroke-width=".6"/>',
                text(575, y + 12, label, 14)]
    art += [f'<path d="M{margin} {bottom+101}h{w}" stroke="#ced1c5"/>',
            text(margin, bottom + 126, f"{meta}     ·     {scored}: {count}", 15),
            text(margin, bottom + 149, (f"A {year}-as adatsor több országnál korábbi szöveg alapján készült." if lang == "hu" else
                f"The {year} records carry forward earlier constitutional editions for some countries."), 13, color=MUTED),
            text(margin, bottom + 172, f"Z. Elkins & T. Ginsburg · Comparative Constitutions Project v5 (2025) · {year}", 13, color=MUTED),
            text(margin, bottom + 192, f"{boundaries}: Natural Earth v5.1.1     ·     amialkotmanyunk.hu", 13, color=MUTED)]
    return plot, svg(width, height, title, desc, "".join(art))


def export_maps(release_path, status_path):
    release = json.loads(release_path.read_text())
    fresh = json.loads(status_path.read_text())["current"]
    geo = json.loads((ASSETS / "europe-geography.json").read_text())
    style = json.loads((ASSETS / "europe-style.json").read_text())
    folder = release_path.parent.parent / "maps"
    folder.mkdir(parents=True, exist_ok=True)
    needs_raster = False
    for lang in COPY:
        plot, publication = figures(release, fresh, geo, style, lang)
        for name, content in [(f"europe-plot-{lang}", plot), (f"europe-{lang}", publication)]:
            path = folder / (name + ".svg")
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder, delete=False) as handle:
                    handle.write(content)
                    os.chmod(handle.name, 0o644)
                Path(handle.name).replace(path)
                if name == f"europe-{lang}":
                    # Keep an obsolete raster out of an SVG-only research checkout.
                    path.with_suffix(".png").unlink(missing_ok=True)
        needs_raster |= not (folder / f"europe-{lang}.png").exists()
    node = shutil.which("node")
    if needs_raster and node and (ROOT / "site/node_modules/sharp").is_dir():
        subprocess.run([node, str(ROOT / "site/scripts/export-map-png.mjs"), str(folder)], check=True)

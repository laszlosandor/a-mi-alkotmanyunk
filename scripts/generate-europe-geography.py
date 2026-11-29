#!/usr/bin/env python3
"""Build the static SVG geometry for the European country comparison.

The input is Natural Earth Admin 0 Countries, 1:10m, version 5.1.1 (public
domain). The Germany boundary variant includes Kosovo and assigns Crimea to
Ukraine. Overseas parts are clipped to the map frame. No network, GIS library
or source archive is necessary for the site build.

To regenerate, download SOURCE to ne_10m_admin_0_countries_deu.zip, then run
    uv run --script scripts/generate-europe-geography.py ne_10m_admin_0_countries_deu.zip
"""
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyproj==3.7.2", "pyshp==2.3.1", "shapely==2.1.2"]
# ///
import argparse
import hashlib
import json
from pathlib import Path

import shapefile
import shapely
from pyproj import Transformer
from shapely.geometry import Point, box, shape


SOURCE = "https://naturalearth.s3.amazonaws.com/5.1.1/10m_cultural/ne_10m_admin_0_countries_deu.zip"
SHA256 = "125fc4b1f425926b8bd22dce23af6f9f873543c2fe330915ccbe0aa7fa21ff82"
OUTPUT = Path(__file__).resolve().parents[1] / "site/src/data/europe-geography.json"
# ETRS89 / Lambert Azimuthal Equal Area Europe, east and north in metres.
WEST, SOUTH, EAST, NORTH = 2_380_000, 1_240_000, 7_420_000, 5_560_000
METRES_PER_UNIT = 6_000
VIEWBOX = [0, 0, (EAST - WEST) // METRES_PER_UNIT, (NORTH - SOUTH) // METRES_PER_UNIT]
PROJECT = Transformer.from_crs("EPSG:4326", "EPSG:3035", always_xy=True)
FRAME = box(WEST, SOUTH, EAST, NORTH)
# This larger geographic window prevents remote and antimeridian components
# (in particular Russia and France) from wrapping around the projection.
WINDOW = box(-52, 23, 86, 78)


def polygons(geometry):
    if geometry.is_empty:
        return []
    if geometry.geom_type == "Polygon":
        return [geometry]
    if geometry.geom_type in {"GeometryCollection", "MultiPolygon"}:
        return [part for child in geometry.geoms for part in polygons(child)]
    return []


def coordinate(x, y):
    return round((x - WEST) / METRES_PER_UNIT, 2), round((NORTH - y) / METRES_PER_UNIT, 2)


def svg_ring(ring, precision):
    def number(value):
        formatted = f"{value:g}"
        return formatted.replace("0.", ".", 1) if 0 < abs(value) < 1 else formatted

    points = []
    for x, y in ring.coords[:-1]:
        px, py = coordinate(x, y)
        pair = round(px, precision), round(py, precision)
        if not points or points[-1] != pair:
            points.append(pair)
    if len(set(points)) < 3:
        return ""
    # Small relative deltas encode more compactly than repeated map coordinates.
    x, y = points[0]
    moves = []
    for next_x, next_y in points[1:]:
        moves.extend((number(round(next_x - x, precision)), number(round(next_y - y, precision))))
        x, y = next_x, next_y
    deltas = " ".join(moves).replace(" -", "-")
    return f"M{points[0][0]:g},{points[0][1]:g}l{deltas}Z"


def build(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA256:
        raise ValueError(f"Expected the pinned 5.1.1 archive from {SOURCE}")

    geometries, labels = {}, {}
    with shapefile.Reader(str(archive), encoding="utf-8") as reader:
        fields = ["ADM0_A3", "ISO_A2_EH", "LABEL_X", "LABEL_Y"]
        for feature in reader.iterShapeRecords(bbox=WINDOW.bounds, fields=fields):
            geometry = shape(feature.shape.__geo_interface__)
            # Intersect with the large geographic window before projecting, then
            # with the exact rectangular frame in the projected coordinates.
            if not geometry.is_valid:
                geometry = shapely.make_valid(geometry)
            geometry = geometry.intersection(WINDOW)
            geometry = shapely.transform(geometry, PROJECT.transform, interleaved=False)
            pieces = polygons(geometry.intersection(FRAME))
            if not pieces:
                continue
            record = feature.record
            code = record.ISO_A2_EH  # Correctly carries FR, NO and XK.
            if record.ADM0_A3 in {"ESB", "WSB"}:
                code = "GB"  # UK sovereign base areas in Cyprus.
            if not (len(code) == 2 and code.isalpha() and code.isupper()):
                raise ValueError(f"No country code for {record.ADM0_A3}")
            geometries.setdefault(code, []).extend(pieces)
            if record.ADM0_A3 not in {"ESB", "WSB"}:
                labels[code] = Point(PROJECT.transform(record.LABEL_X, record.LABEL_Y))

    codes = sorted(geometries)
    shapes = [shapely.union_all(geometries[code]) for code in codes]
    # Simplify shared borders together, so adjacent countries use the same
    # vertices. This step also simplifies the much more detailed coastlines.
    simplified = shapely.coverage_simplify(shapes, tolerance=6_000)
    countries = []
    for code, geometry in zip(codes, simplified):
        parts = sorted(polygons(geometry), key=lambda p: -p.area)
        largest = parts[0]
        label = labels[code]
        if not largest.covers(label):
            label = largest.representative_point()
        cx, cy = coordinate(label.x, label.y)
        # Keep every country's main polygon, including Vatican City. Offshore
        # islets with less than half a square map unit disappear at this scale.
        rings = []
        for part in parts:
            if part is not largest and part.area < 0.5 * METRES_PER_UNIT ** 2:
                continue
            precision = 2 if part.area < METRES_PER_UNIT ** 2 else 1
            rings.append(svg_ring(part.exterior, precision))
            rings.extend(svg_ring(ring, precision) for ring in part.interiors)
        path = "".join(rings)
        if not path:
            raise ValueError(f"Empty SVG path for {code}")
        countries.append({"code": code, "path": path, "cx": cx, "cy": cy})
    return {
        "viewBox": VIEWBOX,
        "countries": countries,
        "attribution": {
            "source": "Natural Earth Admin 0 Countries, 1:10m, v5.1.1 (Germany boundary variant)",
            "url": SOURCE,
            "license": "Public domain",
            "licenseUrl": "https://www.naturalearthdata.com/about/terms-of-use/",
            "projection": "ETRS89 / LAEA Europe (EPSG:3035)",
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    result = build(args.archive)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")

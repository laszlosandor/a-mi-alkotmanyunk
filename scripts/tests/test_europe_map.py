import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from europe_map import ASSETS, ROOT, export_maps, figures

NS = {"svg": "http://www.w3.org/2000/svg"}


class MapTests(unittest.TestCase):
    def test_bands_coverage_and_refresh_in_both_formats(self):
        release = json.loads((ROOT / "site/public/data/alignment.json").read_text())
        geo = json.loads((ASSETS / "europe-geography.json").read_text())
        style = json.loads((ASSETS / "europe-style.json").read_text())
        rows = {r["code"]: r for r in release["europe"]["countries"]}
        uk = rows["GB"]
        # The UK is labelled on both graphics. An exact band edge tests both fill and label.
        uk.update(matches=3, observed=4, agreement=.75)
        for lang in ("hu", "en"):
            for drawing in figures(release, False, geo, style, lang):
                tree = ET.fromstring(drawing)
                self.assertIn("75,0%" if lang == "hu" else "75.0%", list(tree.itertext()))
                for code in rows:
                    self.assertIsNotNone(tree.find(f".//svg:defs/svg:g[@id='hit-{code}']", NS))
                def colour(code):
                    parent = tree.find(f".//svg:g[@fill]/svg:use[@href='#s-{code}']/..", NS)
                    return parent.get("fill")
                self.assertEqual(colour("GB"), style["bins"][-1]["color"])
                self.assertEqual(colour("HU"), "url(#origin)")
                self.assertEqual(colour("VA"), "url(#missing)")
                self.assertEqual(colour("SM"), "url(#missing)")
                self.assertIn("korábbi" if lang == "hu" else "previously reviewed", tree.find("svg:desc", NS).text)

    def test_export_maps_writes_world_readable_svgs(self):
        with tempfile.TemporaryDirectory() as tmp:
            public = Path(tmp) / "public"
            data_dir = public / "data"
            data_dir.mkdir(parents=True)
            shutil.copy2(ROOT / "site/public/data/alignment.json", data_dir / "alignment.json")
            # The real status file is generated and gitignored; a clean checkout has none.
            (data_dir / "alignment-status.json").write_text(json.dumps(
                {"current": True, "changedArticles": [], "inputsChanged": False, "changedInputs": []}))
            export_maps(data_dir / "alignment.json", data_dir / "alignment-status.json")
            maps = public / "maps"
            self.assertEqual((maps / "europe-hu.svg").stat().st_mode & 0o777, 0o644)
            self.assertEqual((maps / "europe-plot-en.svg").stat().st_mode & 0o777, 0o644)

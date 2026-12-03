"""Mutation tests use disposable full-repository content fixtures; never modify live prose."""

import importlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from constitution_tools import load_units, prose_references
from bilingual_revisions import LEDGER_PATH, pair_record
assembler = importlib.import_module("assemble-constitution")


class ReferenceGrammarTests(unittest.TestCase):
    def test_hungarian_shared_noun_lists_and_ranges(self):
        samples = {
            "a 88., 89., 90. és 91. cikk": {"88", "89", "90", "91"},
            "a 92. és a 93. cikk rendelkezik": {"92", "93"},
            "a 66. és 67. cikkben": {"66", "67"},
            "a 88–91. cikk": {"88", "89", "90", "91"},
            "a 88.–91. cikkek": {"88", "89", "90", "91"},
            "a 88., 89. vagy a 90. cikk alapján": {"88", "89", "90"},
            "a 24. cikk (3) bekezdésének (a) pontja": {"24"},
            "a 66. cikkben és a 68. cikk alapján": {"66", "68"},
        }
        for text, expected in samples.items():
            with self.subTest(text=text):
                self.assertEqual(prose_references(text, "hu"), expected)

    def test_english_lists_ranges_and_paragraphs(self):
        self.assertEqual(prose_references("Articles 88–91 and Article 24(3)(a)"), {"88", "89", "90", "91", "24"})
        self.assertEqual(prose_references("Articles 1, 2, and 3; Articles 4 to 6"), {"1", "2", "3", "4", "5", "6"})

    def test_headings_self_references_and_paragraphs_are_excluded(self):
        self.assertEqual(prose_references("## 24. cikk — Cím\n(1) a 24. cikk (3) bekezdése", "hu", "24"), set())
        self.assertEqual(prose_references("## Article 24 — Title\n(1) Article 24(3)", "en", "24"), set())
        self.assertEqual(prose_references("(1) thirty days; 300 members; (a) a list"), set())


class ReleaseMutationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seed_temp = tempfile.TemporaryDirectory()
        cls.seed = Path(cls.seed_temp.name)
        for name in ("articles", "translation"):
            shutil.copytree(ROOT / name, cls.seed / name)
        (cls.seed / "research").mkdir()
        for name in ("SKELETON.md", "CROSS-REFS.md", "GLOSSARY.md"):
            shutil.copy2(ROOT / "research" / name, cls.seed / "research" / name)
        cls.generate_masters(cls.seed)
        en, hu = load_units(cls.seed / "articles"), load_units(cls.seed / "translation")
        # Synthetic test records acknowledge only this fixture, not the actual draft.
        ledger = {"schema_version": 1, "units": {unit: {"revisions": [
            pair_record(cls.seed, unit, en[unit], hu[unit], "baseline-import", "Test fixture", "Synthetic mutation-test baseline; no semantic review")
        ]} for unit in en}}
        (cls.seed / LEDGER_PATH).write_text(json.dumps(ledger), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.seed_temp.cleanup()

    @staticmethod
    def generate_masters(root):
        for hu, name in ((False, "constitution.md"), (True, "alkotmany.md")):
            (root / name).write_text(assembler.render_master(root, hu), encoding="utf-8")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "draft"
        shutil.copytree(self.seed, self.root)

    def check(self):
        return subprocess.run([sys.executable, str(ROOT / "scripts/check-cross-refs.py"), "--root", str(self.root)], text=True, capture_output=True)

    def assert_fails_with(self, expected):
        result = self.check()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(expected, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stdout + result.stderr)

    def article(self, language, unit="01"):
        return next((self.root / language).glob(unit + "-*.md"))

    def test_complete_current_fixture_passes_without_writes(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*.md")}
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(before, {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*.md")})

    def test_missing_hungarian_unit_fails(self):
        self.article("translation").unlink()
        self.assert_fails_with("translation: missing units 1")

    def test_missing_english_preamble_fails(self):
        self.article("articles", "00").unlink()
        self.assert_fails_with("articles: missing units Preamble")

    def test_duplicate_english_unit_fails(self):
        shutil.copy2(self.article("articles"), self.root / "articles/01-duplicate.md")
        self.assert_fails_with("duplicate article 1")

    def test_duplicate_hungarian_unit_fails(self):
        shutil.copy2(self.article("translation"), self.root / "translation/01-duplicate.md")
        self.assert_fails_with("duplicate article 1")

    def test_wrong_extra_unit_fails(self):
        path = self.root / "articles/102-extra.md"
        path.write_text(self.article("articles").read_text().replace("article: 1\n", "article: 102\n", 1))
        self.assert_fails_with("unexpected article '102'")

    def test_master_content_changes_fail_in_both_languages(self):
        for name in ("constitution.md", "alkotmany.md"):
            with self.subTest(master=name):
                path = self.root / name
                original = path.read_text(encoding="utf-8")
                path.write_text(original + "\nA spurious extra paragraph.\n", encoding="utf-8")
                self.assert_fails_with(name + ": differs from complete generated content")
                path.write_text(original, encoding="utf-8")

    def test_wrong_hungarian_prose_reference_fails(self):
        path = self.article("translation", "24")
        path.write_text(path.read_text(encoding="utf-8").replace("7. cikk", "99. cikk"), encoding="utf-8")
        self.assert_fails_with("Hungarian prose refs ['13', '21', '9', '99'] != frontmatter ['13', '21', '7', '9']")

    def test_hungarian_reference_metadata_must_mirror_english(self):
        path = self.article("translation")
        path.write_text(path.read_text(encoding="utf-8").replace("referenced_by_articles: []", "referenced_by_articles: [2]"), encoding="utf-8")
        self.assert_fails_with("reference metadata does not mirror English")

    def test_changed_english_body_same_status_fails_even_after_assembly(self):
        path = self.article("articles")
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace("is an independent,", "is a dependent,"), encoding="utf-8")
        self.generate_masters(self.root)
        self.assert_fails_with("Article 1: EN source/body hashes differ")

    def test_changed_hungarian_body_fails_even_after_assembly(self):
        path = self.article("translation")
        path.write_text(path.read_text(encoding="utf-8").replace("független,", "függő,"), encoding="utf-8")
        self.generate_masters(self.root)
        self.assert_fails_with("Article 1: HU source/body hashes differ")

    def test_missing_ledger_fails(self):
        (self.root / LEDGER_PATH).unlink()
        self.assert_fails_with("invalid or missing ledger")

    def record(self, kind):
        return subprocess.run([sys.executable, str(ROOT / "scripts/bilingual_revisions.py"), "--root", str(self.root),
            "record", "--article", "1", "--kind", kind, "--reviewer", "Synthetic test reviewer",
            "--note", "Test helper only; does not review real project prose"], text=True, capture_output=True)

    def test_record_helper_appends_exact_pair_and_preserves_history(self):
        path = self.article("articles")
        path.write_text(path.read_text(encoding="utf-8").replace("foundational,", "foundational and tested,"), encoding="utf-8")
        ledger_path = self.root / LEDGER_PATH
        before = json.loads(ledger_path.read_text())["units"]["1"]["revisions"]
        result = self.record("metadata-review")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        after = json.loads(ledger_path.read_text())["units"]["1"]["revisions"]
        self.assertEqual(after[:-1], before)
        self.assertEqual(len(after), 2)
        self.assertEqual(after[-1]["kind"], "metadata-review")
        self.assertEqual(self.check().returncode, 0)

    def test_metadata_review_refuses_body_changes_atomically(self):
        path = self.article("articles")
        path.write_text(path.read_text(encoding="utf-8") + "\nChanged body.\n", encoding="utf-8")
        ledger_path = self.root / LEDGER_PATH
        before = ledger_path.read_bytes()
        result = self.record("metadata-review")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("body changed", result.stderr)
        self.assertEqual(ledger_path.read_bytes(), before)

    def test_generate_sources_check_detects_drift_without_writing(self):
        sources_path = self.root / "SOURCES.md"
        shutil.copy2(ROOT / "SOURCES.md", sources_path)
        clean = subprocess.run([sys.executable, str(ROOT / "scripts/generate-sources.py"), "--check", "--root", str(self.root)], text=True, capture_output=True)
        self.assertEqual(clean.returncode, 0, clean.stdout + clean.stderr)
        sources_path.write_text("# Drifted\n", encoding="utf-8")
        drifted = subprocess.run([sys.executable, str(ROOT / "scripts/generate-sources.py"), "--check", "--root", str(self.root)], text=True, capture_output=True)
        self.assertNotEqual(drifted.returncode, 0)
        self.assertEqual(sources_path.read_text(encoding="utf-8"), "# Drifted\n")

    def test_companion_refs_ignores_external_foreign_links_and_flags_bad_domestic_refs(self):
        tartalom = self.root / "tartalom"
        tartalom.mkdir()
        (tartalom / "sample.md").write_text(
            "Lásd a 24. cikk (6) bekezdését és [az olasz alkotmány 139. cikkét]"
            "(https://www.constituteproject.org/constitution/Italy_2020?lang=en) "
            "vagy [a portugál alkotmány 32. cikk (8) bekezdését]"
            "(https://www.constituteproject.org/constitution/Portugal_2005?lang=en).\n",
            encoding="utf-8",
        )
        ok = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check-companion-refs.py"), "--root", str(self.root)],
            text=True, capture_output=True,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

        (tartalom / "sample.md").write_text(
            "Hibás hivatkozás: 102. cikk és 24. cikk (99) bekezdés.\n",
            encoding="utf-8",
        )
        bad = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check-companion-refs.py"), "--root", str(self.root)],
            text=True, capture_output=True,
        )
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("no Article 102", bad.stdout)
        self.assertIn("Article 24 has no paragraph (99)", bad.stdout)


if __name__ == "__main__":
    unittest.main()

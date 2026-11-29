import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import alignment_release as release
from peer_alignment import binary_answer


class HarmonizationTests(unittest.TestCase):
    def test_codebook_specific_yes_no_and_unresolved(self):
        self.assertEqual(binary_answer("lhelsys", "2"), 1)  # mixed electoral system
        self.assertEqual(binary_answer("lhelsys", "4"), 0)
        self.assertEqual(binary_answer("strike", "2"), 1)  # qualified guarantee
        self.assertEqual(binary_answer("marriage", "3"), 0)
        self.assertEqual(binary_answer("presinoc", "98"), 0)  # written guarantee absent
        self.assertIsNone(binary_answer("citdep", "98"))  # includes a separate explicit denial code
        self.assertIsNone(binary_answer("langprot", "3"))  # neutrality is a separate answer
        self.assertIsNone(binary_answer("atgen", "99"))
        self.assertIsNone(binary_answer("achighed", ""))
        self.assertEqual(binary_answer("strike", "2", harmonized=False), 0)


class ArticleQuestionTests(unittest.TestCase):
    def test_citations_separate_paragraphs_and_articles(self):
        self.assertEqual(release.article_links("42(4)(b),69(3)"), {"42", "69"})
        self.assertEqual(release.article_links("96(2)-(4)"), {"96"})
        self.assertEqual(release.article_links("98-101"), {"98", "99", "100", "101"})
        self.assertEqual(release.article_links("Preamble,5(2),5(5)"), {"Preamble", "5"})
        self.assertEqual(release.article_links("52(2),(4)"), {"52"})
        self.assertEqual(release.article_links("Part"), set())

    def test_question_shares_count_weights_and_reject_ambiguous_or_sparse_evidence(self):
        weights = {"A": 3, "B": 1, "C": 1, "D": 1}
        peers = [{"name": name, "weight": weight} for name, weight in weights.items()]
        article_rows = [
            ("feature", "yn", "2", "14"), ("both", "yn", "1", "14,15"),
            ("thin", "yn", "1", "14"), ("absent", "yn", "2", ""),
            ("options", "multi", "1", "14"),
        ]
        coding = [dict(zip(("variable", "kind", "value", "article"), row)) for row in article_rows]
        labels = {(var, "*"): {"labelHu": var, "labelEn": var} for var, *_ in article_rows}
        items = [(var, kind, var, {}) for var, kind, *_ in article_rows]
        draft = dict.fromkeys((row[0] for row in article_rows), 1)
        draft["feature"] = 0
        compare = {"A": (0, None), "B": (1, 1), "C": (None, 1), "D": (None, None)}
        table = {key: {"feature": f, "thin": t} for key, (f, t) in compare.items()}
        result = release.article_results(coding, items, draft, table, peers, labels)
        article = result["14"]
        self.assertEqual(article["omitted"], 3)
        self.assertEqual(result["15"]["omitted"], 1)
        self.assertEqual([q["id"] for q in article["questions"]], ["feature"])
        q = article["questions"][0]
        self.assertEqual((q["matching"], q["observed"], q["agreement"], q["answerEn"]), (1, 2, 0.75, "No"))


class EuropeanMapTests(unittest.TestCase):
    def test_map_coverage_and_unweighted_counts_agree_with_public_ranked_rows(self):
        data = release.read_json(release.RELEASE)
        europe = data["europe"]
        self.assertEqual(europe["items"], data["summary"]["items"])
        self.assertEqual(europe["ccpYear"], data["ccpYear"])
        ranked = {r["code"]: r for r in data["countries"] if r["rank"] is not None}
        rows = {r["code"]: r for r in europe["countries"]}
        self.assertEqual(len(rows), len(europe["countries"]))
        self.assertEqual(set(rows), set(release.EUROPE))
        for code, row in rows.items():
            with self.subTest(code=code):
                if row["status"] == "scored":
                    self.assertGreater(row["observed"], 0)
                    self.assertEqual(row["observed"] + row["missing"], europe["items"])
                    self.assertAlmostEqual(row["matches"] / row["observed"], row["agreement"])
                    self.assertIsInstance(row["codedYear"], int)
                    expected = ranked.get(code)
                    if expected is not None:
                        for key in ("matches", "observed", "missing", "agreement", "imputed"):
                            self.assertEqual(row[key], expected[key])
                else:
                    self.assertIsNone(row["agreement"])

    def test_origin_missing_row_uncoded_event_and_imputed_source_are_distinct(self):
        names = {"HU": "Hungary", "VA": "Holy See", "SM": "San Marino", "AD": "Andorra", "GB": "United Kingdom"}
        raw = {"Hungary": {}, "Holy See": {},
               "San Marino": {"coding_available": "0", "coding_imputed": "0", "evntyear": "1958"},
               "Andorra": {"coding_available": "1", "coding_imputed": "0", "evntyear": "1993"},
               "United Kingdom": {"coding_available": "0", "coding_imputed": "1", "imputed_evntyear": "1972",
                                  "evntyear": "2013"}}
        table = {"San Marino": {}, "Andorra": {"a": 0}, "United Kingdom": {"a": 1, "b": None}}
        with patch.dict(release.EUROPE, names, clear=True):
            result = release.european_results({"a": 1, "b": 0}, table, raw)
        rows = {r["code"]: r for r in result["countries"]}
        self.assertEqual(rows["HU"]["status"], "origin")
        self.assertEqual(rows["VA"]["status"], "no-record")
        self.assertEqual((rows["SM"]["status"], rows["SM"]["observed"], rows["SM"]["codedYear"]),
                         ("no-comparable", 0, None))
        self.assertEqual((rows["AD"]["agreement"], rows["AD"]["codedYear"]), (0, 1993))
        self.assertEqual((rows["GB"]["agreement"], rows["GB"]["observed"], rows["GB"]["codedYear"],
                          rows["GB"]["eventYear"], rows["GB"]["imputed"]), (1, 1, 1972, 2013, True))


class FreshnessTests(unittest.TestCase):
    def test_guard_requires_a_scoped_review_or_explicit_deferral_and_checks_artifact(self):
        inputs = {"weights": "known"}
        texts = dict.fromkeys(release.EXPECTED_UNITS, "original")
        snapshot = {"example": "derived counts only"}
        ledger = {"inputs": dict(inputs), "texts": dict(texts), "textReviews": [],
                  "releaseDigest": release.digest(snapshot)}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            release.write_json(path / "release", snapshot)
            release.write_json(path / "ledger", ledger)
            with patch.multiple(release, RELEASE=path / "release", LEDGER=path / "ledger", STATUS=path / "status"), \
                    patch.object(release, "input_hashes", return_value=inputs), \
                    patch.object(release, "text_hashes", return_value=texts), \
                    patch("europe_map.export_maps") as export_maps:
                def cli(*args):
                    with patch.object(sys, "argv", ["alignment_release.py", *args]):
                        return release.main()

                self.assertEqual(cli("status", "--guard"), 0)
                export_maps.assert_called_once_with(path / "release", path / "status")
                texts["42"] = "amended"
                with self.assertRaisesRegex(ValueError, "Review unchanged"):
                    cli("status", "--guard")
                status = json.loads((path / "status").read_text())
                self.assertFalse(status["current"])
                self.assertEqual(status["changedArticles"], ["42"])
                cli("defer", "--note", "Assessment pending", "--date", "2026-11-24")
                self.assertEqual(cli("status", "--guard"), 0)
                self.assertFalse(json.loads((path / "status").read_text())["current"])
                texts["42"] = "amended-again"
                with self.assertRaisesRegex(ValueError, "Review unchanged"):
                    cli("status", "--guard")
                cli("review-text", "--article", "42", "--date", "2026-11-24", "--note", "Inspected paired wording and coding.")
                self.assertEqual(cli("status", "--strict"), 0)
                inputs["weights"] = "changed"
                with self.assertRaisesRegex(ValueError, "Scoring inputs changed"):
                    cli("review-text", "--article", "42", "--date", "2026-11-24", "--note", "Checked.")
                release.write_json(path / "release", {"example": "accidental edit"})
                with self.assertRaisesRegex(ValueError, "differs from the recorded release"):
                    cli("status")


if __name__ == "__main__":
    unittest.main()

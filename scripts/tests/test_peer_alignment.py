import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from peer_alignment import agreement, build_items, majority, weighted_mean
from ranked_peers import load_weights


class MultipleAnswerTests(unittest.TestCase):
    def test_unanswered_options_do_not_count_as_observed_absences(self):
        header = ["q_1", "q_2", "q_97", "q_98", "q_99"]
        coding = [{"variable": "q", "kind": "multi", "value": "1 2"}]
        cells = {
            "answered": ["1", "0", "0", "0", "0"],
            "silent": ["0", "0", "0", "1", "0"],
            "inapplicable": ["99"] * 5,
            "explicit_skip": ["0", "0", "0", "0", "1"],
            "undetermined": ["0", "0", "1", "0", "0"],
            "blank": [""] * 5,
        }
        rows = {name: dict(zip(header, values)) for name, values in cells.items()}
        _, draft, table = build_items(coding, header, rows)
        peers = [{"name": name, "weight": 1} for name in rows]
        self.assertEqual(majority(table, peers, "q_1", "multi"), (0.5, 1, 2))
        self.assertEqual(agreement(draft, table["answered"], ["q_1", "q_2"]), (0.5, 2))
        for name in ("inapplicable", "explicit_skip", "undetermined", "blank"):
            with self.subTest(name=name):
                self.assertEqual(agreement(draft, table[name], ["q_1", "q_2"])[1], 0)

    def test_pair_without_shared_answers_has_no_weight(self):
        self.assertAlmostEqual(weighted_mean([0.5, math.nan, 1.0], [2, 8, 1]), 2 / 3)
        self.assertTrue(math.isnan(weighted_mean([math.nan], [1])))

    def test_unranked_country_cannot_introduce_options_into_the_benchmark(self):
        header = ["q_1", "q_2", "q_3"]
        coding = [{"variable": "q", "kind": "multi", "value": "1"}]
        rows = {
            "EU": dict(zip(header, ["1", "0", "0"])),
            "Non-EU": dict(zip(header, ["0", "1", "0"])),
            "Unranked": dict(zip(header, ["0", "0", "1"])),
        }
        _, draft, table = build_items(coding, header, rows, {"EU", "Non-EU"})
        self.assertEqual(draft, {"q_1": 1, "q_2": 0})
        self.assertEqual(agreement(draft, table["Unranked"], draft), (0.5, 2))
        _, eu_draft, _ = build_items(coding, header, rows, {"EU"})
        self.assertEqual(eu_draft, {"q_1": 1})

    def test_ranked_crosswalk_accounts_for_every_published_weight(self):
        peers = load_weights()
        self.assertEqual([p["rank"] for p in peers], list(range(1, 51)))
        self.assertEqual(len({p["code"] for p in peers}), 50)
        self.assertEqual(len({p["name"] for p in peers}), 50)
        self.assertEqual(sum(p["status"] == "EU" for p in peers), 26)
        self.assertEqual(next(p["name"] for p in peers if p["code"] == "MK"), "North Macedonia")
        self.assertTrue(all(p["weight"] > 0 and p["name"] != "Singapore" for p in peers))

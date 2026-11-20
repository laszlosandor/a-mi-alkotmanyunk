import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from peer_alignment import agreement, build_items, majority, weighted_mean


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

import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from split_spreads import compute_candidate_label


class TestSplitSpreads(unittest.TestCase):
    def test_generic_mode_returns_none(self):
        self.assertIsNone(compute_candidate_label(7, "L", start=1))
        self.assertIsNone(compute_candidate_label(7, "R", start=1))

    def test_generic_label_start(self):
        self.assertEqual(compute_candidate_label(1, "L", start=1, label_start=1), 1)
        self.assertEqual(compute_candidate_label(1, "R", start=1, label_start=1), 2)
        self.assertEqual(compute_candidate_label(2, "L", start=1, label_start=1), 3)
        self.assertEqual(compute_candidate_label(2, "R", start=1, label_start=1), 4)

    def test_mln131_preset(self):
        self.assertEqual(compute_candidate_label(7, "L", start=7, preset="mln131-2026"), 10)
        self.assertEqual(compute_candidate_label(7, "R", start=7, preset="mln131-2026"), 11)
        self.assertEqual(compute_candidate_label(25, "R", start=7, preset="mln131-2026"), 47)
        self.assertIsNone(compute_candidate_label(6, "L", start=1, preset="mln131-2026"))


if __name__ == "__main__":
    unittest.main()

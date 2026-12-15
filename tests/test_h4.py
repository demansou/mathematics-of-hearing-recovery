"""Reconstruct Figure 5 bands and screen every ordered HUVEC triple."""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / "hypotheses"
sys.path.insert(0, str(ROOT))
from decisions import shape
sys.path.pop(0)


def flux(y):
    return 100 - F(80 * (481 - y), 474)


def band(row, tolerance):
    mean, whisker = int(row["mean_y_px"]), int(row["upper_sem_y_px"])
    return (floor(flux(whisker - tolerance)),
            ceil(flux(2 * mean - whisker + 3 * tolerance)))


class ResponseSeries(unittest.TestCase):
    def setUp(self):
        with (ROOT / "h4.csv").open(encoding="utf-8") as source:
            self.rows = list(csv.DictReader(source))

    def test_one_series_and_orientation(self):
        self.assertEqual([F(r["dose_uM"]) for r in self.rows], [F(".1"), 1, 10, 100, 1000])
        self.assertEqual([int(r["bar_x_px"]) for r in self.rows], [86, 141, 196, 251, 306])
        for row in self.rows:
            self.assertEqual([row[k] for k in ("source", "panel", "tissue", "input",
                                               "window_min", "use")],
                             ["PMC2213403", "5-left-black", "HUVEC", "adenosine",
                              "5-60", "descriptive"])
            mean = int(row["mean_y_px"])
            self.assertLess(int(row["upper_sem_y_px"]), mean)
            self.assertEqual(round(flux(mean), 1), F(row["flux_pct_control"]))
            self.assertEqual(band(row, 2), (int(row["flux_lo"]), int(row["flux_hi"])))
        means = [F(row["flux_pct_control"]) for row in self.rows]
        self.assertTrue(all(a > b for a, b in zip(means, means[1:])))

    def test_all_triples_and_reading_sensitivity(self):
        triples = list(combinations(self.rows, 3))
        self.assertEqual(len(triples), 10)
        for tolerance in (2, 4):
            falling = {}
            for triple in triples:
                a, b, c = (band(row, tolerance) for row in triple)
                self.assertEqual(shape(a, b, c), "undecided")
                differences = [(y[0] - x[1], y[1] - x[0]) for x, y in ((a, b), (b, c))]
                if all(high < 0 for _, high in differences):
                    falling[tuple(r["dose_uM"] for r in triple)] = differences
            self.assertEqual(falling, {
                ("0.1", "10", "100"): [(-48, -1), (-53, -18)],
                ("0.1", "10", "1000"): [(-48, -1), (-61, -28)],
            } if tolerance == 2 else {})

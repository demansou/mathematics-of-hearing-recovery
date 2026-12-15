"""Check the screened error metrics and invert the six-month correction budget."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / "hypotheses"
sys.path.insert(0, str(ROOT))
from decisions import budget
sys.path.pop(0)


class Repeatability(unittest.TestCase):
    def test_no_absolute_cap(self):
        with (ROOT / "h3.csv").open(encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len(rows), 7)
        for row in rows:
            for field in ("source", "locator", "animal_ids", "independence",
                          "instrument", "stimulus", "units", "reason"):
                self.assertTrue(row[field])
            self.assertEqual(row["eligible_cap"], "no")
        retests = [r for r in rows if r["measure"].endswith("ICC")]
        self.assertEqual({r["units"] for r in retests}, {"unitless"})
        self.assertEqual([(r["measure"], r["ci95_low"], r["estimate"], r["ci95_high"])
                          for r in retests], [
            ("raw wave I ICC", "0.412", "0.644", "0.798"),
            ("wave I to CalPulse ratio ICC", "0.724", "0.846", "0.917"),
            ("model-adjusted wave I ICC", "0.356", "0.602", "0.771"),
        ])

    def test_inverse_across_both_limiting_frequencies(self):
        with (ROOT / "contrasts.csv").open() as source:
            rows = [(F(r["loss"]), F(r["delay_ms"])) for r in csv.DictReader(source)
                    if r["case"] == "deletion-6m"]
        self.assertEqual(len(rows), 4)
        self.assertTrue(all(delay > 0 for _, delay in rows))
        floor = F("0.139662")
        self.assertEqual(max(-a for a, _ in rows), floor)
        for cap in (0, floor, floor + F("0.000001"), budget(rows, F("19.695")), 2):
            ceiling = min((cap - floor) / F(".056"), (cap - F(".021492")) / F(".062"))
            self.assertEqual(ceiling, min((cap + a) / t for a, t in rows))
            self.assertEqual(ceiling > 0, cap > floor)
            if ceiling > 0:
                self.assertEqual(budget(rows, ceiling), cap)
                self.assertLess(budget(rows, ceiling / 2), cap)
                self.assertGreater(budget(rows, ceiling + F(".000001")), cap)

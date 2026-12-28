"""Offline checks for the exact rank calculations in the figure review."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import tempfile
import unittest

from tools.recovery_figures import exact_p, ranks, source


class FigureTests(unittest.TestCase):
    def test_permutations(self):
        for m, n in [(1, 1), (2, 3), (3, 3), (5, 4)]:
            # Positions of the first group in the pooled, ascending list.
            outcomes = [sum(pos) - m * (m - 1) // 2
                        for pos in combinations(range(m + n), m)]
            for u in range(m * n + 1):
                extreme = sum(abs(2 * v - m * n) >= abs(2 * u - m * n)
                              for v in outcomes)
                self.assertEqual(exact_p(m, n, u), Fraction(extreme, len(outcomes)))

    def test_distinct_units(self):
        self.assertEqual(ranks([1, 2, 3], [4, 5, 6]), (0, Fraction(1, 10)))
        self.assertAlmostEqual(float(exact_p(12, 22, 200)), 0.013402939, places=9)
        self.assertAlmostEqual(float(exact_p(10, 10, 6)), 0.000324753, places=9)

    def test_invalid_inputs(self):
        with self.assertRaisesRegex(ValueError, "Tied"):
            ranks([1, 2], [2, 3])
        with self.assertRaises(ValueError):
            exact_p(3, 3, 10)
        with tempfile.TemporaryDirectory() as folder:
            pdf = Path(folder) / "different.pdf"
            pdf.write_bytes(b"different source")
            with self.assertRaisesRegex(ValueError, "Different PDF"):
                source(pdf)

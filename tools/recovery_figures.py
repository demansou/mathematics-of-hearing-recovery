"""Reconstruct selected dissertation plots. See docs/recovery-figures.md for inputs."""
import argparse
from fractions import Fraction
from functools import cache
import hashlib
import math
from pathlib import Path
import sys

PDF_SHA256 = "6e67fb05719eaaf9f2600cd76ad7016a636d79d9ef5918620886622cdf84dc8d"


@cache
def allocations(m, n, u):
    """Count label sequences with exactly u first-group wins, without ties."""
    if u < 0 or u > m * n:
        return 0
    if m == 0 or n == 0:
        return int(u == 0)
    # In ascending order, a last first-group label wins against all n others.
    return allocations(m - 1, n, u - n) + allocations(m, n - 1, u)


def exact_p(m, n, u):
    """Two-sided permutation probability for independent, exchangeable ranks."""
    if m < 1 or n < 1 or not 0 <= u <= m * n:
        raise ValueError("Invalid group size or U statistic")
    tail = sum(allocations(m, n, k) for k in range(min(u, m * n - u) + 1))
    return min(Fraction(1), Fraction(2 * tail, math.comb(m + n, m)))


def ranks(a, b):
    if len(set(a + b)) != len(a) + len(b):
        raise ValueError("Tied markers require a different exact calculation")
    u = sum(x > y for x in a for y in b)
    return u, exact_p(len(a), len(b), u)


def source(pdf):
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    if digest != PDF_SHA256:
        raise ValueError("Different PDF edition. Check the axes and paths before use.")
    return {"path": str(pdf), "sha256": digest}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def reconstruct(pdf, nofake):
    record = source(pdf)
    sys.path.insert(0, str(nofake / "调查流程" / "数值核查"))
    from audit_plot import read_plot
    import pymupdf
    from scipy import stats

    def read(page, path, box, ticks, kind="line"):
        spec = dict(file=pdf.name, page=page, path=path, bbox=box,
                    y=ticks, type=kind, error=0.1)
        return read_plot([record], spec)["values"].tolist()

    def dot(page, path, box, ticks):
        value, = read(page, path, box, ticks, "points")
        return value

    # PDF page 39, Figure 3. All four cohorts enter the Tukey calculation.
    hplc = [[dot(39, i, [196, 563, 302, 640], [[640.17, 0], [567, 400]])
             for i in range(first, first + 4)] for first in (93, 99, 105, 111)]
    p = stats.tukey_hsd(*hplc).pvalue[2, 3]
    print(f"Figure 3, adenosine, STOP vs PEG-ADA, Tukey p = {p:.8f}")

    # Each x coordinate is a category. Frequency spacing is not linear.
    lines = [
        # Figure, PDF page, series paths, crop (pt), y calibration (pt, dB).
        (3, 39, 64, 49, [345, 535, 458, 610], [[620.55, 0], [541.04, 90]]),
        (13, 49, 48, 36, [122, 551, 234, 617], [[619.56, 45], [554.60, 90]]),
        (19, 62, 78, 91, [141, 216, 258, 300], [[303.50, 45], [219.99, 90]]),
        (27, 78, 58, 67, [126, 521, 268, 603], [[598.20, 45], [525.86, 90]]),
    ]
    for fig, page, left, right, box, ticks in lines:
        a, b = (read(page, i, box, ticks) for i in (left, right))
        check(len(a) == len(b) == 8, f"Figure {fig} frequency count changed")
        print(f"Figure {fig}, differences at 4/8/16 kHz (dB)",
              [round(x - y, 2) for x, y in zip(a[:3], b[:3])])

    # Each NF200 series starts with its mean and error bar, followed by dots.
    # The tick labels below are fractions of the total area.
    panels = [
        # Figure, PDF page, y for zero, y for upper tick, tick value, mean paths.
        (10, 47, 462.36, 373.30, 1.0, (18, 41)),
        (16, 52, 231.65, 140.98, 0.5, (59, 73)),
        (22, 65, 165.32, 79.42, 0.5, (77, 100)),
        (33, 83, 491.57, 416.84, 0.4, (37, 49)),
    ]
    controls = {}
    with pymupdf.open(pdf) as doc:
        for fig, page, zero, top, value, paths in panels:
            drawings = doc[page - 1].get_cdrawings()
            scale = (zero - top) / value
            groups = []
            for start in paths:
                left, mean_y, right, _ = drawings[start]["rect"]
                points = []
                for i in range(start + 2, len(drawings)):
                    marker = drawings[i]
                    x0, _, x1, _ = marker["rect"]
                    if marker["type"] != "f" or not left < (x0 + x1) / 2 < right:
                        break
                    points.append(dot(page, i, [left, 60, right, 620],
                                      [[zero, 0], [top, value]]))
                check(len(points) > 1, f"Missing markers in Figure {fig}")
                error = drawings[start + 1]["rect"]
                check(abs(zero - mean_y - scale * sum(points) / len(points)) < 0.1,
                      f"Mean mismatch in Figure {fig}")
                check(abs((error[3] - error[1]) / 2 - scale * stats.sem(points)) < 0.1,
                      f"Error bar mismatch in Figure {fig}")
                groups.append(points)
            a, b = groups
            print(f"Figure {fig}, NF200 markers", len(a), len(b))
            if fig in (10, 16, 22):
                controls[fig] = b
            if fig in (16, 33):
                u, prob = ranks(a, b)
                check(math.isclose(float(prob), stats.mannwhitneyu(
                    a, b, alternative="two-sided", method="exact").pvalue),
                    "Rank calculations disagree")
                gap = min(abs(x - y) for x in a for y in b) * scale
                print(f"U = {u}, two-sided p = {float(prob):.9f}, "
                      f"closest between-group gap = {gap:.4f} PDF pt")
                # Move each group in opposite directions by 0.1 PDF pt.
                for shift in (-0.1, 0.1):
                    _, shifted = ranks([x + shift / scale for x in a],
                                       [x - shift / scale for x in b])
                    print(f"  Shift first group by {shift:+} pt on value axis "
                          f"and second oppositely, p = {float(shifted):.9f}")
    for fig in (16, 22):
        diffs = [abs(x - y) for x, y in zip(controls[10], controls[fig], strict=True)]
        print(f"STOP, Figures 10 vs {fig}, largest path-order gap = {max(diffs):.7f}")
    print("Three independent observations per group, minimum two-sided p =", exact_p(3, 3, 0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--nofake", required=True, type=Path, help="NoFake checkout")
    args = parser.parse_args()
    reconstruct(args.pdf.resolve(), args.nofake.resolve())

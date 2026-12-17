"""Second summation using only Python integers and a common denominator.

Invoke on a pair of saved cover folders. Recheck every frequency, with a
slightly larger common remainder for all cells. No imports from the solver.
"""

from math import lcm, factorial
from pathlib import Path
from fractions import Fraction
import sys


def require(t, why):
    if not t:
        raise ValueError(why)


def get(directory, key, prec):
    raw = (Path(directory) / f"{key}.txt").read_text().splitlines()
    header, *rows = [[int(x) for x in line.split()] for line in raw]
    require(header[:9] == [key, prec, 512, 592, 8, 32, 32, 32, 512], "settings")
    require(header[9:11] == {150: [468, 221827], 200: [625, 401878]}[key], "layout")
    require(
        [r[0] for r in rows]
        == [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24, 32, 48, 64, 96, 128, 192],
        "harmonics",
    )
    require(all(len(r) == 1185 for r in rows), "row length")
    for r in rows:
        require(all(0 < y <= x for x, y in zip(r[1::2], r[2::2])), "ordering")
    return header[11:], rows


def check(root):
    Q = 1 << 32
    L = lcm(*range(1, 193)) ** 2
    require(sum(Fraction(6**j, factorial(j)) for j in range(11)) > 314, "log bound")
    for key in [150, 200]:
        high, data = get(root / "160", key, 160)
        require((high, data) == get(root / "224", key, 224), "different runs")
        g, h, u = high
        require(min(high) > 0 and 5 * g + h + 30 * u < 90 * Q, "tail via log < 6")
        # w0>0.128 and (193*0.128)^2 - 100 > 500.
        require((193 * 128) ** 2 > 600 * 10**6, "common tail")
        w = 2126 if key == 150 else 1286
        start = 0
        while (start + 1) * 10000 <= w * 512:
            start += 1
        A = [0] * 5120
        B = [0] * 5120
        # Piecewise-constant group envelopes in j. Expand n values at once.
        n = 1
        for row in data:
            while n <= row[0]:
                fac = L // (n * n)
                require(fac * n * n == L, "denominator")
                for t, (a, b) in enumerate(zip(row[1::2], row[2::2])):
                    if n * t >= 5120:
                        break
                    for j in range(n * t, min(n * (t + 1), 5120)):
                        A[j] += fac * a
                        B[j] += fac * b
                n += 1
        require(n == 193, "last harmonic")
        worst = 0
        for j in range(start, 5120):
            static = 50525 if key == 150 and j <= 408 else 60500
            scaled = min(A[j] * 100000, B[j] * 100000 + static * L * Q) + 200 * L * Q
            require(0 < scaled < 99000 * Q * L, "cell failed")
            worst = max(worst, scaled)
        print(
            "PASS independent integer sum",
            key,
            5120 - start,
            "cells, common remainder 1/500, upper in millionths",
            (10 * worst + Q * L - 1) // (Q * L),
            "high upper < 0.90",
        )


if __name__ == "__main__":
    check(Path(sys.argv[1]))

"""Exact support cells and level polynomial for Sections 3, 4, 6 and 7."""
from fractions import Fraction as Q
from pathlib import Path
import re
import sys


def require(condition, reason):
    if not condition:
        print("Rejected support", reason, file=sys.stderr)
        sys.exit(2)


def polynomial_bounds():
    # Convert sum c_j T_j(2l/3 - 1) to ascending monomials over Q.
    raw = Path("native/curve.h").read_text()
    c = [Q(v) for v in re.findall(r'"([^"]+)"', raw)]
    require(len(c) == 12, "level coefficient count")
    f, prev, curr = [Q(0)] * 12, [Q(1)], [Q(-1), Q(2, 3)]
    f[0] = c[0]
    for coeff in c[1:]:
        nxt = [Q(0)] * (len(curr) + 1)
        for j, a in enumerate(curr):
            f[j] += coeff * a
            nxt[j] -= 2 * a
            nxt[j + 1] += Q(4, 3) * a
        for j, a in enumerate(prev):
            nxt[j] -= a
        prev, curr = curr, nxt

    def at(p, x):
        return sum(a * x**j for j, a in enumerate(p))

    def derivative(p):
        return [j * a for j, a in enumerate(p) if j]

    df = derivative(f)
    ddf = derivative(df)
    require(all(a < 0 for a in df + ddf), "monotonicity")
    require(at(f, Q("3.7")) > Q(".225") and at(f, 3) > Q(".234"), "level endpoints")
    require(-at(df, Q("3.7")) < Q(".0121"), "real derivative")
    # The nonconstant monomials all have the same sign. At radius six
    # these negatives give the full absolute sums, also for differences.
    require(-at(f[1:], 6) < Q(".012"), "first divided difference")
    require(-at(f[1:], 6) + f[1] < Q(".00132"), "divided difference remainder")
    require(-at(df, 6) < Q(".0133") and -at(ddf, 6) < Q(".00058"), "disk jets")
    print("PASS exact F, F', F'' and divided differences on [0,3.7] and the disk of radius 6")


def homogeneous(c, a, b):
    # b^4 P(a/b), with c in ascending powers.
    return sum(v * a**j * b**(4-j) for j, v in enumerate(c))


def support():
    balls = Path("native/balls.h").read_text()
    coeffs = []
    for key in ("num", "den"):
        rows = re.findall(r"static long " + key + r"\[\]=\{([^{}]+)\};", balls)
        require(len(rows) == 1, "depth coefficients")
        coeffs.append(tuple(map(int, rows[0].split(","))))
        require(len(coeffs[-1]) == 5, "depth order")
    num, den = coeffs
    # Triple (u_1, upper squared radius, upper squared angular momentum).
    rows = re.findall(r'\{"([^"]+)","[^"]+","([^"]+)","([^"]+)",', Path("native/pencil.h").read_text())
    require(len(rows) == 7 and rows[0] == ("0", "28.6789755", "5.55"), "transport boxes")
    # Row 1 uses 29 for this coarse test and the tighter native zero bracket.
    rows[0] = ("0", "29", "5.55")
    rows += [(".22", "12", "2.8"), (".25", "10.82", "2.48"), (".21", "13", "3")]
    # All bounds are integers in thousandths. No decimal is rounded.
    scaled = [tuple(1000 * Q(v) for v in row) for row in rows]
    require(all(v.denominator == 1 for row in scaled for v in row), "box precision")
    levels = [tuple(map(int, row)) for row in scaled]
    require([a for a, _, _ in levels] == [0, 15, 50, 150, 350, 550, 750, 220, 250, 210], "levels")
    counts = [0] * len(levels)
    cells = visits = 0
    grid = 8192**2
    b = 29 * grid
    unit = 10**12
    for i in range(43880):
        require(i == cells, "out-of-order cell")
        cells += 1
        a = i*i
        n, d = homogeneous(num, a, b), homogeneous(den, a, b)
        require(d > 0, f"depth denominator in cell {i}")
        # p/q = N(v)/D(v) + 0.00015 v + 10^(-12), v = a/b.
        p = unit*b*n + (150000000*a + b)*d
        q = unit*b*d
        require(100000 * (p - unit*b*n - b*d) == 15 * unit * a * d, "depth padding")
        s = (i+1)**2
        for k, (u, radius, angular) in enumerate(levels):
            visits += 1
            delta = 1000*p - u*q
            if delta < 0:
                continue
            counts[k] += 1
            require(1000*s < radius*grid, f"radius for level {u}/1000 in cell {i}")
            require(2*s*delta < angular*grid*q, f"momentum for level {u}/1000 in cell {i}")
    require(cells == 43880 and visits == 438800 and all(counts), "incomplete grid")
    require(43880*10**9 > 5355275460*8192, "outer radius")
    print(f"PASS {cells} exact cells with +1e-12, 7 boxes + .22, .25 and bootstrap .21 ({visits} comparisons)")
    print("Retained cells in that order", *counts)


if __name__ == "__main__":
    polynomial_bounds()
    support()

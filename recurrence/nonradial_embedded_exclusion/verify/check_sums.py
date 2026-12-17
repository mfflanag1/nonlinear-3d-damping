"""Independent integer-only pass. No imports from the producer or interval verifier."""

from pathlib import Path
import sys
from math import factorial


def demand(p, why):
    if not p:
        raise ArithmeticError(why)


def div(n, d):
    demand(n >= 0 and d > 0, "nonpositive denominator or negative term")
    return (n + d - 1) // d


U = 1 << 56
Q = 1 << 36


def boxes(text, k, prec):
    data = [list(map(int, line.split())) for line in text.splitlines()]
    key, bits, f, j, det, da, db, nt, n, count, geom = data.pop(0)
    h = 0 if k == 150 else 1
    demand(
        (key, bits, f, det, da, db, nt) == (k, prec, 4096, 2, 32, 16, 1024),
        "row parameters",
    )
    demand((n, count, j) == [(468, 443402, 560), (625, 803454, 396)][h], "cover")
    demand(geom > 0 and geom * 2 < Q and len(data) == j, "bin count")
    radius = [615, 218][h]
    bound = [463, 268][h]
    moment = [217, 153][h]
    stop = [492, 354][h]
    peak = 0
    for a, values in enumerate(data, 1):
        z, d, m = values
        demand(z + 1 == a and min(d, m) > 0, "missing bin")
        # f=4096, omega=a/f. Form a common denominator for both terms.
        s = a * a * 10**6
        e = (f * bound) ** 2 - s
        demand(e > 0, "omitted spectrum")
        M = m * 1000 * e + 2 * Q * (moment * s + [113, 108][h] * e)
        D = d * 5 * e + 4 * Q * (s + e)
        b = radius * f * f
        c = a * a * 10**5
        x = div(U * D, 10 * Q * e) + div(
            100 * U * M * M * c * max(c - b, 0), (2000 * Q * e * (9 * b + c)) ** 2
        )
        if a <= stop:
            demand(100 * x < 99 * U, "dipole low")
            peak = max(peak, x)
    print("integer dipole low", k, peak, "/", U, "through", stop, "/4096")


def tail(text, k, prec):
    it = iter(text.splitlines())
    m = 0 if k == 150 else 1
    r = [234, 313][m]
    demand(list(map(int, next(it).split())) == [k, prec, r, 14], "tail parameters")
    sums = [0] * 45
    peak = [0] * 45
    for i, row in enumerate(it):
        v = [int(x) for x in row.split()]
        demand(len(v) == 45 and v[0] == i and min(v[1:]) > 0, "incomplete tail row")
        for j in range(1, 45):
            sums[j] += v[j]
            peak[j] = max(peak[j], v[j])
    demand(i + 1 == r and sums[1] == [55634, 100695][m], "tail tiles")
    demand(
        20 * peak[4] < 9 * Q
        and 2 * peak[5] < Q
        and 5 * peak[6] < 16 * Q
        and peak[7] < Q,
        "orbit rates",
    )
    demand(1000 * peak[20] < 313 * Q and 500 * sums[19] < 109 * Q, "cap")
    upper = div(2 * U, 3) + div(111 * U * sums[19], 80 * Q)
    demand(100 * upper < 97 * U, "quadrupole low")
    print("integer quadrupole low", k, upper, "/", U)
    for j, w, z, L in ((9, 24, 192, 844), (13, 64, 64, 832)):
        # Strict log upper bound by the first 41 positive terms of exp(L/100).
        demand(
            sum(
                L**i * 100 ** (40 - i) * (factorial(40) // factorial(i))
                for i in range(41)
            )
            > z * w * 100**40 * factorial(40),
            "log",
        )
        peak = div(U * 10000, 2 * w * [2126, 1286][m])
        peak += div(U * (sums[j] + sums[j + 1]), Q * w * w)
        peak += div(U * L * (w * sums[j + 2] + sums[j + 3]), 200 * Q * w * w)
        peak += div(2 * U * (w * sums[2] + sums[3]), Q * z * w * w)
        demand(100 * peak < 98 * U, "high frequency")
        print("integer tail", k, w, peak, "/", U)


def reject(callback):
    try:
        callback()
    except ArithmeticError as e:
        print("REJECT", e)
        return
    raise ArithmeticError("corruption went undetected")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    for k in (150, 200):
        for name, fn in (("low", boxes), ("tails", tail)):
            rows = []
            for b in (160, 224):
                body = (root / str(b) / f"{name}{k}.txt").read_text()
                fn(body, k, b)
                rows.append(body.splitlines()[1:])
            demand(rows[0] == rows[1], "different rounded rows")
            reject(lambda: fn("\n".join(body.splitlines()[:-1]), k, 224))
            vals = body.splitlines()
            line = vals[1].split()
            line[1 if name == "low" else 9] = str(1000000 * Q)
            vals[1] = " ".join(line)
            reject(lambda: fn("\n".join(vals), k, 224))
    print("PASS integer sums, precision comparison and corruption checks")

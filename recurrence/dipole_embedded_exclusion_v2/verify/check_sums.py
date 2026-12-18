"""Second implementation. No floating point, Arb, NumPy or imports from the proof."""

import sys
from pathlib import Path

DEN = 1 << 36


def require(x, msg):
    if not x:
        raise ArithmeticError(msg)


def verify(path, k):
    first, sw, left, cut, edge, ar, c, count = (
        (246, 250, 123, 288, 2126, 615, 217, 947)
        if k == 150
        else (177, 180, 88, 168, 1286, 218, 153, 921)
    )
    bits = int(path.name)

    def raw(stem):
        f = path / (stem + str(k) + ".txt")
        a = [list(map(int, line.split())) for line in f.read_text().splitlines()]
        require(
            a[0][:2] == [k, bits] and all(len(t) == 4 and min(t) >= 0 for t in a[1:]),
            "file",
        )
        return a[0], a[1:]

    rows = []

    def add(a, b, tag, nums, den):
        v = min(nums)
        require(v > 0 and den > 0 and 100 * v < 99 * den and b > a, "strict upper")
        q = (v * DEN) // den + 1
        rows.append((a, b, tag, nums.index(v), q))

    data = [
        list(map(int, line.split()))
        for line in (path / f"signed{k}.txt").read_text().splitlines()
    ]
    require(
        data[0][:6] == [k, bits, 64, 32, 512, sw] and data[-1][:2] == [first, sw],
        "mixed bands",
    )
    for l, h, n, D, M, P in data[1:]:
        require(n == (111135 if k == 150 else 201242), "mixed mesh")
        # q=q0/q1, u=u0/u1.  D is the doubled dynamic sum.
        q0 = h**2 * 10**8
        q1 = (2 * edge * 2048) ** 2 - q0
        u0, u1 = h**2 * 100000, ar * 2048**2

        require(q1 > 0 and u0 > 0 and min(D, M, P) > 0, "rational signs")
        # 2/5*(1+q) + D/(2DEN)
        a, b = 4 * DEN * (q0 + q1) + 5 * D * q1, 10 * DEN * q1
        # mixed squared times 100 u(u-1)/(9+u)^2
        w = 500 * q1 * (M + 2 * P) + DEN * c * q0
        x, y = (
            100 * u0 * max(0, u0 - u1) * w * w,
            ((9 * u1 + u0) * 1000 * DEN * q1) ** 2,
        )
        add(l, h, "moment", [a * y + b * x], b * y)
    for tag, other, lo, hi, scale, base in (
        ("low", "rows", left, cut, 2, [9, 10, 12]),
        ("centre", "rc", cut // 2, 288, 4, [16, 14, 12]),
    ):
        g, d = raw(tag)
        r, z = raw(other)
        require(
            len(z) == len(d) == hi - lo and r[6:9] == g[6:9] == [2048 // scale, lo, hi],
            "mesh",
        )
        require(
            (g[5] * edge * g[6]) ** 2 * (min(base) - 8) > hi**2 * 10**8 * min(base),
            "omitted modes",
        )
        for t, (v, w) in enumerate(zip(d, z), lo):
            require(t == v[0] == w[0] and 1 < w[1] < 256 and len(v) == 4, "trace")
            nums = [4 * j + h * w[3] for h, j in zip(base, v[1:])]
            require(100 * min(nums) < 99 * 8 * DEN, "static")
            if t * scale >= sw:
                add(t * scale, (t + 1) * scale, tag, nums, 8 * DEN)
    g, x = raw("kinetic")
    require(
        g[6:9] == [256, 144, 512] and (g[5] * edge) ** 2 > 12 * 10**8 and len(x) == 368,
        "kinetic",
    )
    for a, b, d, e in x:
        add(8 * a, 8 * a + 8, "kinetic", [DEN + 4 * d], 8 * DEN)
    g, x = raw("far")
    require(g[5] == 128 and len(x) == 260, "high")
    for i, l, h, v in x:
        require(
            i == len(rows) - (count - 260) and h == min(3072, l + l // 96), "coarea"
        )
        add(16 * l, 16 * h, "far", [DEN + 8 * v], 8 * DEN)
    recorded = [s.split() for s in (path / f"cells{k}.tsv").read_text().splitlines()]
    require(len(rows) == len(recorded) == count, "size")
    cursor = 0
    for rec, actual in zip(recorded, rows):
        l, h, name, choice, q = actual
        require(l == cursor and q * 100 < 99 * DEN, "gap or loss")
        require(rec == list(map(str, actual)), ("Arb disagreement", rec, actual))
        cursor = h
    require(cursor == 49152, "high interface")
    print(
        k,
        bits,
        len(rows),
        "cells",
        0,
        cursor,
        "max numerator",
        max(x[-1] for x in rows),
        "denominator",
        DEN,
        "PASS",
    )
    tail = [
        list(map(int, line.split()))
        for line in (path / f"inf{k}.txt").read_text().splitlines()
    ]
    require(
        tail[0][:4] == [k, bits, 64, 128] and len(tail) == (235 if k == 150 else 314),
        "infinite mesh",
    )
    agg = [0] * 6
    for i, line in enumerate(tail[1:]):
        require(len(line) == 8 and line[0] == i and min(line[1:]) > 0, "infinite strip")
        for j in range(6):
            agg[j] += line[j + 2]
    A, B, V, P, U, Q = agg
    # 8.436 = 2109/250. Certify the upper logarithm by 32 positive Taylor terms.
    aa = bb = cc = 1
    for j in range(1, 33):
        cc *= 2109
        aa = aa * 250 * j + cc
        bb *= 250 * j
    require(aa > 4608 * bb, "log cap")
    n, d = 0, 1
    for h, z in [
        (10000, 48 * edge),
        (A + B, DEN * 576),
        ((24 * V + P) * 2109, 24 * DEN * 250 * 48),
        (24 * U + Q, 24 * DEN * 2304),
    ]:
        n, d = n * z + d * h, d * z
    top = n * DEN // d + 1
    require(
        top == int((path / f"tail{k}.txt").read_text()) and top * 100 < 98 * DEN,
        "infinite test",
    )
    print("infinite integer", k, bits, top, "PASS")
    return rows


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        for k in (150, 200):
            verify(Path(arg), k)
    require(len(sys.argv) > 1, "give precision folders")

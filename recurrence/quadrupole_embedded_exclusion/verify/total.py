"""Arb assembly. All inputs except integer parameters are upper endpoints in units 2^-36."""

import sys
from pathlib import Path
from profile_arb import B, ctx, check

Q = 2**36
L0 = 2**19
TICK = 8192


def load(base, k, part):
    rows = [
        list(map(int, r.split()))
        for r in (base / f"{part}{k}.txt").read_text().splitlines()
    ]
    header = rows.pop(0)
    check(header[:2] == [k, ctx.prec], (part, header))
    check(all(x >= 0 for row in rows for x in row), "nonnegative endpoints")
    return header, rows


def numerical_tails(base, k):
    head, rows = load(base, k, "inf")
    N = head[2]
    check(head[3:] == [64, 128] and len(rows) == N, "strip count")
    check(
        all(len(r) == 13 and r[0] == i and r[1] > 0 for i, r in enumerate(rows)),
        "strip data",
    )

    def grow(j):
        return max(r[j] for r in rows)

    def upper(j):
        return sum(r[j] for r in rows)

    geom = [grow(j) for j in range(4, 9)]
    for x, cap in zip(geom, [".45", ".5", "3.2", "1", "132"]):
        check(B(x) / Q < B(cap), ("geometry", x, cap))
    nums = [upper(j) for j in (9, 10, 11, 12, 2, 3)]
    reg, sur, v, p, w, u = [B(x) / Q for x in nums]
    # log(4096) < 208/25. Use this rational enclosure for both tail replays.
    check(B(4096).log() < B(208) / 25 and B(2).log() < B(7) / 10, "logarithms")
    a = B(64)
    bound = (
        4 / a
        + (reg + sur) / a**2
        + (v + p / a) * (B(208) / 25) / (2 * a)
        + 2 * (w + u / a) / a**2
    )
    check(bound < 1, "infinite quadrupole and scaled cone")
    h, lines = load(base, k, "degree")
    check(h[2:] == [N, 64, 128, 256] and len(lines) == N, "degree count")
    check(
        all(r[:2] == z[:2] and len(r) == 261 for r, z in zip(lines, rows)),
        "degree coverage",
    )
    c0, c1 = [sum(r[j] for r in lines) for j in (2, 3)]
    sm = max(r[4] for r in lines)
    ch = sum(max(r[5 + j] for r in lines) for j in range(256))
    check(
        4 * sm < 3 * Q and ch < 14 * Q * 256 and c0 < 15000 * Q and c1 < 13100 * Q,
        "degree constants",
    )
    l = B(L0)
    check(
        B(2).log() > B(69) / 100 and (B(50) / 41).log() < B(1) / 5, "kernel constants"
    )
    x = B(19) * 7 / 10
    kernel = B(13) / 10 + B(41) * x / 100
    b = 5 * (2 + l / 2) / l**2 + 6 * B(10) ** 11 / l**3 + 6 * B(10) ** 9 / l**2
    m = (B(c0) / Q / l + B(c1) / Q / 28) * kernel * 4 * x / l
    z = (B(c0) / Q / l + B(c1) / Q / 43) * kernel * 4 * x / l
    e = (
        64
        * (B(ch) / (Q * 256))
        * (4 * x + B(17) / 20 * kernel * (4 * x + B(21) / 5))
        / l
    )
    e += (7 * B(10) ** 8 + 62 * B(10) ** 9 * (1 + x) / 700) / l**2
    check(b + m < 1 and b + z + e < 1, "degree cutoff")
    print(
        "tails",
        k,
        "cone",
        bound,
        "all degrees",
        L0,
        "upper",
        b + m,
        "lower",
        b + z + e,
    )

    def ceilunits(x):
        return int((x * Q).ceil().unique_fmpz())

    return [
        [k, 1, 1, 64, 54, L0],
        geom,
        nums,
        [sm, c0, c1, ch],
        [ceilunits(y) for y in (bound, b + m, b + z + e)],
    ]


def assemble(base, k):
    rows = []

    def append(a, b, test, s, d, c):
        check((rows[-1][1] if rows else 0) == a < b, "continuous cover")
        raw = (s * Q if test != 2 else s * 180) + 160 * (d + c)
        check(B(raw) / (160 * Q) < 1, "insufficient cell " + str((k, a, test, raw)))
        rows.append([a, b, test, s, d, c, raw])

    h, slow = load(base, k, "slow")
    check(h[-1] < 1536 * Q // 8192 and len(slow) == 1536, "slow upper edge")
    _, low = load(base, k, "low")
    _, trace = load(base, k, "trace")
    _, kin = load(base, k, "kin")
    _, far = load(base, k, "far")
    for t, y in slow:
        append(t, t + 1, 1, 81, low[t // 32][1], y)
    for t, n, c, s in trace:
        check(n > 0 and c in (0, 1), "trace flags")
        append(16 * t, 16 * t + 16, 2, s, low[t // 2][1], 0)
    for t, y in kin:
        append(32 * t, 32 * t + 32, 3, 40, y, 0)
    for i, l, u, y in far:
        append(64 * l, 64 * u, 4, 20, y, 0)
    check(len(rows) == 2596 and rows[-1][1] == 64 * TICK, "finite range")
    for t in (1, 2, 3, 4):
        part = [r for r in rows if r[2] == t]
        r = max(part, key=lambda r: r[-1])
        print("finite", k, t, len(part), "maximum", B(r[-1]) / (160 * Q), "row", r)
    return rows


def export(path, rows):
    path.write_text("".join("\t".join(map(str, r)) + "\n" for r in rows))


if __name__ == "__main__":
    check(ctx.prec in (160, 224), "precision")
    base = Path(sys.argv[1])
    for k in (150, 200):
        export(base / f"cells{k}.tsv", assemble(base, k))
        export(base / f"tail{k}.tsv", numerical_tails(base, k))
    print("PASS Arb totals", ctx.prec)

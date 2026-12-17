"""Check every interface, sum dyadic bounds in Arb and emit a sorted certificate."""

from profile_arb import B, ctx, check
from pathlib import Path
import sys

S = 2**36


def consume(folder, key):
    bits = ctx.prec
    check(bits in (160, 224) and key in (150, 200), "job")

    def read(stem, header, n, w):
        raw = [
            list(map(int, line.split()))
            for line in (folder / f"{stem}{key}.txt").read_text().splitlines()
        ]
        check(raw[0][: len(header)] == header, (stem, "parameters", raw[0], header))
        check(
            len(raw) == n + 1 and all(len(z) == w and min(z) >= 0 for z in raw[1:]),
            "bad block",
        )
        return raw[0], raw[1:]

    if key == 150:
        lo, switch, start, join = 246, 250, 123, 288
        W, a, c = ".2126", ".00615", ".217"
        mesh, fine, gr, coarse, mm, N, nk, nc = (
            468,
            221827,
            234,
            55634,
            111135,
            882,
            17,
            5,
        )
    else:
        lo, switch, start, join = 177, 180, 88, 168
        W, a, c = ".1286", ".00218", ".153"
        mesh, fine, gr, coarse, mm, N, nk, nc = (
            625,
            401878,
            313,
            100695,
            201242,
            1220,
            27,
            8,
        )
    w0 = B(W)
    lines = []

    def record(l, h, name, choices):
        check(h > l and all(r > 0 for r in choices), "empty cell")
        ix = min(range(len(choices)), key=lambda j: float(choices[j]))
        u = choices[ix]
        check(u < B(".99"), (key, name, l, h, u))
        # Strict one-sided integer endpoint with a spare unit also for exact dyadics.
        up = int((u * S).upper().floor().unique_fmpz()) + 1
        check(B(up) / S > u and up * 100 < 99 * S, "rounding")
        lines.append((l, h, name, ix, up))

    nlow = 12 if key == 150 else 11
    head, cells = read("signed", [key, bits, 64, 32, 512, switch, gr, nlow], nlow, 6)
    check(len(head) == 8, "signed input")
    check(cells[-1][:2] == [lo, switch], "old low endpoint")
    for l, h, boxes, d, m, p in cells:
        check(boxes == mm and min(d, m, p) > 0, "profile cover")
        d, m, p = [B(x) / S for x in (d, m, p)]
        t = (B(h) / 2048) ** 2
        u = t / B(a)
        q = t / (4 * w0**2 - t)
        v = (
            (1 + q) * B(".4")
            + d / 2
            + (m / 2 + p + B(c) * q) ** 2
            * u
            * max(B(0), (u - 1).upper())
            / (B(".9") + B(".1") * u) ** 2
        )
        record(l, h, "moment", [v])
        print(
            key,
            bits,
            l,
            h,
            "positive, remainder, projected, total",
            *map(float, (d / 2, m / 2, p, v)),
        )
    for mode, row, F, L, H, mesh0, boxes, da, nd, step, alpha in [
        ("low", "rows", 1024, start, join, mesh, fine, 32, 4, 384, [1, 2, 4]),
        ("centre", "rc", 512, join // 2, 288, gr, coarse, 64, nc, 512, [8, 6, 4]),
    ]:
        h, z = read(
            mode, [key, bits, da, da, 512, nd, F, L, H, mesh0, boxes, 2, 64], H - L, 4
        )
        check(
            len(h) == 13 and (nd * w0) ** 2 > (B(H) / F) ** 2 * (1 + B(8) / min(alpha)),
            "harmonics",
        )
        g, r = read(row, [key, bits, F, 128, 16, N, F, L, H, step], H - L, 4)
        check(len(g) == 11 and 0 < g[-1] < S // 30, "static error")
        circ = 0
        for j, (x, y) in enumerate(zip(z, r), L):
            check(
                x[0] == y[0] == j and 1 < y[1] < 256 and y[2] in [0, 1] and y[3] > 0,
                "trace cell",
            )
            circ += y[2]
            ul = [
                (1 + B(b) / 8) * y[3] / S + B(d) / (2 * S) for b, d in zip(alpha, x[1:])
            ]
            # Test the overlap too. The mixed test is used on the first block.
            check(min(float(a) for a in ul) < 0.99, "overlap")
            e = 2048 // F
            if e * (j + 1) > switch:
                record(max(switch, e * j), e * (j + 1), mode, ul)
        print(key, mode, "circular rows", circ, "static kernel HS error", B(g[-1]) / S)
    h, z = read(
        "kinetic",
        [key, bits, 32, 32, 512, nk, 256, 144, 512, mesh, fine, 6, 32],
        368,
        4,
    )
    check(len(h) == 13 and (w0 * nk) ** 2 > 12, "kinetic cutoff")
    for j, x in enumerate(z, 144):
        check(x[0] == j and min(x[1:]) > 0, "kinetic cell")
        record(8 * j, 8 * (j + 1), "kinetic", [B(1) / 8 + B(x[2]) / (2 * S)])
    h, z = read("far", [key, bits, 64, 512, 16, 128, gr, coarse, 260], 260, 4)
    check(len(h) == 9, "far header")
    start = 256
    for j, (i, l, r, a) in enumerate(z):
        check(
            i == j and l == start and r == min(3072, l + max(1, l // 96)) and a > 0,
            "coarea cell",
        )
        start = r
        record(16 * l, 16 * r, "far", [B(1) / 8 + B(a) / S])
    hdr, terms = read("inf", [key, bits, 64, 128, gr], gr, 8)
    check(
        len(hdr) == 5
        and sum(x[1] for x in terms) == coarse
        and all(min(x[1:]) > 0 and x[0] == i for i, x in enumerate(terms)),
        "infinite row",
    )
    A, H, V, P, U, Q = [sum(B(x[j]) / S for x in terms) for j in range(2, 8)]
    check(B(4608).log() < B("8.436"), "log")
    price = (
        1 / (48 * w0)
        + (A + H) / 576
        + (V + P / 24) * B("8.436") / 48
        + (U + Q / 24) / 2304
    )
    check(price < B(".98"), "infinite tail")
    up = int((price * S).upper().floor().unique_fmpz()) + 1
    check(price < B(up) / S, "tail rounding")
    (folder / f"tail{key}.txt").write_text(str(up) + "\n")
    print("infinite", key, bits, *map(float, (A, H, V, P, U, Q, price)))
    last = 0
    for l, h, *_ in lines:
        check(last == l, "gap or overlap")
        last = h
    check(last == 24 * 2048, "high endpoint")
    for tag in ["moment", "low", "centre", "kinetic", "far"]:
        part = [t for t in lines if t[2] == tag]
        r = max(part, key=lambda x: x[4])
        print(key, bits, tag, len(part), "max", r[4] / S, "cell", r[:2])
    (folder / f"cells{key}.tsv").write_text(
        "".join("\t".join(map(str, t)) + "\n" for t in lines)
    )
    print("continuity", key, 0, last, len(lines), "PASS")


if __name__ == "__main__":
    for k in (150, 200):
        consume(Path(sys.argv[1]), k)

"""Sum the certified dyadic rows in Arb. check_sums.py uses integers only."""

import sys
from pathlib import Path
from profile_arb import B, check, ctx

S = 2**36


def low(key, head, vals):
    N, boxes, J, L = (468, 443402, 560, 492) if key == 150 else (625, 803454, 396, 354)
    check(
        head[:-1] == [key, ctx.prec, 4096, J, 2, 32, 16, 1024, N, boxes]
        and 0 < head[-1] < S // 2,
        "low parameter audit",
    )
    check(len(vals) == J, "number of bins")
    ar, edge, c = map(
        B, (".00615", ".463", ".217") if key == 150 else (".00218", ".268", ".153")
    )
    best = B(0)
    for i, row in enumerate(vals):
        check(len(row) == 3 and row[0] == i and min(row[1:]) > 0, "bin missing")
        w2 = (B(i + 1) / 4096) ** 2
        q = w2 / (edge**2 - w2)
        D = B(row[1]) / (2 * S) + B(".4") * q
        M = B(row[2]) / (2 * S) + c * q + B(".113" if key == 150 else ".108")
        t = w2 / ar
        bound = (
            B(".4")
            + D
            + M * M * t * max(B(0), (t - 1).upper()) / (B(".9") + B(".1") * t) ** 2
        )
        if i < L:
            check(bound < B(".99"), ("dipole", i, bound))
            best = max(best, bound.upper())
        if i + 1 == L:
            print(
                "low", key, "through", (i + 1) / 4096, "D", D, "M", M, "maximum", best
            )
        if i == J - 1:
            check(bound > 1, "failure control did not fire")
            print("unresolved", key, "bin", i, "sufficient bound", bound)


def tails(key, head, vals):
    n = 234 if key == 150 else 313
    check(head == [key, ctx.prec, n, 14] and len(vals) == n, "tail configuration")
    check(sum(r[1] for r in vals) == (55634 if key == 150 else 100695), "tiles")
    for i, r in enumerate(vals):
        check(len(r) == 45 and r[0] == i and min(r[1:]) > 0, "tail row")

    def maximum(i):
        return B(max(r[i] for r in vals)) / S

    def total(i):
        return sum(B(r[i]) / S for r in vals)

    check(
        maximum(4) < B(".45")
        and maximum(5) < B(".5")
        and maximum(6) < B("3.2")
        and maximum(7) < 1,
        "geometry",
    )
    print(
        "geometry",
        key,
        "kappa slope ratio, B times rates, g/g0, kappa",
        *[float(maximum(i)) for i in range(4, 8)],
    )
    cap = total(19)
    check(maximum(20) < B(".313") and cap < B(".218"), "slow band")
    low2 = B(2) / 3 + B(3) / 8 * B("3.7") * cap
    check(low2 < B(".97"), "low quadrupole")
    print("quadrupole 0 < omega <= 1/256", key, "cap", cap, "upper", low2)
    for d, o, z in [(1, 24, 192), (2, 64, 64)]:
        i = 9 + (d - 1) * 4
        r, h, v, p = map(total, range(i, i + 4))
        a, b = total(2), total(3)
        w0 = B(".2126" if key == 150 else ".1286")
        direct = (r + h) / o**2
        regular = (v + p / o) * B(o * z).log() / (2 * o)
        close = 2 * (a + b / o) / (z * o)
        others = 1 / (2 * w0 * o)
        value = direct + regular + close + others
        check(value < B(".98"), ("infinite tail", d, value))
        print(
            "tail",
            key,
            "degree",
            d,
            "omega >=",
            o,
            "parts",
            *[float(x) for x in (direct, regular, close, others)],
            "total",
            value,
        )


def read(path):
    with open(path) as f:
        return list(map(int, next(f).split())), [
            list(map(int, row.split())) for row in f
        ]


if __name__ == "__main__":
    root = Path(sys.argv[1])
    check(ctx.prec in (160, 224), "precision")
    for k in (150, 200):
        low(k, *read(root / f"low{k}.txt"))
        tails(k, *read(root / f"tails{k}.txt"))
    print("PASS interval arithmetic", ctx.prec)

"""Integer sweep. The sole transcendental operation here is the Arb log in the tail."""

from profile_arb import check, B, ctx
from pathlib import Path
import sys

SCALE = 2**32
F = 512
NF = 592
N = 192
END = 10
GROUPS = list(range(1, 9)) + [10, 12, 16, 20, 24, 32, 48, 64, 96, 128, 192]


def load_cover(path, key):
    with open(path) as f:
        params = list(map(int, next(f).split()))
        check(len(params) == 14, "header length")
        check(
            params[:9] == [key, ctx.prec, F, NF, 8, 32, 32, 32, 512],
            "configuration mismatch",
        )
        check(
            params[9:11] == ([468, 221827] if key == 150 else [625, 401878]),
            "grid totals",
        )
        check(all(0 < x < 50 * SCALE for x in params[-3:]), "high-frequency constant")
        E = {}
        for row in f:
            n, *vals = map(int, row.split())
            check(n in GROUPS and n not in E and len(vals) == 2 * NF, "group layout")
            check(all(0 < x < 10**4 * SCALE for x in vals), "interval range")
            E[n] = vals
        check(sorted(E) == GROUPS, "missing harmonic groups")
        return params[-3:], E


def high(key, values):
    G, H, U = [B(v) / SCALE for v in values]
    w = B(".2126" if key == 150 else ".1286")
    estimate = (G + U * (1 + 4 * END / w).log()) / (2 * END) + H / (END**2)
    print("infinite tail", key, "G H U", G, H, U, "omega >=", END, "upper", estimate)
    check(estimate < B(".99"), "high-frequency tail")


def assemble(key, E, mutate=False):
    # If k=3/2 the first cell is intersected with omega>w0.
    # The principal gap and its endpoint are also tested separately.
    check(sorted(E) == GROUPS and GROUPS[-1] == N, "harmonic coverage")
    w = 2126 if key == 150 else 1286
    j0 = w * F // 10000
    check(NF**2 * 3 > 4 * F**2 and N * w > 10000 * END, "global bounds")
    tail_den = ((N + 1) * w) ** 2 - (10000 * END) ** 2
    check(tail_den > 0, "tail denominator")
    tail = (10**8 * SCALE + tail_den - 1) // tail_den
    # Integer ceilings of the two static bounds.
    static = (605 * SCALE + 999) // 1000
    reduced = (50525 * SCALE + 99999) // 100000
    check(reduced * 100000 >= 50525 * SCALE, "static projection")
    vals = []
    for j in range(j0, END * F):
        a = b = 0
        for n in range(1, N + 1):
            i = j // n
            if i >= NF:
                continue
            x = E[next(g for g in GROUPS if g >= n)]
            d = n * n
            a += (x[2 * i] + d - 1) // d
            b += (x[2 * i + 1] + d - 1) // d
        z = reduced if key == 150 and 5 * (j + 1) <= 4 * F else static
        t = min(a, b + z) + tail
        if mutate:
            t *= 2
        check(
            0 < t and t * 100 < 99 * SCALE,
            ("response ceiling", key, j, a / SCALE, (b + z) / SCALE, t / SCALE),
        )
        vals.append((j, t, a, b, z))
    check(len(vals) == END * F - j0, "missing cell")

    def summary(block):
        j, t, a, b, z = max(block, key=lambda x: x[1])
        print(
            f"  [{block[0][0]}, {block[-1][0] + 1}] / {F}: worst j={j} ceiling={t}/{SCALE} ({t / SCALE:.8f}), direct={a / SCALE:.8f} excess={b / SCALE:.8f} static={z / SCALE:.8f}"
        )

    print("finite", key, len(vals), "closed cells, tail", tail, "/", SCALE)
    for i in [0, 1, 2, 3, 4, 5]:
        summary([v for v in vals if F * i <= v[0] < F * (i + 1 if i < 5 else END)])
    summary(vals)
    return vals


def verify(folder):
    for key in [150, 200]:
        values, E = load_cover(folder / f"{key}.txt", key)
        high(key, values)
        assemble(key, E)
        for label, fn in [
            ("deleted group", lambda: assemble(key, dict(list(E.items())[:-1]))),
            ("doubled response", lambda: assemble(key, E, True)),
            ("unbounded high tail", lambda: high(key, [100 * SCALE, *values[1:]])),
        ]:
            try:
                fn()
            except ArithmeticError as exc:
                print("REJECT", label, str(exc))
            else:
                raise ArithmeticError("mutation not detected")
        print("PASS continuum", key, ctx.prec, flush=True)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))

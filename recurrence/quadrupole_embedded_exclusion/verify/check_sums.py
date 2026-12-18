"""Independent reconstruction using only Python integers and Fraction, including all tail sums."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

U = 1 << 36
L = 1 << 19


def require(ok, why):
    if not ok:
        raise ValueError(why)


def integers(path):
    rows = []
    for line in path.read_bytes().splitlines():
        vals = line.split()
        require(vals and all(v.isdigit() for v in vals), "bad integer")
        rows.append(list(map(int, vals)))
    return rows


def check(root, k, bits):
    require(k in (150, 200) and bits in (160, 224), "model")
    n, m, b, d, r = (
        (234, 55634, 111135, 468, 882) if k == 150 else (313, 100695, 201242, 625, 1220)
    )

    def take(name, spec, start, stop, width, extra=None):
        data = integers(root / f"{name}{k}.txt")
        h = data.pop(0)
        if extra is not None:
            require(extra(h.pop()), name + " header enclosure")
        require(h == [k, bits] + spec, name + " setup")
        require(len(data) == stop - start, name + " missing rows")
        for i, z in enumerate(data, start):
            require(len(z) == width and z[0] == i, name + " entry")
            require(all(0 <= x < (1 << 63) for x in z), name + " range")
        return data

    pre = [64, 32, 256]
    low = take("low", pre + [29, 256, 0, 288, n, b, d], 0, 288, 2)
    kin = take("kin", pre + [24, 256, 288, 512, n, b, d], 288, 512, 2)
    slow = take(
        "slow", [64, 256, 8192, 1536, n, m], 0, 1536, 2, lambda x: 0 < 16 * x < 3 * U
    )
    trace = take(
        "trace",
        [1024, 128, 16, r, 512, 96, 576, 512],
        96,
        576,
        4,
        lambda x: 0 < 100 * x < 7 * U,
    )
    far = take("far", [64, 256, 16, 128, n, m, 356], 0, 356, 4)
    cells = integers(root / f"cells{k}.tsv")
    require(len(cells) == 2596, "ledger size")
    edge = 0
    worst = 0
    for i, (a, z, mode, s, p, q, y) in enumerate(cells):
        require(a == edge and z > a and 0 < y < 160 * U, "gap or non-strict test")
        if i < 1536:
            spec = [i, i + 1, 1, 81, low[i >> 5][1], slow[i][1]]
            v = F(9, 20) * F(9, 8) + F(spec[4] + spec[5], U)
        elif i < 2016:
            t, c, j, S = trace[i - 1536]
            require(0 <= j <= 1 and j <= c and c > 0 and S > 0, "invalid trace")
            spec = [t * 16, (t + 1) * 16, 2, S, low[t >> 1][1], 0]
            v = F(9 * S, 8 * U) + F(spec[4], U)
        elif i < 2240:
            t, K = kin[i - 2016]
            spec = [32 * t, 32 * (t + 1), 3, 40, K, 0]
            v = F(1, 4) + F(K, U)
        else:
            _, l, h, Y = far[i - 2240]
            require(l >= 256 and h == min(8192, l + max(1, l // 96)), "far scheduling")
            spec = [l * 64, h * 64, 4, 20, Y, 0]
            v = F(1, 8) + F(Y, U)
        require(
            [a, z, mode, s, p, q] == spec and 160 * U * v == y, "incorrect finite total"
        )
        worst = max(worst, y)
        edge = z
    require(edge == 64 * 8192, "last frequency")

    raw = take("inf", [n, 64, 128], 0, n, 13)
    deg = take("degree", [n, 64, 128, 256], 0, n, 261)
    require(
        sum(z[1] for z in raw) == m and all(a[1] == c[1] > 0 for a, c in zip(raw, deg)),
        "strip population",
    )
    cert = integers(root / f"tail{k}.tsv")
    require(
        len(cert) == 5 and cert[0] == [k, 1, 1, 64, 54, L], "sign, coupling or cutoff"
    )
    geom = list(map(max, zip(*(z[4:9] for z in raw))))
    require(cert[1] == geom, "geometry maxima")
    dr, vel, ratio, kap, inv = geom
    require(
        20 * dr < 9 * U
        and 2 * vel < U
        and 5 * ratio < 16 * U
        and kap < U
        and inv < 132 * U,
        "geometry",
    )
    nums = [sum(z[j] for z in raw) for j in [9, 10, 11, 12, 2, 3]]
    require(cert[2] == nums, "tail summands")
    R, S, V, P, W, B = nums
    # First-harmonic formula with log(4096) bounded by 208/25.
    cone = (
        F(1, 16)
        + F(R + S, 4096 * U)
        + F(208 * (64 * V + P), 25 * 8192 * U)
        + F(64 * W + B, 131072 * U)
    )
    require(64 * 5 <= 54 * 6, "cone rescaling")
    a = max(z[4] for z in deg)
    c = sum(z[2] for z in deg)
    t = sum(z[3] for z in deg)
    h = sum(max(z[i] for z in deg) for i in range(5, 261))
    require(
        cert[3] == [a, c, t, h]
        and 4 * a < 3 * U
        and c < 15000 * U
        and t < 13100 * U
        and h < 14 * 256 * U,
        "large degree data",
    )
    # log(2)=2 atanh(1/3), with an explicit rational tail bound.
    lo = sum(F(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(8))
    hi = lo + F(2, 17 * 3**17) * F(9, 8)
    require(F(69, 100) < lo < hi < F(7, 10) and 12 * hi < F(208, 25), "log constants")
    require(1 + F(1, 5) + F(1, 50) > F(50, 41) and L > 700**2, "kernel constants")
    log = F(133, 10)
    J = F(130, 100) + F(41, 100) * log
    base = F(10 + 5 * (L // 2), L**2) + F(600000000000, L**3) + F(6000000000, L**2)
    common = 4 * log * J / (L * U)
    high = base + common * (F(c, L) + F(t, 28))
    outer = F(h, 4 * U * L) * (4 * log + F(17, 20) * J * (4 * log + F(21, 5)))
    inner = F(700000000, L**2) + F(62000000000, 700 * L**2) * (1 + log)
    lowfreq = base + common * (F(c, L) + F(t, 43)) + outer + inner
    ends = [-((-x.numerator * U) // x.denominator) for x in [cone, high, lowfreq]]
    require(cert[4] == ends and min(ends) > 0 and max(ends) < U, "tail totals")
    return worst, ends


if __name__ == "__main__":
    dirs = [Path(x) for x in argv[1:]]
    require(len(dirs) == 2, "two precisions")
    for k in (150, 200):
        for folder, bits in zip(dirs, (160, 224)):
            worst, tails = check(folder, k, bits)
            print(
                "PASS",
                k,
                bits,
                "2596 cells, maximum numerator",
                worst,
                "over",
                160 * U,
                "tails",
                tails,
                "over",
                U,
            )
        for name in ("slow", "low", "trace", "kin", "far", "inf", "degree"):
            x, y = [integers(d / f"{name}{k}.txt") for d in dirs]
            # The second header entry is the precision, checked in take().
            x[0][1] = y[0][1]
            require(x == y, "precision disagreement in raw " + name)
        for name in ("cells", "tail"):
            x, y = [(d / f"{name}{k}.tsv").read_bytes() for d in dirs]
            require(x == y, "precision disagreement")
    print("PASS independent integer replay and byte identity")

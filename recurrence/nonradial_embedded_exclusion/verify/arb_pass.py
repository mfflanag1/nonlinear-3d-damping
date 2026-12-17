"""Interval inputs for both stars. Keep every decision active under python -O."""

from pathlib import Path
import sys
import flint
from profile_arb import Profile, check, ctx, B, power, one
from tables import table
from dipole_arb import slope, index
from twist_arb import twist
from period_arb import period


def extras(S):
    # These imply the slow-band derivative estimate and translation normalization.
    N = 4096
    mt = mr = lower = mrl = norm2 = B(0)
    m = n = B(0)
    p = S.p
    for i in range(N):
        a, b = S.R * i / N, S.R * (i + 1) / N
        r = a.union(b)
        y = S.y(a)
        z = S.A(a)
        mu = p * y ** (p - 1)
        mt += mu * b**4 * z * z
        mr += mu * b**4
        norm2 += mr * mu * b
        if i + 1 < N:
            mrl += p * S.y(b) ** (p - 1) * a**4
            lower += p * S.y(b) ** (p - 1) * a**4 * S.A(b) ** 2
        if r.upper() < one / 4:
            y, A, d, da, dd, dda, ddd = S.centre(r.upper())
        elif i < N - 1:
            y, A, d, da, dd, dda, ddd = S.shape(r)
        else:
            A = S.A(r)
            d = B(0).union(power(y, p))
            da = (d - 3 * A) / (2 * r * r)
            dd = -p * B(0).union(y ** (p - 1)) * A / 2
            dda = (dd - 5 * da) / (2 * r * r)
            ddd = p * (p - 1) * B(0).union(y ** (p - 2)) * A * A / 4 + dd * da / A
        u = -(da + dd) / (A + d)
        v = -(dda + ddd) / (da + dd)
        check(u > 0 and u < 1 and v > 0 and v < 2, ("log derivative", i, u, v))
        m = max(m, u.upper())
        n = max(n, v.upper())
    mt *= S.R / N
    mr /= 3 * S.R * S.R * N
    lower *= S.R / N
    mrl /= 3 * S.R**2 * N
    norm2 *= 2 / (9 * S.R * N * N)
    beta = 3 * S.R**3 * S.A(S.R) ** 2 / mt
    sh = B(".1")
    ub = (norm2 - 2 * sh * mrl + sh**2 - (1 - sh) ** 2 * beta).sqrt()
    print(
        "static moment norm squared <=",
        norm2,
        "projection >=",
        beta,
        "shifted bound",
        ub,
        flush=True,
    )
    check(ub < B(".113" if S.key == 150 else ".108"), "static moment test")
    print(
        "log derivative sup",
        m,
        n,
        "bounds on t^2",
        lower,
        mt,
        "K0[unit r]",
        mr,
        flush=True,
    )
    t, r, ar = (
        (".576", ".117", ".00615") if S.key == 150 else (".488", ".058", ".00218")
    )
    check(
        lower > B(".47") and mt < B(t) and mr < B(r) and S.A(S.R) > B(ar), "constants"
    )
    check(
        S.A(S.R) < B(ar) + B(".00001") and S.R**3 * S.A(S.R) < B("2.1"),
        "surface parameters",
    )
    check(S.A(S.C).sqrt() > B(".195" if S.key == 150 else ".125"), "circle threshold")


def run(folder):
    print("python-flint", flint.__version__, "bits", ctx.prec, flush=True)
    check(ctx.prec in (160, 224), "precision")
    for key in (150, 200):
        S = Profile(key)
        S.certify()
        W = period(S).sqrt()
        Pc = S.A(S.C).sqrt()
        w = (S.A(S.C) + power(S.y(S.C), S.p)).sqrt() - Pc
        w0, w1 = (".2126", ".03846") if key == 150 else (".1286", ".01095")
        check(B(w0) < W and W < B(w0) + B(".0002"), "radial")
        check(B(w1) < w and w < B(w1) + B(".00001"), "dipole")
        extras(S)
        index(S, 1, ".4", "0", 1)
        index(S, 2, ".5", "0", 0)
        slope(S)
        index(S, 1, ".99", ".16", 1)
        twist(S)
        table(key, folder / f"{key}.bin")
        print("PASS interval prerequisites", key, flush=True)


if __name__ == "__main__":
    run(Path(sys.argv[1]))

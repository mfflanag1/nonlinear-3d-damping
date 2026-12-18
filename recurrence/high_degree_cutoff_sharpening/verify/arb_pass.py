"""Validated profile, static comparison and action derivatives for both models."""

from pathlib import Path
import sys
import flint
from profile_arb import Profile, check, ctx, B, power, one
from tables import table
from sturm import index
from twist_arb import twist
from period_arb import radial


def extras(S):
    N = 4096
    p = S.p
    t = B(0)
    for i in range(N):
        a, b = S.R * i / N, S.R * (i + 1) / N
        r = a.union(b)
        if r.upper() < one / 4:
            y, A, d, da, dd, dda, ddd = S.centre(r.upper())
        elif i < N - 1:
            y, A, d, da, dd, dda, ddd = S.shape(r)
        else:
            y = S.y(a)
            A = S.A(r)
            d = B(0).union(power(y, p))
            da = (d - 3 * A) / (2 * r * r)
            dd = -p * B(0).union(y ** (p - 1)) * A / 2
            dda = (dd - 5 * da) / (2 * r * r)
            ddd = p * (p - 1) * B(0).union(y ** (p - 2)) * A * A / 4 + dd * da / A
        u = -(da + dd) / (A + d)
        v = -(dda + ddd) / (da + dd)
        check(
            u > 0 and u < 1 and b * b * u < 2 and v > 0 and v < 2, ("log derivative", i)
        )
        check(b * b * A < 1, ("circular speed", i))
        t = max(t, (b * b * p * S.y(a) ** (p - 1)).upper())
    print("r^2 p y^(p-1) upper", t)
    check(t < 5 and S.A(S.R) > one / 512 and S.R < 10, "global comparisons")
    check(2 * B.pi() / radial(S, None, 32768) > one / 8, "minimum radial frequency")
    check(S.C**2 * S.A(S.C).sqrt() < 3, "angular momentum cap")
    print("PASS T < 51, Lc < 3, s A < 1, s(-H'/H) < 2")
    index(S, 2, ".45", 0, 0)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    print("python-flint", flint.__version__, "bits", ctx.prec, flush=True)
    check(ctx.prec in (160, 224), "precision")
    for k in (150, 200):
        S = Profile(k)
        S.certify()
        extras(S)
        twist(S)
        table(k, dest / f"{k}.bin")
        print("PASS interval prerequisites", k, ctx.prec, flush=True)

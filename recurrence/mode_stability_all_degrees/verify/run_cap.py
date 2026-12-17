"""One logic path for positive and negative tests of the radial gap."""

import flint
from profile_arb import Profile, check, ctx
from period_arb import period
from radial_arb import upper, lower
from twist_arb import twist
from dipole_arb import slope, dipole


def certify(key):
    S = Profile(key)
    S.certify()
    W = period(S)
    if key != 200:
        static = upper(S)
        alpha = lower(S, W)
        check(alpha * static < 1, "static control margin")
        print(
            "EXPECTED EXCLUSION FAILURE", key, "alpha", alpha, "radial crossing proved"
        )
    if key != 101:
        check(upper(S, W) < 1, "edge exclusion")
        slope(S)
        dipole(S)
        twist(S)
        print("PASS", key, "radial / dipole / curvature")


if __name__ == "__main__":
    print("python-flint", flint.__version__, "bits", ctx.prec)
    check(ctx.prec >= 128, "insufficient precision")
    for k in [101, 150, 200]:
        certify(k)

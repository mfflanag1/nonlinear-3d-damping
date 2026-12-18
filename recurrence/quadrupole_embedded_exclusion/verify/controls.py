"""Exact angular and sign controls plus an Arb trial in the two real profiles."""

from fractions import Fraction as F
from profile_arb import Profile, B, check, ctx


def must_fail(name, call):
    try:
        call()
    except ArithmeticError as msg:
        print("REJECT", name, msg)
        return
    raise RuntimeError("false acceptance " + name)


def synthetic(w, alpha, sign=1, c=F(3, 2), leak=0, blanket=False):
    # x in [1,2], coupled to five copies of a two-dimensional field.
    # First forcing is a(x)=x^2-w^2, second b(x)=x-c. Candidate phase 1.
    check(1 < w < 2 and w != c, "location or second trace")
    check(not blanket, "blanket continuum rejection would lose this mode")
    ma = F(7, 3) - w * w + leak
    check(sign * alpha * ma * leak == 0, "nonzero first-coordinate forcing on a pole")
    mb = F(3, 2) - c
    check(sign * alpha * ma == 1, "changed diagonal equation")
    check(sign * alpha * mb == 0, "leakage to the other field test")
    # Test the actual coefficients of x^2,x,1 in the eigenidentity.
    for vec in [tuple(int(i == j) for i in range(5)) for j in range(5)] + [
        (3, -2, 1, 7, 9)
    ]:
        for v in vec:
            check(
                (
                    sign * alpha * v * ma,
                    sign * alpha * v * mb,
                    -sign * alpha * v * ((w * w - leak) * ma + c * mb),
                )
                == (v, 0, -w * w * v),
                "quadrupole operator equation",
            )
    print("ACCEPT exact embedded quadrupole quintet", w, "coupling", alpha)


def star(key):
    # For the actual stars a changed-coupling static majorant can exceed one.
    # Use psi=r^2 on [0,R] with decaying continuation.
    S = Profile(key)
    dr = S.R / 2048
    j = B(0)
    for i in range(2047):
        a, b = i * dr, (i + 1) * dr
        j += S.p * S.y(b) ** (S.p - 1) * (b**7 - a**7) / 7
    lower = j / (5 * S.R**5)
    check(lower > 0 and 1024 * lower > 1, "static sensitivity")
    print("static trial lower sum", key, ctx.prec, lower)
    must_fail(
        "reuse unit static majorant at factor 1024",
        lambda: check(1024 * lower < 1, "trial exceeds one"),
    )


if __name__ == "__main__":
    for w in (F(5, 4), F(4, 3)):
        alpha = 1 / (F(7, 3) - w * w)
        synthetic(w, alpha)
        must_fail("sign", lambda: synthetic(w, alpha, -1))
        must_fail("coupling", lambda: synthetic(w, alpha + F(1, 1000)))
        must_fail("omit a field equation", lambda: synthetic(w, alpha, c=F(7, 4)))
        must_fail("leaked trace", lambda: synthetic(w, alpha, leak=F(1, 4096)))
        must_fail("blanket rejection", lambda: synthetic(w, alpha, blanket=True))
    for key in (150, 200):
        star(key)

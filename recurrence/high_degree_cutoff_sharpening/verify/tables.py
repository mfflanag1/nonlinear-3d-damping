"""Arb enclosures at dyadic radii and trigonometric knots for the interval cover."""

from profile_arb import B, ctx, pi, check, one, Profile, power
import struct, sys

RGRID = 4096
SIN = 65536


def table(key, path):
    S = Profile(key)
    check(key in (150, 200), "unsupported star")
    beta = S.k.gamma() * B("1.5").gamma() / S.p.gamma()
    coef = S.p / (2 * B(2).sqrt() * beta)
    # Binary export of dyadics. Each containment is checked back in Arb.
    with open(path, "wb") as f:

        def write(z):
            check(z.is_finite(), "invalid ball")
            a, b = float(z.lower()), float(z.upper())
            a -= abs(a) * 2**-50 + 2**-95
            b += abs(b) * 2**-50 + 2**-95
            check(B(a) < z and B(b) > z, (a, b, z))
            f.write(struct.pack("=dd", a, b))

        for x in (B(key), B(ctx.prec), B(RGRID), B(SIN), pi, S.R, S.C, coef):
            write(x)
        for i in range(10 * RGRID + 1):
            x = B(i) / RGRID
            y, v = S.raw(x)
            z = x * x
            if x < one / 64:
                _, A, rho, da, dr, _, _ = S.centre(x)
            else:
                A = (y - v) / z
                if y > 0:
                    rho = power(y, S.p)
                    dr = -S.p * y ** (S.p - 1) * A / 2
                else:
                    t = max(B(0), y.upper())
                    rho = B(0).union(power(t, S.p))
                    dr = -S.p * B(0).union(t ** (S.p - 1)) * A / 2
                da = (rho - 3 * A) / (2 * z)
            H = (A + rho) / 2
            m = -(da + dr) / 2
            check(H > 0 and m > 0, ("shape", i))
            for value in (-2 * z * y, -y - v, H, m):
                write(value)
        for j in range(SIN + 1):
            write((B(j) / (2 * SIN)).sin_pi())
    print(
        "Arb tables",
        key,
        ctx.prec,
        "coefficient",
        coef,
        "radial step",
        1 / RGRID,
        "quarter wave",
        SIN,
        flush=True,
    )


if __name__ == "__main__":
    table(int(sys.argv[1]), sys.argv[2])

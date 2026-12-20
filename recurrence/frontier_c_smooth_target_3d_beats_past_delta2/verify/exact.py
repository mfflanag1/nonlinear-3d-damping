"""Offline finite rational diagnostics for 17D. No theorem uses these tests."""

from fractions import Fraction as F
from math import comb, factorial


def require(good, message):
    if not good:
        raise ArithmeticError(message)


def cadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def cscale(x, a):
    return x * a[0], x * a[1]


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[1] * b[0] + a[0] * b[1]


def cpow(a, n):
    value = (F(1), F(0))
    for _ in range(n):
        value = cmul(value, a)
    return value


def trig_moment(j, k):
    """Normalized circle integral of cos^j sin^k."""
    if j % 2 or k % 2:
        return F(0)
    a, b = j // 2, k // 2
    return F(factorial(j) * factorial(k),
             4 ** (a + b) * factorial(a) * factorial(b) * factorial(a + b))


def circle_integral(p, q, d):
    value = (F(0), F(0))
    for j in range(d + 1):
        scalar = comb(d, j) * trig_moment(j, d - j)
        term = cmul(cpow(p, j), cpow(q, d - j))
        value = cadd(value, cscale(scalar, term))
    return value


def funk():
    # p,q,n are the columns of R_z(a) R_y(b), keeping only x+iy.
    # P_d(0) is computed by the three-term recurrence, independently
    # of the integral over the tilted great circle.
    values = [F(1), F(0)]
    for j in range(1, 65):
        values.append(-F(j, j + 1) * values[-2])
    tested = rejected = 0
    for num, den in ((1, 2), (2, 5), (4, 7)):
        t = F(num, den)
        az = ((1 - t*t)/(1 + t*t), 2*t/(1 + t*t))
        cb, sb = F(5, 13), F(12, 13)
        p, q, n = cscale(cb, az), (-az[1], az[0]), cscale(sb, az)
        for d in (1, 2, 3, 4, 6, 8, 10, 12, 16, 24, 32):
            observed = circle_integral(p, q, d)
            expected = cscale(values[d], cpow(n, d))
            require(observed == expected, "tilted great-circle mean")
            require(observed != cpow(n, d), "missing circle factor accepted")
            tested += 1
            rejected += 1
    # Integrate the real sectoral harmonic squared in height and azimuth.
    # The angular norm costs d^{-1/4}, P_d(0) costs d^{-1/2}, and
    # the dual test costs d^{-1}. Check the fourth power of their product.
    for d in range(2, 65, 2):
        norm2 = sum(F((-1)**j * comb(d, j), 2*j + 1)
                    for j in range(d + 1)) / 2
        require(norm2 == F(4**d, 2*(2*d + 1)*comb(2*d, d)),
                "sectoral norm mismatch")
        scaled = d**7 * (values[d]**2 * norm2 / d**2)**2
        require(F(1, 32) < scaled < F(1, 8), "projection loss mismatch")
    print(f"Funk means {tested} exact | omitted projection rejected {rejected}"
          " | sectoral norms and d^(-7/4) scale 32")


def p_fourier(j, m):
    """Coefficient of exp(i*m*theta) in P_j(cos theta) by Rodrigues."""
    result = F(0)
    for k in range(j // 2 + 1):
        a = j - 2*k
        if a >= m and (a-m) % 2 == 0:
            factor = F((-1)**k * factorial(2*j-2*k),
                       2**j * factorial(k) * factorial(j-k) * factorial(a))
            result += factor * F(comb(a, (a-m)//2), 2**a)
    return result


def screen():
    checked = 0
    for d in (2, 4, 6, 8, 10, 16, 24):
        for m in (d, 2*d):
            for j in range(m):
                require(p_fourier(j, m) == 0, "screening below longitude")
                checked += 1
            require(p_fourier(m, m) == F(comb(2*m, m), 4**m),
                    "onset of Newton multipoles")
        # A cyclic nonaxial mode on an equatorial source ring at radius 1.
        # Compare the retained potential tail with the geometric bound.
        ratio = F(2, 3)
        tail = sum(p_fourier(j, d) * ratio**j for j in range(d, d+24))
        require(0 < tail < ratio**d / (1-ratio), "geometric tail")
        # Keeping the axial mode leaves a nonconstant quadrupole. Keeping
        # only a low longitude also violates the proposed d-Poincare bound.
        require(p_fourier(2, 0) != 0, "axial leakage missed")
        spectrum = {d: F(2, 7), 2*d: F(1, 10), 4*d: F(1, 16)}
        def margin(modes):
            return sum((m*m-d*d)*a*a for m, a in modes.items())
        require(margin(spectrum) > 0, "nonaxial Poincare inequality")
        require(margin({**spectrum, 1: F(1)}) < 0, "low mode not detected")
    print(f"Newton coefficients {checked} forbidden, 14 onsets, 7 tails"
          " | axial and low-longitude controls rejected")


# Taylor jets through degree three in t=1/l, with exact coefficients.
# Evaluate the *unfactored* three-band recurrence of [A,z] on g_l=l^a.
ONE = (F(1), F(0), F(0), F(0))


def add(*terms):
    return tuple(sum(column) for column in zip(*terms))


def scale(x, jet):
    return tuple(x*c for c in jet)


def product(*terms):
    out = ONE
    for jet in terms:
        out = tuple(sum(out[k]*jet[j-k] for k in range(j+1)) for j in range(4))
    return out


def binomial(shift, exponent):
    """(1 + shift*t)^exponent."""
    out = [F(1)]
    for j in range(1, 4):
        out.append(out[-1] * shift * (F(exponent)-j+1) / j)
    return tuple(out)


def q_jet(shift, u):
    # q_{l+k}^2 = ((1+(k+1)t)^2-u^2 t^2)/(4(1+(k+1)t)^2-t^2).
    square = binomial(shift+1, 2)
    numerator = add(square, (0, 0, -u*u, 0))
    denominator = add(scale(4, square), (0, 0, -1, 0))
    q = [F(1, 2), F(0), F(0), F(0)]
    for j in range(1, 4):
        q[j] = (numerator[j] - product(denominator, q, q)[j]) / 4
    require(product(denominator, q, q) == numerator, "Jacobi square root")
    return q


def jacobi_jet(u, r, a):
    def z(k):
        return q_jet(k, u)
    def a_plus(k):
        return product(z(k), binomial(k, r))
    def g(k):
        return binomial(k, a)
    def apply(k, sign, coeff, arg):
        return add(product(coeff(k), arg(k+1)),
                   scale(sign, product(coeff(k-1), arg(k-1))))
    az = apply(0, -1, a_plus, lambda k: apply(k, 1, z, g))
    za = apply(0, 1, z, lambda k: apply(k, -1, a_plus, g))
    return add(az, scale(-1, za))


def polar():
    tested = 0
    for u in (1, 2, 3, 4, 8, 24):
        for r in (2*u, 2*u+1, 2*u+2, F(3, 2)):
            a = 1 - F(r, 2)
            coefficient = u*u - F((r-1)**2, 4)
            require(jacobi_jet(u, r, a) == (0, 0, 0, coefficient),
                    "Jacobi cubic coefficient")
            # A label multiplier independent of degree cancels from
            # this quotient. Moving the Hardy exponent does not.
            require(jacobi_jet(u, r, a+1)[3] == coefficient-r,
                    "wrong power was indistinguishable")
            tested += 1
        require(jacobi_jet(u, 2*u+1, F(1, 2)-u)[3] == 0,
                "strictness at the polar threshold")
        require(jacobi_jet(u, 2*u+2, -u)[3] < 0, "negative polar control")
    print(f"Jacobi Laurent coefficients {tested} exact"
          " | wrong Hardy powers, strict endpoints and larger powers rejected")


def compression():
    # Finite-dimensional control for the two orthogonality conditions.
    # Rational skew and symmetric tridiagonal matrices test just this
    # linear algebra step, independently of the asymptotic coefficient.
    v = tuple(map(F, (1, 2, -1, 3, 1, 2, 4, -1, 3, 1, 5, 2, 1, 3, 1)))
    starts = (1, 7, 13)
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))
    def project(x):
        coef = dot(x, v) / dot(v, v)
        return tuple(a-coef*b for a, b in zip(x, v))
    def tri(x, sign, power):
        xp = (F(0), *x, F(0))
        return tuple(F((j+2)**power)*xp[j+2] +
                     sign*F((j+1)**power)*xp[j] for j in range(len(x)))
    def skew(x):
        return tri(x, -1, 2)
    def symmetric(x):
        return tri(x, 1, 1)
    def pairing(x, p):
        y = p(x)
        return (dot(y, skew(p(symmetric(y))))
                - dot(y, symmetric(p(skew(y)))))
    def lift(coords):
        x = [F(0)]*len(v)
        for j, c in zip(starts, coords):
            x[j] = c
        return tuple(x)
    a, b, c = (v[j] for j in starts)
    d, e, f = (-skew(v)[j] for j in starts)
    y = lift((b*f-c*e, c*d-a*f, a*e-b*d))
    wrong = lift((b, -a, F(0)))
    require(dot(y, y) > 0 and project(y) == y and project(skew(y)) == skew(y),
            "two constraints did not hold")
    require(pairing(y, project) == pairing(y, lambda x: x),
            "compressed commutator")
    require(project(wrong) == wrong and
            pairing(wrong, project) != pairing(wrong, lambda x: x),
            "one constraint accidentally sufficed")
    print("Compressed pairing exact under two constraints"
          " | deleting only the tangent from y rejected")


def radial():
    # Rational orthonormal frame. For a traceless quadratic W, use its
    # exact centered difference and a direct circle average in the plane
    # perpendicular to each n. Compute both radial-test obstructions.
    e = (F(1, 3), F(2, 3), F(2, 3))
    n = (F(2, 3), F(1, 3), -F(2, 3))
    c = (-F(2, 3), F(2, 3), -F(1, 3))
    def difference(w, x, y):
        return (w(tuple(a+b for a, b in zip(x, y)))
                - w(tuple(a-b for a, b in zip(x, y)))) / 2
    def torque(w):
        # H(n) is the average over span(e,c). Since a quarter turn
        # about e sends n to c and c to -n, the change of H involves c.
        return difference(w, e, n) * (-difference(w, c, n)/2)
    def time_term(w):
        return (w(e)+w(c))/2 - w(e)
    def sine(x):
        return 2*x[0]*x[1]
    def cosine(x):
        return x[0]**2-x[1]**2
    def radial_quadratic(x):
        return sum(y*y for y in x)
    require((sine(e)+sine(c))/2 == -sine(n)/2, "Funk tilt at d=2")
    require(torque(sine) != 0 and torque(radial_quadratic) == 0,
            "tangential torque test")
    require(time_term(sine) != time_term(cosine)
            and time_term(radial_quadratic) == 0, "temporal test")
    print(f"Radial interior pair torque={torque(sine)},"
          f" time difference={time_term(sine)-time_term(cosine)}"
          " | isotropic controls vanish")


def margins(mass, width, degree):
    # A=T^-mass, h=T^-width, d comparable to T^degree.
    # The Newton bound is H <= C(T^(3/2) A + A h^(-2/3)).
    force = mass - max(F(3, 2), 2*width/3)
    return {
        "launch": mass - 2*width - 1,
        "spread": width - 1,
        "interior": 2*degree - 1,
        "orbit": force - 4,
        # All unit degree-d test gradients cost d^{3/2} in L^infinity.
        # Compare their errors with the peak size A d^{-3/4}.
        "duality": force - 2 - F(9, 4)*degree,
    }


def powers():
    a, h, d = F(6), F(2), F(1, 2)
    good = margins(a, h, d)
    # The equality in the interior cost is intentional. The multiplier
    # of sqrt(T) must be chosen to beat the propagation constant.
    require(good["interior"] == 0, "screening balance")
    require(min(v for key, v in good.items() if key != "interior") > 0,
            "strict margin")
    require(a + F(7, 4)*d == F(55, 8), "fitted-gap exponent")
    for aa, hh, dd, key in (
        (5, h, d, "orbit"), (a, 1, d, "spread"),
        (a, 3, d, "launch"), (a, h, F(2, 5), "interior"),
        (a, h, F(3, 2), "duality"),
    ):
        require(margins(F(aa), F(hh), F(dd))[key] <= 0, f"unsafe {key}")
    print("Scale margins " + ", ".join(f"{k}={v}" for k, v in good.items())
          + " | 5 adverse powers rejected | gap exponent 55/8")


if __name__ == "__main__":
    funk()
    screen()
    polar()
    compression()
    radial()
    powers()

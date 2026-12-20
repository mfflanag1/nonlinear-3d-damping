"""Independent algebraic and orbit checks. No output is a proof input."""
from fractions import Fraction as F
from itertools import accumulate, product
from math import ceil, cos, exp, factorial, pi, sin


def first_nonlinear(n):
    """Coefficient in units of i*pi at unit twist and unit real carrier."""
    length = n + 2
    total = F()
    for steps in product((-1, 1), repeat=length):
        path = list(accumulate(steps))
        if path[-1] != n or min(path) >= 0:
            continue
        assert path[0] == -1 and all(v >= 0 for v in path[1:])
        # Eliminate the first duration by the zero phase equation.
        weights = [1 + v for v in path[1:]]
        terms = {(0,) * (length - 1): -2 * steps[0]}
        for j in range(1, length):
            poly = {}
            for powers, c in terms.items():
                for k in range(j, length):
                    exponents = list(powers)
                    exponents[k - 1] += 1
                    idx = tuple(exponents)
                    poly[idx] = poly.get(idx, 0) - c * path[k] * steps[j]
            terms = poly
        for powers, c in terms.items():
            term = F(c, factorial(len(weights) + sum(powers)))
            for p, w in zip(powers, weights):
                term *= F(factorial(p), w ** (p + 1))
            total += term
    return total


def scattering():
    """Compare work computed by varying the field with the phase formula."""
    signs = set()
    for p in (F(1, 2), F(2)):
        # One-dimensional exact real/imaginary pairs, T=b=1 and c=0.
        d = p * p + 1
        qr, qi = p / d, 1 / d
        rr, ri = 1 - qi, qr
        mod2 = rr**2 + ri**2
        # Linear coefficient of |r-i Q |r|^2 r h|^2 - h |r|^4.
        direct = 2 * qi * mod2**2 - mod2**2
        paired = -mod2 * (rr**2 - ri**2)
        assert direct == paired and direct != -mod2**2
        assert (1 - 2 * qi)**2 + (2 * qr)**2 == 1
        signs.add(direct > 0)
    assert len(signs) == 2


def circular_check():
    """Test the sign polynomial and the inverse-series coefficient."""
    for p, a, b in product((F(5, 2), F(25001, 10000)), (F(1, 5), F(6)),
                           (F(1, 10), F(2), F(3))):
        h = b + 1
        j = -(a + 2) * b - 6
        k = b * ((1 - 1 / p) * a**2 + (4 - b) * a + 8) + 36
        theta = (4 * (3 - b) * (b + 6) + a * b * (3 * b**2 + 11 * b + 48)
                 + a**2 * b * (5 * b - 3 * (1 - 1 / p) * (b + 1)))
        assert theta == 5 * j**2 - 3 * h * k and theta > 0
        c2, c3 = -j / (6 * h), theta / (72 * h**2)
        assert h * (c2**2 + 2 * c3) / 2 + j * c2 / 2 + k / 24 == 0


def moments(s, step, nphi, widths):
    """Direct backward RK4, with Gaussian detuning cutoffs and reversal symmetry."""
    total = [[0.0, 0.0] for _ in widths]
    for j in range(ceil(6 * widths[-1] / step) + 1):
        y = j * step
        n = max(24, ceil(3 * s * y))
        h = -s / n
        c1, c2 = 0.0, 0.0
        for k in range(nphi):
            psi = 2 * pi * k / nphi
            a, b = psi, y
            for _ in range(n):
                u1 = 2 * sin(a)
                v2 = b + h * u1 / 2
                u2 = 2 * sin(a + h * b / 2)
                v3 = b + h * u2 / 2
                u3 = 2 * sin(a + h * v2 / 2)
                v4 = b + h * u3
                u4 = 2 * sin(a + h * v3)
                a += h * (b + 2 * (v2 + v3) + v4) / 6
                b += h * (u1 + 2 * (u2 + u3) + u4) / 6
            # Subtract the same quadrature on the unaccelerated orbit.
            x = h * y / 2
            scale = x * (2 + cos(x)) / (3 * sin(x)) if j else 1
            free = 2 * (cos(psi - s * y) - cos(psi)) / y if j else 2 * s * sin(psi)
            shifted = y - b - scale * free
            c1 -= shifted * sin(psi)
            c2 -= shifted * sin(2 * psi)
        for width, out in zip(widths, total):
            w = (2 if j else 1) * step * exp(-0.5 * (y / width)**2) / nphi
            out[0] += c1 * w
            out[1] += c2 * w
    return total


def compensation():
    """Compare cumulative flux with a count of particles crossing action zero."""
    # At q=nu=1, s=1, an orbit which crosses zero has |y|<=2.
    # Independent backward kick-drift-kick samples in the final coordinates.
    ntheta, ntime, half = 96, 100, 96
    dt, dy = -1/ntime, 2/half
    flux = 0.
    triangle = 0.
    for j in range(ntheta):
        theta = 2*pi*(j+0.5)/ntheta
        a, b = theta, 0.
        for k in range(ntime):
            b += dt*sin(a)
            a += dt*b
            b += dt*sin(a)
            flux += (0.5 if k+1 == ntime else 1)*2*sin(theta)*b*dt/ntheta
        for k in range(-half, half):
            y = (k+0.5)*dy
            a, b = theta, y
            for _ in range(ntime):
                b += dt*sin(a)
                a += dt*b
                b += dt*sin(a)
            if b*y < 0:
                triangle += dy*abs(b)/ntheta
    assert abs(triangle-flux) < 2.e-4
    assert min(flux, triangle) > 0.5  # zero mean would give zero deficit
    print(f"deficit at s=1, r=0: crossings={triangle:.5f}, flux={flux:.5f}")


def checks():
    coeff = first_nonlinear(1), first_nonlinear(2)
    assert coeff == (F(1, 48), -F(1, 720))
    assert -2 * coeff[0] / 5 == -F(1, 120)
    compensation()
    scattering()
    circular_check()
    print("Integrated harmonics / (i pi), exact:", *coeff)
    print("Projected work, both scalar phases and circular expansion: pass")
    # Extrapolate against inverse squared width for a diagnostic only.
    for s in (0.7, 0.9):
        data = moments(s, 0.75, 16, (6, 12, 24))
        ratios = []
        for k in (0, 1):
            estimate = (data[0][k] - 20 * data[1][k] + 64 * data[2][k]) / 45
            target = pi * float(coeff[k]) * s**(4 + 2 * k)
            assert abs(estimate / target - 1) < 0.02
            assert abs(estimate) > 0.95 * abs(target)  # linear replacement fails
            assert abs(estimate + target) > 1.9 * abs(target)  # reversed sign fails
            ratios.append(f"{estimate / target:.5f}")
        print(f"RK4 / leading moments at s={s}:", *ratios)


if __name__ == "__main__":
    checks()

"""Numerical controls for finite-chain geometry, not inputs to the argument."""
import cmath
from functools import lru_cache
from math import cos, exp, pi, sin, sqrt


def require(value, name):
    if not value:
        raise ArithmeticError(name)


def gauss(n):
    """Nodes and weights for probability area after longitude averaging."""
    for i in range(n):
        t = cos(pi * (i + 0.75) / (n + 0.5))
        for _ in range(15):
            a, b = 1.0, t
            for j in range(2, n + 1):
                a, b = b, ((2 * j - 1) * t * b - (j - 1) * a) / j
            der = n * (a - t * b) / (1 - t * t)
            dt = b / der
            t -= dt
            if abs(dt) < 2e-16:
                break
        yield t, 1 / ((1 - t * t) * der * der)


def legder(r, p, z):
    # Associated Legendre recurrence, divided by the common sectoral coefficient.
    if r == p:
        return 1.0
    f, g = 1.0, (2 * p + 1) * z
    for j in range(p + 2, r + 1):
        f, g = g, ((2 * j - 1) * z * g - (j + p - 1) * f) / (j - p)
    return g


@lru_cache(None)
def circle(p, a, t):
    """Fourier extraction on a Cartesian rotated great circle at zero longitude."""
    n = 64
    val = 0j
    for j in range(n):
        phase = 2 * pi * j / n
        horizontal = t * cos(phase) + 1j * sin(phase)
        vertical = -sqrt(1 - t * t) * cos(phase)
        harm = horizontal ** p * legder(p + a, p, vertical)
        val += harm * cmath.exp(-1j * p * phase)
    return val / (n * legder(p + a, p, 0))


def orientations():
    nodes = list(gauss(40))
    maxerr = 0.0
    tested = 0
    for ell in (1, 2, 3):
        for m in range(2, 5):
            p = ell * m
            base = 1 / (2 * p + 1)
            for a in (0, 2, 4):
                observed = sum(wt * (circle(p - ell, a, t) * circle(ell, 0, t)).conjugate()
                               * circle(p, 0, t) for t, wt in nodes)
                fraction = 1.0
                for j in range(a):
                    fraction *= (2 * ell - j) / (2 * p + 2 + j)
                expected = base * fraction
                maxerr = max(maxerr, abs(expected - observed))
                tested += 1
            # Omitting the complex conjugate on the old packet kills the longitude mean.
            wrong = sum(cmath.exp(2j * ell * 2 * pi * j / 32) for j in range(32)) / 32
            require(abs(wrong) < 1e-13 and base > 0.03, "longitude sign control")
    require(maxerr < 2e-13, "Cartesian circle quadrature")
    diag = sum(wt * circle(0, 2, t) ** 3 for t, wt in nodes)
    diag /= sum(wt * circle(0, 2, t) ** 2 for t, wt in nodes)
    require(abs(diag - 2 / 7) < 2e-13, "zonal quadrupole")
    print(f"Cartesian great-circle tests {tested}   tolerance 2e-13   wrong longitude sign rejected")
    print(f"quadrupole diagonal {diag.real:.9f}")


def simpson(fn, low, high, n):
    h = (high - low) / n
    return (h / 3) * (fn(low) + fn(high)
                      + sum((4 if j % 2 else 2) * fn(low + h * j) for j in range(1, n)))


def pulses():
    # Independent Gaussian chart model, unit variance in both frequency coordinates.
    # A phase vector k integrates to exp(-|k|^2 / 2).
    def gauss_factor(k):
        return simpson(lambda x: exp(-0.5 * x * x) * cos(k * x), -10, 10, 4096) / sqrt(2 * pi)
    L, M, m = 11.0, 3.0, 3

    def signal(t, radial, old_sign):
        return gauss_factor(radial * (L - t)) * gauss_factor(m * L + old_sign * M - (m - 1) * t)

    center = (m * L + M) / (m - 1)
    peak = signal(center, 0, 1)
    missing_age = signal(center, 0, 0)
    wrong_sign = signal(center, 0, -1)
    skew = signal(center, 1, 1)
    require(abs(peak - 1) < 1e-13, "parallel pulse")
    require(abs(missing_age) < 0.012, "omitted age")
    require(abs(wrong_sign) < 2e-8, "reversed age")
    require(abs(skew) < 3e-11, "off-axis pulse")
    print(f"Gaussian chart peak {peak:.6f}   omitted age {missing_age:.6f}")
    print("wrong sign below 2e-8   off-axis below 3e-11")


def edge_symbol():
    # The flat inverse-square-root endpoint with an exponential cutoff, z = u^2.
    values = []
    for freq in (8, 16, 32, 64):
        kernel = simpson(lambda u: 2 * exp(-u * u) * cmath.exp(1j * freq * u * u),
                         0.0, 7.0, 16384)
        value = abs(kernel) ** 2 / (1 + freq * freq)
        values.append(value)
        require(abs(value * (1 + freq * freq) ** 1.5 - pi) < 2e-11, "energy-normalized Abel model")
        require(abs(abs(kernel) ** 2 * (1 + freq * freq) ** 1.5 - pi) > 10,
                "missing energy factors control")
    ratio = values[-2] / values[-1]
    require(7.98 < ratio < 8.0, "order minus three model")
    print(f"flat Abel model final doubling ratio {ratio:.6f}   missing energy factors rejected")


if __name__ == "__main__":
    orientations()
    pulses()
    edge_symbol()

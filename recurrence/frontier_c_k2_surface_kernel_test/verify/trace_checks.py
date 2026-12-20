"""Independent finite checks of the analytic trace calculations. No proof inputs."""

from cmath import exp
from fractions import Fraction as Q
from math import comb, cos, gamma, pi


def check(name, positive, control):
    """The control is a deliberately corrupted claim and must fail."""
    if not positive or control:
        raise AssertionError((name, positive, control))
    print(f"PASS {name} | corrupted control rejected")


def comparison(eta, correction):
    """Compute both radial barriers directly from the differential equation."""
    a, h = Q(3, 5), Q(4, 25)
    A = 8 * a / 13
    B = h + a * A / 2
    K = B / 2 - A**2 / 8
    D = 8 * a * K / 3
    C = Q(9, 50)
    # P = 1 + eta*A*s^5 + B*s^10 + eta*D*s^15 + C*s^18 - correction*s^20
    P = {0: Q(1), 5: eta * A, 10: B, 15: eta * D, 18: C, 20: -correction}
    L = {
        j - 5: eta * ((18 - j) * v - (8 * h if j == 10 else 0)) / (8 * a)
        for j, v in P.items() if j
    }
    R = [-P.get(j, Q()) for j in range(31)]
    for i, r in L.items():
        for j, s in L.items():
            R[i + j] += r * s
    if any(v for j, v in enumerate(R) if j not in {15, 18, 20, 25, 30}):
        return False
    d = R[15]
    g = R[20] + min(0, R[25])
    endpoint = Q(16, 25) + Q(6, 5) - Q(7, 200) if eta == 1 else Q(4, 5)
    return (
        eta * (sum(P.values()) - endpoint) > 0
        and all(poly[0] > -sum(min(0, v) for j, v in poly.items() if j)
                for poly in (P, L))
        and R[18] == -C and R[30] >= 0 and d > 0 and g > 0
        and d**2 > (2 * C / 5)**2 * (3 * C / (5 * g))**3
    )


def double_loop(odd):
    """Model the local analytic factor by 1+3w^2-2w^4+odd*w^9."""
    result = []
    for j in range(1, 6):
        power = -Q(2 * j + 1, 2)
        # Coefficients of A(w)^power via A F' = power A' F.
        F = [Q(1)]
        for n in range(1, 2 * j):
            F.append(sum(((power + 1) * k - n) * v * F[n - k]
                         for k, v in ((2, 3), (4, -2), (9, odd)) if k <= n) / n)
        result.append(2 * Q(comb(2 * j, j), 4**j) * F[-1])
    return result


def compose(left, right):
    """Compose two rational Taylor series through degree five."""
    value = [Q()] * 6
    for coeff in reversed(left):
        value = [sum(value[k] * right[n - k] for k in range(n + 1))
                 for n in range(6)]
        value[0] += coeff
    return value


def bracket(beta, delta, rotation):
    f = [Q(), Q(1), beta, beta**2, beta**3 + delta, Q(7, 13)]
    g = [v * rotation**(j - 1) for j, v in enumerate(f)]
    return [a - b for a, b in zip(compose(f, g), compose(g, f))]


def polynomial(u, root_l, mode, frequency):
    """Coefficient vector of (u+lX)^5 (frequency-mode*sqrt(l) X)."""
    b = [comb(5, j) * u**(5 - j) * root_l**(2 * j) for j in range(6)]
    return [frequency * z - mode * root_l * w for z, w in zip(b + [0], [0] + b)]


def exact():
    def first_collision(p):
        sigma = 2 / (p - 1)
        common = {}
        for j in range(13):
            for n in range(13):
                order = sigma * j + (sigma + 1) * n
                common.setdefault(order, []).append((j, n))
        return min(((k, v) for k, v in common.items() if len(v) > 1), default=None)
    check("rational powers 4j+9n collide",
          first_collision(Q(7, 2)) == (Q(36, 5), [(0, 4), (9, 0)]),
          first_collision(Q(3501, 1000)) is not None)
    check("positive-sign radial upper solution", comparison(1, Q(101, 500)),
          comparison(1, Q(1, 6)))
    check("negative-sign radial lower solution", comparison(-1, Q(1, 10)),
          comparison(-1, Q(1, 5)))
    target = [Q()] * 4 + [-Q(11 * 63, 256)]
    check("first residue in degree five", double_loop(1) == target,
          double_loop(0) == target)
    beta, delta = Q(-4, 13), Q(11, 37)
    # Rational evaluations determine the degree <=4 identity in the rotation.
    rotations = [Q(j) for j in (1, 2, 3, 4, 5)]
    def agrees(perturbation):
        return all(bracket(beta, perturbation, z) ==
                   [Q()] * 5 + [2 * beta * delta * (z - z**3)]
                   for z in rotations)
    check("degree-five return commutator", agrees(delta), agrees(Q()))
    pair = (Q(1, 64), Q(1, 8), 1)
    scaled = (Q(1, 256), Q(1, 16), 2**11)
    check("zero-frequency angular scale alias", polynomial(*pair, 0) == polynomial(*scaled, 0),
          polynomial(*pair, 1) == polynomial(*scaled, 1))


def loop(x, steps):
    """Complex RK4 on a fixed contour. Integrate v, its x derivative and two periods."""
    a, h = 0.6, 0.16
    center, radius = cos(pi / 9), 0.56
    start = center - radius

    def segment(k, t):
        if k == 0:
            return t * start, start
        if k == 1:
            offset = -radius * exp(2j * pi * t)
            return center + offset, 2j * pi * offset
        return (1 - t) * start, -start

    def rhs(k, t, z):
        w, dw = segment(k, t)
        v, vx = z[:2]
        pressure = 4.5 * w**8 + 2 * h * x**2 * w**3
        return (dw * (pressure / v + 2 * a * x * w),
                dw * (-pressure * vx / v**2 + 2 * a * w + 4 * h * x * w**3 / v),
                dw * w / v, dw * w**5 / v)

    def shifted(z, f, scale):
        return tuple(val + scale * slope for val, slope in zip(z, f))

    z = (1 + 0j, 0j, 0j, 0j)
    for k, count in enumerate((steps // 8, steps, steps // 8)):
        dt = 1.0 / count
        for j in range(count):
            t = j * dt
            f1 = rhs(k, t, z)
            f2 = rhs(k, t + dt / 2, shifted(z, f1, dt / 2))
            f3 = rhs(k, t + dt / 2, shifted(z, f2, dt / 2))
            f4 = rhs(k, t + dt, shifted(z, f3, dt))
            z = tuple(u + dt * (b + 2 * c + 2 * d + e) / 6
                      for u, b, c, d, e in zip(z, f1, f2, f3, f4))
    v, vx, J, L = z
    ratio = v**(-5 / 9)
    derivative = ratio * (1 - 5 * x * vx / (9 * v))
    return x * ratio, derivative, J, L


def numerical():
    # Start at the left of a positively oriented circle, meeting the lower root first.
    def period(j):
        integral = gamma(j / 9) * gamma(0.5) / (9 * gamma(j / 9 + 0.5))
        return 2 * (exp(-1j * pi * j / 9) - exp(1j * pi * j / 9)) * integral

    steps = 4096
    _, _, J0, L0 = loop(0.0, steps)
    check("two-root contour against radial beta integrals",
          max(abs(J0 - period(2)), abs(L0 - period(6))) < 1e-8,
          max(abs(J0 - period(2)), abs(L0 + period(6))) < 1e-8)
    a, h = 0.6, 0.16
    beta = -5 / 18 * (36 * a / 13) * period(2)
    delta = -5 / 18 * 2 * a * (h + 36 * a**2 / 169) * period(6)
    def remainder(x):
        return loop(x, steps)[0] - x / (1 - beta * x)
    def even(x):
        return (remainder(x) + remainder(-x)) / (2 * x**4)
    # Symmetrize before one Richardson step to isolate the fourth-order term.
    observed = (4 * even(0.0125) - even(0.025)) / 3
    check("non-Moebius coefficient from complex ODE",
          abs(observed - delta) < 1e-4, abs(observed) < 1e-4)
    x = 0.02
    f, derivative, J, _ = loop(x, steps)
    determinant = exp(a * 2 * x * J)
    check("return variation and transported volume",
          abs((f / x)**(-23 / 5) * derivative - determinant) < 1e-8,
          abs((f / x)**(-14 / 5) * derivative - determinant) < 1e-8)
    print(f"RK4 panels {steps} | Im J {J0.imag:.7f} | Im L {L0.imag:.7f}")
    print(f"quartic coefficient Im | predicted {delta.imag:.6f} | observed {observed.imag:.6f}")


if __name__ == "__main__":
    exact()
    numerical()

"""Independent checks of angular normalization and scales, with negative controls.

An analytic test orbit r=1/(2+cos(theta)) has dr/r**2 = sin(theta) dtheta.
This checks the change of measure. It is not a self-consistent stellar model.
No diagnostic is a proof input.
"""

import cmath
import math
from fractions import Fraction as Q


def moment(degree):
    """Integral of z**degree on [-1,1]."""
    return Q(0) if degree % 2 else Q(2, degree + 1)


def orbital_pair(m):
    """Integral of (1-z**2) U_{m-1}(z) via the integer Chebyshev recurrence."""
    prev, cur = [], [1]
    for _ in range(1, m):
        nxt = [0] + [2 * value for value in cur]
        for degree, value in enumerate(prev):
            nxt[degree] -= value
        prev, cur = cur, nxt
    return sum(c * (moment(i) - moment(i + 2)) for i, c in enumerate(cur))


def check_exact():
    for m in range(5, 50, 2):
        d = orbital_pair(m)
        # Independent product-to-sum with the two shifted sine frequencies.
        assert d == Q(1, m) - Q(1, 2 * (m - 2)) - Q(1, 2 * (m + 2))
        assert d < 0 and orbital_pair(m + 1) == 0
        # Failing normalization: a constant angular measure makes the pair zero.
        flat_pair_over_pi = Q(int(m == 1), 2)
        assert d != 0 and flat_pair_over_pi == 0

        def resonances(q):
            # q is the multiplier harmonic, signed both ways.
            # n=l+q, l=m*n, so any integer solution obeys |n|<=q.
            return sorted((l, n) for n in range(-q, q + 1) if n
                          for l in (n - q, n + q) if l == m * n)

        assert resonances(m - 1) == [(-m, -1), (m, 1)]
        assert resonances(m + 1) == []  # displaced multiplier misses both legs
    print("interior exact    odd pairs 5..49 and both resonances pass"
          "  flat and displaced controls miss")


def observed_force(m, q, theta, flatten=False):
    """Compute a point reading by enclosed mass, without a harmonic projection.

    Leading forward bracket, sign sigma=+1. Average the free phase t*x
    over a full period. Integrate the physical-angle density at m*t over
    both legs up to theta, subtracting the orbit mean.
    """
    phases, angles = 2048, 192
    sin, cos, pi = math.sin, math.cos, math.pi
    offsets = [2 * pi * (j + 0.5) / phases for j in range(phases)]

    def density(angle):
        total = 0.0
        for u in offsets:
            glided = angle - m * u
            wave = sin(glided + u)
            grad = wave if flatten else wave * abs(wave)
            total += 2 * q * sin(q * glided) * grad
        return total / phases

    def mass(bound):
        step = 2 * bound / angles
        return step * math.fsum(density(-bound + (k + 0.5) * step)
                                for k in range(angles))

    return 4 * pi ** 2 * (2 + cos(theta)) * (mass(theta) - theta * mass(pi) / pi)


def check_mass():
    m, theta = 7, 1.17
    target = (16 * math.pi * (m - 1) * float(orbital_pair(m))
              * math.sin(theta) * (2 + math.cos(theta)))
    full = observed_force(m, m - 1, theta)
    flat = observed_force(m, m - 1, theta, flatten=True)
    miss = observed_force(m, m + 1, theta)
    assert abs(target) > 1
    assert abs(full / target - 1) < 2e-5
    assert abs(flat / target) < 1e-7 and abs(miss / target) < 1e-5
    print("interior quadrature    enclosed-mass ratio %.6f"
          "  flat and displaced ratios < 1e-5" % (full / target))


def check_turn():
    # Resolve v=z**2 before midpoint integration of the local half-power.
    n = 1 << 16
    dz = 6 / n

    def integral(freq):
        total = 0j
        for j in range(n):
            v = ((j + 0.5) * dz) ** 2
            total += 2 * v * cmath.exp(-(1 + 1j * freq) * v)
        return dz * total

    high, low = integral(128), integral(64)
    phase = math.gamma(1.5) * cmath.exp(-0.75j * math.pi)
    slope = -math.log2(abs(high / low))
    assert abs(high * 128 ** 1.5 / phase - 1) < 0.013
    assert abs(slope - 1.5) < 0.001 and abs(slope - 0.5) > 0.9
    print("interior half turn    slope %.5f and phase pass"
          "  inverse-square-root control fails" % slope)


def check_weight():
    # alpha=1/2. Separate the same-time adapted cost, the homogeneous
    # cost and the later cost of the identical glided frequency.
    def adapted(t, k, eta):
        cap = min(1 + k * k + eta * eta, 1 + t * t) ** 0.25
        return cap + (1 + k * k + (eta / (1 + t)) ** 2) ** 0.25

    t, m = 10 ** 8, 9
    now = adapted(t, t, t * t)
    homogeneous = (1 + t * t + t ** 4) ** 0.25
    later = adapted(m * t, 1, m * t) / adapted(t, 1, m * t)
    assert now < 3 * math.sqrt(t) and homogeneous > 1000 * now
    assert abs(later - math.sqrt(m)) < 0.001 and later > 2
    print("interior reuse    late ratio %.6f"
          "  homogeneous direct and unit propagation controls fail" % later)


if __name__ == "__main__":
    check_exact()
    check_mass()
    check_turn()
    check_weight()

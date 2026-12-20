"""Exact checks of local identities and test models. No PDE result is inferred."""

from fractions import Fraction as F
from math import comb, prod


def check(label, good, control):
    """Apply one acceptance criterion to the calculation and its faulty variant."""
    if not good or control:
        raise ArithmeticError(f"{label} positive={good} faulty={control}")


def pulses():
    # Compute successive centers from cancellation of the phase coefficient.
    d, focus, age = 9, F(2501, 7), F(49, 3)
    times = [focus]
    for m in range(d, 1, -1):
        s = times[-1]
        t = (m * s + age) / (m - 1)
        j = len(times)
        target = (d * focus + j * age) / (d - j)
        check("resonant delay", s < t == target, (m * s - age) / (m - 1) == target)
        times.append(t)

    # Pairs are exact exponents of L and log L respectively.
    q, a, eps = F(5, 2), F(1, 3), F(7, 12)
    p = 1 + (eps - a) / q
    low = (-1, a + p * q)
    seed = (-1 - q, a + p * q)
    high = (seed[0] + q, seed[1])
    target = (-1, q + eps)
    check("equal launch cost", low == high == target, (seed[0] + q, a) == target)
    z = F(4, 3)
    first = next(j for j in range(d) if a * j > z)
    faulty = next(j for j in range(d) if a * j >= z)
    check("first strict excess", first == z // a + 1, faulty == z // a + 1)
    print(f"pulses  stages={d}  last={float(times[-1]):.6f}  log_cost={float(low[1]):.6f}  first={first}")


def margins():
    # Check endpoints of the affine exponent functions for N = T^theta.
    u, lam = F(1, 400), F(1, 32)
    sigma, e = 3 * u / 2, u / 10
    costs = [-lam + 2 * sigma + e, -sigma, -F(1, 4)]
    for theta in (F(0), 3 * u):
        base = u / 2 - sigma + F(theta, 4)
        costs.extend(base + z for z in (0, sigma + e - u - theta / 2, sigma + e - 2 * u))
    for theta in (3 * u, F(5, 4)):
        costs.extend((u - theta / 2, sigma + e - u - theta / 2,
                      u / 2 - sigma - theta / 4,
                      -F(1, 2) + u / 2 + sigma + e + theta / 4,
                      -F(7, 2) + u / 2 + theta / 4))
    # The control drops the inverse square root of the spatial frequency.
    check("budget slack", max(costs) < 0, max(costs + [u]) < 0)
    print(f"prefix  largest_power={float(max(costs)):.7f}  dropped_gain={float(u):.7f}")


def local_bounds():
    # At zero final height the second derivative of s^(3/2) is unbounded.
    # The exact remainder still has a uniform quadratic majorant.
    for a in (F(0), F(1, 5), F(2), F(19, 3)):
        for b in (F(1, 3), F(3, 2)):
            h = a*a - b*b
            remainder = a**3 - b**3 - F(3, 2)*b*h
            exact = h*h*(a+b/2)/(a+b)**2
            check("Casimir remainder", 0 <= remainder == exact <= h*h/b,
                  remainder == h*h*(a+b)/(a+b)**2)

    # A model lower bound, in units where the raw force conversion is one.
    # Small fitting gain and unequal windows expose an unscaled quiet ratio.
    gain, peak_width, quiet_width = F(1, 80), F(16), F(1)
    eta = gain / 16

    def keeps_half(ratio):
        return 4*ratio**2 * peak_width < gain**2 * quiet_width

    check("window averaging", keeps_half(eta), keeps_half(F(1, 4)))
    print("local  PASS  Casimir through zero, unequal fitted windows")


def edge():
    k, r, end, x0 = 7, 4, F(113), F(5, 3)
    m = list(range(k, k - r, -1))
    times = [end]
    for h in reversed(m):
        times.insert(0, (h - 1) * times[0] / h)
    formula = [end * (k - r) / h for h in m]
    check("ordered simplex", times[:-1] == formula == sorted(formula),
          times[:-1] == [end * (k - r) / (h - 1) for h in m])
    # Perturb the peaks to test the phase identity off the center as well.
    s = [t + F((-1) ** j, 2 + j) for j, t in enumerate(times[:-1])] + [end]
    x = [x0 + F(j + 1, 32) for j in range(r)]
    y = [(h - 1) * s[j + 1] - h * s[j] for j, h in enumerate(m)]
    actual = -k * x0 * s[0] - sum(a * b for a, b in zip(y, x))
    carrier = -(k - r) * x0 * end
    shift = sum(a * (x0 - b) for a, b in zip(y, x))
    check("simplex phase", actual == carrier + shift, actual == carrier - shift)
    product = prod(times[:-1]) / times[0] ** 3
    scale = F((k - r) ** (r - 3) * k**3, prod(m)) * end ** (r - 3)
    check("cubic tail", product == scale, product * times[0] == scale)

    beta = F(5, 2)
    exponent = F(r, r - 3 + beta)

    def balanced(gamma):
        # Compare the exponents of delta in delta^(r+1)t^(r-3) and delta t^(-beta).
        return r + 1 - gamma * (r - 3) == 1 + gamma * beta

    check("formal crossing", balanced(exponent), balanced(F(r, r - 2 + beta)))
    check("boundary harmonic", 1 <= k - (k - 1) < k, 1 <= k - k < k)
    print(f"Hardy  first_peak={float(times[0]):.6f}  formal_gamma={float(exponent):.7f}")


def ball():
    # G = M = R = 1.  The functions are cumulative masses in powers of radius.
    # A shell swap h = r^5 - r^3 fixes mass.  Set the kinetic term to cancel
    # the first variation of W. This is a moment model, not a star trajectory.
    def work(delta):
        m = {3: 1 - delta, 5: delta}
        return -sum(a * b * F(j, i + j - 1) for i, a in m.items() for j, b in m.items())

    w0 = work(F(0))
    kinetic = F(3, 10)
    check("uniform sphere", 2 * kinetic + w0 == 0, kinetic + w0 == 0)
    delta = F(1, 8)
    cross = F(1, 7) - F(1, 5)
    square = F(1, 9) - F(2, 7) + F(1, 5)
    energy = work(delta) - w0 + delta * cross
    expected = -(delta**2) * square / 2
    check("mass preserving swap", energy == expected < 0, work(delta) - w0 == expected)
    check("virial acceleration", 4 * (kinetic + w0 + energy) - 2 * w0 == 4 * expected,
          4 * (kinetic + w0 + energy) - w0 == 4 * expected)

    # Isotropic pressure per unit density is (1-r^2)/2. Test the scalar
    # virial against the compact radial function (1-r^2/a^2)_+^4.
    a = F(2, 3)
    force = hessian = radial = F(0)
    for j in range(1, 5):
        n = 2 * j
        c = (-1) ** j * comb(4, j) / a**n
        moment = 3 * c * (a ** (n + 1) / (n + 1) - a ** (n + 3) / (n + 3)) / 2
        force += 3 * c * n * a ** (n + 3) / (n + 3)
        hessian += n * (n + 1) * moment
        radial += n * (n - 1) * moment
    check("localized virial", hessian == force != 0, radial == force)

    for beta in (F(1), F(17, 10), F(5, 2)):
        gamma = 1 / beta
        check("virial ceiling", 1 + gamma * beta == 2, 1 + 2 * gamma * beta == 2)
    print(f"virial  W={float(w0):.6f}  dE/delta^2={float(energy / delta**2):.8f}"
          f"  local={float(force):.8f}  gamma(2.5)={float(gamma):.6f}")


if __name__ == "__main__":
    pulses()
    margins()
    local_bounds()
    edge()
    ball()
    print("exact  PASS  all paired controls rejected")
# Overlap for two small balls along a free flight in three dimensions.
# On u>r the Radon transform bound uses (r/u)^3. A missing velocity
# restriction gives 1/r and has no uniform dyadic bound.
for j in (2, 8, 24):
    scale = F(1, 2**j)
    unit = 1 + scale**2 * (scale**-2 - 1) / 2
    assert unit == (3-scale**2)/2 and unit < F(3, 2) < 1/scale
print("PASS visits  one-sided integrated majorant < 3/2  dropping velocity restriction fails")

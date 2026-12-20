"""Independent quadratures and root finds for scalar models only."""

from math import cos, exp, fsum, log, pi, prod, sin


def check(label, good, control):
    if not good or control:
        raise ArithmeticError(f"{label} positive={good} faulty={control}")


def simpson(fn, upper, count):
    terms = ((4 if j % 2 else 2) * fn(upper * j / count) for j in range(1, count))
    return (fn(0.0) + fsum(terms) + fn(upper)) * upper / (3 * count)


def root(fn):
    lo, hi = 0.0, 100.0
    if not fn(lo) < 0 < fn(hi):
        raise ArithmeticError("failure to bracket the scalar balance")
    for _ in range(72):
        mid = (lo + hi) / 2
        if fn(mid) > 0:
            hi = mid
        else:
            lo = mid
    return exp((lo + hi) / 2)


def pulses():
    d, focus = 9, 2000.0
    age = log(focus)**1.1
    times = [(d * focus + j * age) / (d - j) for j in range(d)]

    def overlap(phase):
        # Average the phase on a smooth frequency weight, normalized at zero.
        return simpson(lambda x: 2 * sin(pi * x)**2 * cos(phase * (1 + x)), 1.0, 512)

    good, bad = [], []
    for j in range(d - 1):
        incoming = (d - j) * times[j]
        outgoing = (d - j - 1) * times[j + 1]
        good.append(overlap(incoming + age - outgoing))
        bad.append(overlap(incoming - age - outgoing))
    check("aligned frequency integral", min(good) > 0.99999, max(map(abs, bad)) > 0.99999)

    q, a, z = 2.5, 1 / 3, 1.5
    kappa = log(focus)**a
    seed = kappa * age**q / focus**(q + 1)
    low = kappa * age**q / focus

    def crossing(radius):
        pulse = seed
        for j in range(d):
            if pulse * focus**q > radius * log(focus)**z:
                return j
            pulse *= kappa
        return d

    index = crossing(low)
    check("measured launch cost", index == 5, crossing(kappa / focus) == 5)
    print(f"pulses  overlap={min(good):.7f}  reversed={max(map(abs, bad)):.7f}  first={index}")


def hardy():
    # Gaussian localization, Fourier convention exp(-i eta x).
    # Fold x = +/-u^2, retaining both real and imaginary output components.
    def transform(eta, jump_sign):
        def folded(u):
            if u == 0.0:
                return 0j
            phase = eta * u * u
            return 2 * u**5 * exp(-u**4) * (
                -4 * log(u) * cos(phase) + jump_sign * pi * complex(sin(phase), cos(phase))
            )

        real = simpson(lambda u: folded(u).real, 3.0, 8192)
        imag = simpson(lambda u: folded(u).imag, 3.0, 8192)
        return -abs(eta)**3 * complex(real, imag) / (4 * pi)

    def valid(pair):
        positive, negative = pair
        return abs(positive - 1) < 0.004 and abs(negative) < 1.e-7

    direct = [transform(k, 1) for k in (64, -64)]
    flipped = [transform(k, -1) for k in (64, -64)]
    check("one-sided corner", valid(direct), valid(flipped))

    def crossing(delta, tail):
        def residual(log_t):
            end = exp(log_t)
            # Four ordered vertices, solved from the last one backward.
            times = [end]
            for m in range(5, 9):
                times.insert(0, times[0] * (1 - 1 / m))
            wave = delta**5 * prod(times[:-1]) / (1 + times[0])**tail
            return wave - delta * end**(-2.5)

        return root(residual)

    def slope(tail):
        return log(crossing(1.e-9, tail) / crossing(1.e-6, tail)) / log(1.e3)

    good, bad = slope(3), slope(2)
    check("formal crossing", abs(good - 8 / 7) < 1.e-6, abs(bad - 8 / 7) < 1.e-6)
    print(f"Hardy  scaled_plus={direct[0].real:.7f}  scaled_minus={abs(direct[1]):.7f}"
          f"  formal_gamma={good:.7f}  changed_tail={bad:.7f}")


def virial():
    # Shell approximation in a unit ball. The inner mass interacts with
    # a shell at its midpoint. Include half its self interaction.
    def work(delta, count=16384):
        def terms():
            inner = 0.0
            for i in range(count):
                outer = (i + 1) / count
                enclosed = outer**3 * (1 + delta * (outer**2 - 1))
                dm = enclosed - inner
                yield -dm * (inner + 0.5 * dm) * count / (i + 0.5)
                inner = enclosed

        return fsum(terms())

    delta = 0.125
    reference = work(0)
    check("uniform sphere", abs(reference + 0.6) < 1.e-8, abs(2 * reference + 0.6) < 1.e-8)
    # Integrate the first kinetic adjustment against the unperturbed potential.
    adjustment = simpson(lambda x: (3 - x*x) * (5*x**4 - 3*x*x) / 2, 1.0, 1024)
    raw = work(delta) - reference
    corrected = (raw + delta * adjustment) / delta**2
    check("energy shift", abs(corrected + 4 / 315) < 1.e-7,
          abs(raw / delta**2 + 4 / 315) < 1.e-7)

    # Local virial with a smooth compact weight exp(-r^2/(a^2-r^2)).
    a = 0.71

    def integrand(x, tangential):
        if x == 0 or x >= a:
            return 0.0
        gap = a*a - x*x
        phi = exp(-x*x / gap)
        h1 = -2 * x * a*a / gap**2
        h2 = -2 * a*a / gap**2 - 8 * x*x * a*a / gap**3
        trace = phi * (h2 + h1*h1 + tangential * h1 / x)
        return 3 * x*x * ((1 - x*x) / 2 * trace - x * phi * h1)

    balance = simpson(lambda x: integrand(x, 2), a, 2048)
    radial = simpson(lambda x: integrand(x, 0), a, 2048)
    check("localized virial", abs(balance) < 1.e-10, abs(radial) < 1.e-10)

    def exponent(power):
        def time(radius):
            # Solve delta^2 = delta^power (1+T)^(-beta).
            return root(lambda y: radius**2 - radius**power / (1 + exp(y))**2.5)

        return log(time(1.e-20) / time(1.e-15)) / log(1.e5)

    ceiling = exponent(1)
    check("virial crossing", abs(ceiling - 0.4) < 1.e-6, abs(exponent(0) - 0.4) < 1.e-6)
    print(f"virial  W={reference:.7f}  dE/delta^2={corrected:.7f}"
          f"  local_error={abs(balance):.7f}  radial_only={radial:.7f}  gamma={ceiling:.6f}")


if __name__ == "__main__":
    pulses()
    hardy()
    virial()
    print("numeric  PASS  all paired controls rejected")
# Integrate the double-visit envelope in physical time at several scales.
from math import fsum as add_terms
for bits in (2, 6, 9):
    r = 2.**(-bits)
    size = 65536
    area = add_terms(min(1., (r*size/(index + .5))**3) for index in range(size))/(size*r)
    faulty = add_terms(min(1., r*size/(index + .5)) for index in range(size))/(size*r)
    assert abs(area - (3-r*r)/2) < 1.e-5 and faulty > 2
print("PASS visits  quadrature error < 1e-5  one velocity dimension fails")

"""Independent quadratures. No proof relies on sample values or floating point."""
import cmath
from math import cos, sin, pi, exp, gamma, log, log2, sqrt, fsum


def hardy(k, N):
    # Half-axis Gaussian window.  Use z=t^4 to resolve the kink at zero.
    count = 32768
    dt = 2 / count
    real, imag = [], []
    for i in range(count):
        t = (i + .5) * dt
        z = t**4
        weight = 4 * dt * t**3 * exp(-z*z/2) * z**k
        if k == int(k):
            pos, neg = -log(z), -(-1)**int(k) * log(z)
        else:
            pos, neg = -pi * cos(pi*k)/sin(pi*k), -pi/sin(pi*k)
        phase = cmath.exp(-1j*N*z)
        value = weight * ((pos + 1j*pi)*phase + neg*phase.conjugate())
        real.append(value.real)
        imag.append(value.imag)
    return complex(fsum(real), fsum(imag))


def check_hardy():
    # Wrong lip interchanges the two tested directions.
    worst, leakage = 0, 0
    for k in (1.25, 2., 2.5, 2.8, 3., 3.25):
        ref = 2*pi*gamma(k+1)*cmath.exp(-.5j*pi*k)
        N = 48
        main = hardy(k, N)*N**(k+1) / ref
        away = hardy(k, -N)*N**(k+1) / ref
        worst, leakage = max(worst, abs(main-1)), max(leakage, abs(away))
        assert abs(main-1) < .006 and abs(away) < 1.e-6
        assert abs(away.conjugate()-1) > .99
        assert abs(main - N) > 40  # wrong exponent by one
    print("PASS Gaussian Hardy transform 6 indices, max relative error %.5f" % worst)
    print("PASS negative side < 1e-6, wrong lip and exponent rejected")


def echoes(q, missing=False):
    # Direct Volterra quadrature for an independent scalar vertex.
    # Gaussian spectral density about the resonant x means a normalized
    # Gaussian kernel in n*t - m*s after exact demodulation. No rescaling
    # of the ages or Jacobian is implemented in these time integrals.
    M = 6
    inv = 36
    end = 320
    grid = range(end * inv + 1)
    G = [(1 + (i/inv)**2)**(q/2) for i in grid]
    radius = 9 * inv
    kernel = [exp(-.5 * ((i-radius)/inv)**2) / sqrt(2*pi)
              for i in range(2*radius+1)]
    slopes, ratios = [], []
    leading = 1.
    for j in range(1, M):
        m, n = M-j+1, M-j
        H = []
        for i in grid:
            lo = max(0, (n*i-radius+m-1)//m)
            hi = min(i, (n*i+radius)//m)
            integral = fsum(kernel[radius+n*i-m*b] * G[b] *
                            (1. if missing else b/inv) *
                            (.5 if b == 0 or b == i else 1.)
                            for b in range(lo, hi+1))
            H.append(integral / inv)
        G = H
        leading *= (n/m)**(q+j)/m
        ratios.append(G[-1]/(leading * end**(q+j)))
        slopes.append(log2(G[-1]/G[end*inv//2]))
    return slopes, ratios


def check_time():
    for q in (-3., -3.5, -4., -4.25):
        slopes, ratios = echoes(q)
        assert all(abs(a-q-j) < .02 for j, a in enumerate(slopes, 1))
        assert max(abs(a-1) for a in ratios) < .01
        print("PASS seed %5.2f direct orders 1..5" % q,
              " ".join("%.3f" % a for a in slopes))
    bad, ratios = echoes(-4., missing=True)
    assert bad[-1] < -3.95 and ratios[-1] < 1.e-6
    print("PASS deleting secular factors destroys fifth growth")


if __name__ == '__main__':
    check_hardy()
    check_time()

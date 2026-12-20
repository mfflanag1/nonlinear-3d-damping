"""Deterministic finite diagnostics. No orbit simulation or fitted exponent is a proof."""
from collections import defaultdict
from math import pi, sqrt, sin, cos, acos, exp, log, fsum, isfinite

stats = defaultdict(list)


def test(name, observed, expected, wrong, tolerance):
    scale = max(1.0e-13, abs(expected))
    good, bad = abs(observed-expected)/scale, abs(wrong-expected)/scale
    if not (isfinite(good) and isfinite(bad) and good < tolerance < bad):
        raise ValueError((name, observed, expected, wrong, good, bad, tolerance))
    stats[name].append((good, bad))


def simpson(f, left, right, count):
    dx = (right-left)/count
    ev = fsum(f(left+i*dx) for i in range(2, count, 2))
    od = fsum(f(left+i*dx) for i in range(1, count, 2))
    return (dx/3)*(f(left)+f(right)+2*ev+4*od)


# Direct velocity integration in (radial speed, tangential speed).
# Compare with the Abel integral in the two squared turns. The false control
# forgets the inverse Jacobian factor in the inserted law.
def H(b):
    return (4*(b-1)*(2-b))**4 if 1 < b < 2 else 0.0


for s in (0.019, 0.049, 0.093, 0.17, 0.245):
    def integral(divide):
        def meridian(u):
            def point(w):
                sm = s+u*u+w*w
                product = s*u*u
                disc = sqrt(max(0, sm**2-4*product))
                outer = (sm+disc)/2
                if outer <= 1 or outer >= 2:
                    return 0.0
                inner = product/outer
                return inner*H(outer)/(disc if divide else 1.0)
            return u*simpson(point, 0, 1.6, 340)
        return 4*pi*simpson(meridian, 0, 1.6, 340)

    factored = (4*pi*s/3)*simpson(lambda b: H(b)/sqrt(b-s), 1, 2, 400)
    test("velocity vs turn integral", integral(True), factored, integral(False), 1e-6)

# A non-polynomial Abel datum, inverted by a beta-integral representation of
# the derivative and transformed back on the physical interval.
def target(x):
    return x**1.5*exp(-x)


def inverse(x):
    def node(t):
        y = x*sin(t)**2
        return 2*sqrt(x)*sin(t)*sqrt(y)*(1.5-y)*exp(-y)
    return simpson(node, 0, pi/2, 120)/pi


for s in (.002, .08, .21, .37, .52, .91):
    direct = simpson(lambda t: 2*sqrt(s)*sin(t)*inverse(s*sin(t)**2), 0, pi/2, 100)
    test("two Abel operations", direct, target(s), direct/2, 1e-8)

# Time-of-flight period derivative for a cubic B by independent finite
# differences through the two roots and by the differentiated chord formula.
for a in (0.0, .06, .31):
    for b in (.6, .9, 1.1):
        def B(s):
            return -4*s+1.5*s*s-.15*s**3
        def period(c):
            def flight(t):
                s = a+(c-a)*sin(t/2)**2
                gap = B(a)+(B(c)-B(a))*(s-a)/(c-a)-B(s)
                return sqrt((s-a)*(c-s)/gap)
            return pi*fsum(flight(pi*(j+.5)/240) for j in range(240))/240
        def derivative(t):
            u = sin(t/2)**2
            return .075*(1+u)*(1.5-.15*(a+b+a+u*(b-a)))**(-1.5)
        deriv = simpson(derivative, 0, pi, 240)
        fd = (period(b+1e-4)-period(b-1e-4))/2e-4
        test("differentiated period", fd, deriv, -deriv, 3e-6)

# Ordinary-current cancellation with a distinct action weight. The two narrow
# populations have opposite ordinary velocity moments and unequal cubic moments.
for w in (.34, .51, .74, .96):
    def cloud(x, y):
        return exp(-100*(x-y)**2)-exp(-100*(x+y)**2)
    def f(x):
        return cloud(x, w)-w/1.2*cloud(x, 1.2)
    j = simpson(lambda v: v*f(v), -2.5, 2.5, 1200)
    higher = simpson(lambda v: v**3*f(v), -2.5, 2.5, 1200)
    target_j = 2*sqrt(pi/100)*w*(w*w-1.2**2)
    test("weighted current", higher, target_j, j, 1e-10)

# Known nonzero time projection of an initially odd harmonic seed.
for a, c in ((.1, .4), (.2, 1.8), (.032, .091)):
    for t in (.3, .7, 1.3):
        freq = 1.39
        value = simpson(lambda p: sin(p)*(a+(c-a)*sin((p+freq*t)/2)**2),
                        0, 2*pi, 256)/(2*pi)
        ref = (c-a)*sin(freq*t)/4
        test("first sine signal", value, ref, -value, 1e-11)

# Symmetric causal primitive. Integrating in observation time first gives
# 2 sin(t x)/x. Integrating over a unit frequency interval first gives 2 sin t/t.
for T in (1.7, 9., 28., 97.):
    freq = simpson(lambda x: 2*sin(T*x)/x if x else 2*T, 0, 1, 3000)
    time = simpson(lambda t: 2*sin(t)/t if t else 2, 0, T, 2400)
    test("symmetric resonance", freq, time, 2*T, 1e-8)

# Causal filtering a finite retarded convolution with zero initial extension.
# Check the full startup strip, not only periodic steady amplitudes.
def convolve(a, b, n):
    return [fsum(a[j]*b[k-j] for j in range(max(0, k+1-len(b)), min(k+1, len(a))))
            for k in range(n)]


for n in (1, 2, 3, 5):
    length = 160
    kernel = [1]
    for _ in range(n):
        kernel = convolve(kernel, [-.25, .5, -.25], len(kernel)+2)
    wave = [sin(.8*t) for t in range(length)]
    ret = [cos(.21*t)/(1+.04*t) for t in range(length)]
    left = convolve(kernel, convolve(ret, wave, length), length)
    right = convolve(ret, convolve(kernel, wave, length), length)
    mismatch = max(abs(x-y) for x, y in zip(left, right))
    delta = max(abs(x-y) for x, y in zip(left[n:], right))
    test("startup commutation", 1+mismatch, 1, 1+delta, 1e-10)

# Enclosed fraction against uniform angular quadrature and the signed circular
# step. Select grazing turning pairs on both sides with fixed j=sqrt(a*c).
for x in (.017, .081, .26):
    for near_outer in (True, False):
        a, b = ((.25, 1+x) if near_outer else (1-x, 1.95))
        threshold = (a*a+b*b-2)/(b*b-a*a)
        frac = acos(threshold)/pi
        count = 120000
        observed = sum((a*a+(b*b-a*a)*sin(pi*(i+.5)/(2*count))**2 < 1)
                       for i in range(count))/count
        step = int(a*b < 1)
        test("signed circular reference", observed-step, frac-step,
             observed-(1-step), 2e-4)

# Integrate by level sets of the product vs. the rectangular strip formula.
for l in (.8, 1.4):
    for f in (.00012, .0017, .034, .28, .75):
        h = f*l*l
        value = simpson(lambda t: 2*t*t*log(l*l/(t*t)) if t else 0,
                        0, sqrt(h), 1024)
        target_area = h**1.5*(4/9+2/3*log(l*l/h))
        test("turn-product area", value, target_area, h**1.5*4/9, 2e-8)

# Once two radial characteristics pass, the flux identity changes the Kepler
# energy by mass times reciprocal-radius loss. Check by quadrature along a
# curved trial path with an exterior source. This is not a VP simulation.
for a in (1.2, 3., 4.6):
    for t in (.1, .28):
        r = lambda x: a+.9*x-.1*x*x
        result = simpson(lambda x: (.9-.2*x)/r(x)**2, 0, t, 120)
        test("Kepler work", result, 1/a-1/r(t), .9*t/a**2, 1e-9)

for name, results in stats.items():
    print("%2d  %-28s  correct accepted, control rejected" % (len(results), name))
total = sum(map(len, stats.values()))
print("PASS  %d numerical comparisons and %d false controls" % (total, total))

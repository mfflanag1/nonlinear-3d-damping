"""Floating-point sanity checks only. No interval or spectral certification."""
from bisect import bisect_right
from cmath import exp as cexp
from math import cos, exp, fsum, pi, sin, sqrt
import sys


def check(value, name):
    if not value:
        raise SystemExit("FAIL "+name)


def star(h):
    # Solve y'' + 2 y'/r = - y_+^(7/2), U = e_c - y. Quartic center series.
    n = 3.5
    table = [(1., 0.), (1-h*h/6+n*h**4/120, -h/3+n*h**3/30)]
    def rhs(r, y, v):
        return v, -2*v/r-max(0., y)**n
    for i in range(1, int(12/h)):
        r = i*h
        y, v = table[-1]
        k1, j1 = rhs(r, y, v)
        k2, j2 = rhs(r+h/2, y+h*k1/2, v+h*j1/2)
        k3, j3 = rhs(r+h/2, y+h*k2/2, v+h*j2/2)
        k4, j4 = rhs(r+h, y+h*k3, v+h*j3)
        table.append((y+h*(k1+2*k2+2*k3+k4)/6, v+h*(j1+2*j2+2*j3+j4)/6))
    def value(r):
        i = int(r/h)
        z = r/h-i
        y, v = table[i]
        b, w = table[i+1]
        return y+z*(h*v+z*((3-2*z)*(b-y)+h*((z-2)*v+(z-1)*w)))
    return value


def zero(f, lo, hi, steps):
    a = f(lo)
    check(a*f(hi) < 0, "root bracket")
    for _ in range(steps):
        m = (lo+hi)/2
        if a*f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def orbit(y, a, c, n):
    # r^2=a+(c-a)sin^2(u/2). Midpoint flight quadrature in u.
    ya, yc = y(sqrt(a)), y(sqrt(c))
    ell = 2*a*c*(ya-yc)/(c-a)
    energy = ell/(2*c)-yc
    radii = [sqrt(a)]
    tau = [0.]
    mid, dt = [], []
    for j in range(n):
        u = (j+.5)*pi/n
        r = sqrt(a+(c-a)*sin(u/2)**2)
        w = sqrt(2*(energy+y(r))-ell/r**2)
        lag = pi/n*(c-a)*sin(u)/(4*r*w)
        mid.append(r)
        dt.append(lag)
        radii.append(sqrt(a+(c-a)*sin((j+1)*pi/(2*n))**2))
        tau.append(tau[-1]+lag)
    freq = pi/tau[-1]
    def angle(r):
        if r <= radii[0] or r >= radii[-1]:
            return 0.
        i = bisect_right(radii, r)-1
        return freq*(tau[i]+dt[i]*(r-radii[i])/(radii[i+1]-radii[i]))
    def trace(m):
        # Test Z=cos(1.7 r). Compare a time average with its radial integration by parts.
        phase = fsum(d*cos(1.7*r)*cos(m*freq*(t+d/2))
                     for t, d, r in zip(tau, dt, mid))/tau[-1]
        radial = fsum(1.7*sin(1.7*r)*sin(m*freq*(t+d/2))*(radii[j+1]-radii[j])
                      for j, (t, d, r) in enumerate(zip(tau, dt, mid)))/(pi*m)
        return phase, radial
    return energy, ell, freq, angle, trace


def stellar(n):
    y = star(2/n)
    R = zero(y, 8., 11., 51)
    check(abs(R-9.53580534) < 2e-6, "stellar radius")
    a, c = .65**2, 2.9**2
    energy, ell, freq, _, trace = orbit(y, a, c, n)
    check(energy < 0 and ell > 0, "interior")
    def derivative(j):
        step = 1e-3
        def at(v):
            return orbit(y, a+v*(1-j), c+v*j, n)
        return [(x-z)/(2*step) for x, z in zip(at(step)[:3], at(-step)[:3])]
    ea, la, wa = derivative(0)
    ec, lc, wc = derivative(1)
    angular = (ea*wc-ec*wa)/(ea*lc-ec*la)
    check(wa < 0 and wc < 0 and angular > 0, "sample signs")
    err = 0.
    for m in (1, 2, 3):
        t, r = trace(m)
        err = max(err, abs(t-r))
        check(abs(t-r) < 3e-6 and abs(t+r) > 1e-3, "sine integration or sign")
    P = 7
    _, _, f0, base, _ = orbit(y, 0., R**2, n)
    inner = P**-4
    c1 = zero(lambda z: orbit(y, inner, z, n)[2]-f0*P/(P-1), 2., R**2, 33)
    e1, _, f1, obs, _ = orbit(y, inner, c1, n)
    check(e1 < 0 and abs(f1*(P-1)-f0*P) < 2e-6, "vacuum frequency")
    # The free overlap does not include the complex response operator.
    step = sqrt(c1)/(4*n)
    overlap = step*fsum(sin(P*base(r))*sin((P-1)*obs(r))/r**2
                        for r in ((j+.5)*step for j in range(4*n)))
    check(overlap > .1, "free overlap")
    print(f"n={n} surface={R:.5f} omega={freq:.5f} dOmega/dell={angular:.4f}"
          f" vacuum={f0:.5f} free_overlap={overlap:.3f}")
    return [R, freq, wa, wc, angular, f0, c1, overlap], err


def hardy(s):
    # Gaussian localized H_2, using symmetry of -z^2 log|z| and the one-sided imaginary part.
    from math import log
    h = 8/65536
    real, imag = [], []
    for j in range(65536):
        x = (j+.5)*h
        g = h*exp(-x*x/2)*x*x
        real.append(-2*g*log(x)*cos(s*x)+pi*g*sin(s*x))
        imag.append(pi*g*cos(s*x))
    return complex(fsum(real), fsum(imag))*abs(s)**3/(-4*pi)


def vertex(t, m, n, power):
    # Integral in input time after Fourier transforming a normalized Gaussian symbol.
    # Center frequency cancels. Truncate at the causal endpoint (no intermediate window).
    N = 8192
    a = sqrt(2*pi)*t/N
    return a*fsum(s**(power+1)*exp(-.5*(n*t-m*s)**2)
                  for s in ((j+.5)*t/N for j in range(N)))


def matrix():
    # Lower-triangular history and rank-one frequency test with a nonreal response.
    h = .04
    lam = 1.2
    z = .3-.4j
    x = [exp(-j*h/4)*cexp(-1j*lam*j*h) for j in range(600)]
    w = [cexp(1j*lam*j*h)*exp(-((j*h-9)/1.3)**2) for j in range(len(x))]
    p = z*h
    k = exp(-h)
    u = v = 0j
    ans = rev = bad = 0j
    for j in range(len(x)):
        u = x[j]+k*(u-x[j-1]+p*u) if j else x[0]
        ans += w[j]*u
    for j in reversed(range(len(x))):
        v = w[j]+k*(v-w[j+1]+p*v) if j+1 < len(x) else w[j]
        rev += v*x[j]
        bad += v.conjugate()*x[j]
    check(abs(ans-rev) < 1e-10 and abs(ans-bad) > 1, "causal bilinear transpose")


if __name__ == "__main__":
    if sys.argv[1:] == ["--corrupt"]:
        if abs(hardy(-60)-1) > .2:
            print("REJECT deliberate defect")
            sys.exit(7)
        sys.exit(0)
    check(len(sys.argv) == 1, "arguments")
    low, e1 = stellar(1024)
    high, e2 = stellar(2048)
    check(max(abs(a-b) for a, b in zip(low, high)) < .002 and e2 < e1*.5, "resolution")
    print("PASS nested stellar grids, signs, sine traces and undressed overlap")
    p, q = hardy(30), hardy(60)
    check(abs(q-1) < .002 and abs(q-1) < .3*abs(p-1) and abs(hardy(-60)) < .0001, "Hardy side")
    print(f"PASS normalized H2 at 30 and 60 = {p.real:.5f}, {q.real:.5f}, reverse side rejected")
    for power in (-3, -1, 0, 2):
        t, m, n = 40., 6, 5
        pred = 2*pi/m*(t*n/m)**(power+1)
        val = vertex(t, m, n, power)
        check(abs(val/pred-1) < .0002 and abs(val/(pred*m/n)-1) > .1, "Jacobian")
        check(abs(vertex(t, n, m, power)) < 1e-9, "causal branch")
    matrix()
    print("PASS Gaussian vertices with both causal orders and bilinear history transpose")

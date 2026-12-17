"""Checks for the reserve estimate. No Vlasov evolution."""
import os
from math import sqrt, cos, pi, sin, fsum

if os.getpriority(os.PRIO_PROCESS, 0) < 10:
    raise SystemExit("requires niceness 10")


def frequencies(j, c, radius, w):
    # V=-1/r+c/(2r^2) gives y=1/b-b/r and lambda=b/r^2
    b = sqrt(j*j+c)
    y = 1/b-b/radius
    M = 512
    values = [1/b - y*cos(i*2*pi/M) - w*sin(i*2*pi/M)
              for i in range(M)]
    rs = [b/z for z in values]
    omega = M/fsum(r*r/b for r in rs)
    nu = omega*fsum((j/r**2)/(b/r**2) for r in rs)/M
    return omega, nu-omega


def exact(j, c, r, w):
    e2 = 2/r - (j*j+c)/r**2 - w*w
    omega = e2**1.5
    return omega, (j/sqrt(j*j+c)-1)*omega


def phases():
    err = 0.0
    missing = 0.0
    for c in [0, 1e-6, 0.005]:
        for j in [0.9, 1.1]:
            for r, w in [(j*j+c, 0), (1.2, 0.3), (1.4, -0.2)]:
                a, b = exact(j, c, r, w)
                x, y = frequencies(j, c, r, w)
                err = max(err, abs(a-x), abs(b-y))
                missing = max(missing, abs(b)*1000)
    print(f"frequency discrepancy {err:.3g}, omitted slow angle {missing:.5g} rad")
    assert err < 1e-13 and missing > 1


def derivative():
    err = 0.0
    for r, u, tang in [(1, 1, 1), (1.2, 0.9, 0.88), (0.9, 1.1, 0.96)]:
        def combination(v, k, l, c):
            x, y = frequencies(r*tang*v, c, r, v*sqrt(1-tang*tang))
            return k*x+l*y
        h = 1.e-5
        for k in [-3, 1, 2]:
            for l in [-9, 0, 15]:
                def slope(c):
                    return (combination(u+h,k,l,c)-combination(u-h,k,l,c))/(2*h)
                d = -3*k*u*sqrt(2/r-u*u)
                err = max(err, abs(slope(0)-d))
                assert abs(slope(1.e-4)-d) < 0.01
        assert abs((combination(u+h,0,1,0)-combination(u-h,0,1,0))/(2*h)) < 1.e-8
    print(f"speed derivative discrepancy {err:.3g}, zero-fast-mode control passed")
    assert err < 1.e-7


def slow_control():
    # A graph beta=alpha visits every fast angle, yet misses arcs at fixed beta.
    def moment(k, l):
        return fsum(cos((k+l)*2*pi*i/257) for i in range(257))/257
    assert max(abs(moment(k,0)) for k in range(1,24)) < 1.e-12
    assert moment(1,-1) == 1
    print("diagonal torus graph invisible to fast-only moments, mixed moment 1")


phases()
derivative()
slow_control()


def gram():
    from fractions import Fraction as F
    # Formal expansion of (5) in units mu=1, e0=-1.
    for i in range(21, 70):
        k = F(i, 20)
        n = k + F(3, 2)
        pressure = 1/(5-n)
        a = -(n-F(3, 2)*(n-1))
        b = k - F(3, 2)*k
        c = (k*(k+1)-F(3, 2)*k*k)*pressure
        assert a*c-b*b == -3*k/(4*(5-n))
        if k > F(3, 2):
            assert a > 0   # mass term alone has wrong sign
    print("49 exact Gram determinants passed including mass-only sign control")


gram()


def bootstrap():
    # Powers of (m,delta,K,s/T) after S=(s/T) K (delta/m)^(1/2)
    from fractions import Fraction as F
    def mul(*terms):
        return tuple(sum(parts) for parts in zip(*terms))
    def power(a, p):
        return tuple(x*p for x in a)
    mass = (1, 0, 0, 0)
    delta = (0, 1, 0, 0)
    T = (-F(1, 2), F(1, 2), 1, 0)
    S = mul(T, (0, 0, 0, 1))
    A = mul(power(delta, F(1, 3)), power(mass, F(2, 3)), power(S,-F(2, 3)))
    total = mul(S, power(mass,-1), A)
    feedback = mul(total, S, A)
    early = mul(total, S, mass, power(delta,-1))
    mean = mul(total, T, mass, power(delta,-1))
    assert feedback == (0, 1, F(2, 3), F(2, 3))
    assert early == (0, 0, F(4, 3), F(4, 3))
    assert mean == (0, 0, F(4, 3), F(1, 3))
    assert mul(A, power(mass,-1))[0:3] == (0, 0, -F(2, 3))
    # Holding all prefixes to just the full window estimate would lose continuity.
    assert mean[3] > 0 and feedback[3] > 0
    print("prefix exponents checked exactly including the integrated error power 1/3")


def occupation():
    # Ray at unit speed, unit height, slope 1/w, b=distance to the peak.
    # Piecewise linear examples falsify a slope-free quadratic estimate.
    widths = (1/4, 1/16, 1/64, 1/256)
    raw = []
    for width in widths:
        n = 1024
        steps = [(i+0.5)/n for i in range(n)]
        square = fsum((1-s)**2 for s in steps)*width/n
        cost = fsum((1-s)*s for s in steps)*width**2/n
        raw.append(square/cost)
        assert abs(square/cost*width-2) < 2.e-6
    assert raw[-1]/raw[0] > 63.99
    print("speed-ray slope removal increases the unweighted quotient by factor 64")


def newton():
    # Homogeneous ball at scale r with unit density, suppressing factor 4*pi/3
    # Integrate the radial power law analytically for interior and exterior.
    def norm(p, r):
        return (4*pi*r**(p+3)*(1/(p+3)+1/(2*p-3)))**(1/p)
    data = [norm(3,r)/norm(2,r)**0.8 for r in (1, 0.01, 1.e-5)]
    assert max(data)-min(data) < 1.e-12
    assert norm(3,1.e-5)/norm(2,1.e-5) > 100*norm(3,1)/norm(2,1)
    print("Newton ball scaling checked with sharp L2-to-L3 exponent 4/5")


def work_modes():
    # For a circular orbit (cos t,sin t,0) sample the harmonic quadrupole
    # U=(x^2-y^2)/r^5. Work of -grad U equals 2 sin(2t).
    n = 1024
    samples = [2*pi*i/n for i in range(n)]
    work = [2*sin(2*t) for t in samples]
    def coefficient(j):
        return sum(a*complex(cos(j*t),-sin(j*t)) for t,a in zip(samples,work))/n
    assert abs(coefficient(0)) < 1.e-12
    assert abs(coefficient(1)) < 1.e-12
    assert abs(coefficient(2)+1j) < 1.e-12
    print("exterior quadrupole work has zero mean and coefficient -i at harmonic 2")


bootstrap()
occupation()
newton()
work_modes()

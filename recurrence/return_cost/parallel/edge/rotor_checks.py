"""Exact radial comparison and torque in a prescribed moving harmonic core."""
from math import cos, sin, sqrt, factorial
from fractions import Fraction

import numpy as np
from scipy.integrate import solve_ivp, quad
import sympy as sp


def radial_certificate():
    v, x = sp.symbols("v x")
    B = 30*(v+4)/(6*v**3+13*v**2+30*v+40)
    contact = sp.diff(B, v)*v*(B-1+v)/B-(3-B-sp.Rational(5, 2)*v)
    expected = (v**2*(36*v**6+96*v**5+1119*v**4+4056*v**3+
                      4928*v**2-1920*v+1280)/(2*(v+4)*(6*v**3+13*v**2+30*v+40)**2))
    assert sp.cancel(contact-expected) == 0
    assert 1920**2 < 4*4928*1280
    A = 39*x**2-81*x+60
    D = 56*x**4-227*x**3+377*x**2-280*x+80
    p = 1+17*x-110*x**2+360*x**3-255*x**4
    integral = (3-B)/(v*(B-1+v))
    assert sp.cancel(integral.subs(v, x/(1-x))/(1-x)**2-A/D) == 0
    n = sp.integrate(A*p, (x, 0, 1))
    d = sp.integrate(A*D*p*p, (x, 0, 1))
    assert n == sp.Rational(8079, 28) and d == sp.Rational(3383503523, 120120)
    assert n*n/d > sp.Rational(29, 10)
    assert sum(Fraction(29, 10)**i/factorial(i) for i in range(9)) > 18
    print(f"surface certificate {float(n*n/d):.8f} > 2.9")


def torque(p, sigma, alpha):
    beta = .14
    q = 1.17

    def u(r):
        x = (r/beta)**2
        return .013*max(1-x, 0.)**4*(x-.64)

    def du(r):
        x = (r/beta)**2
        return .013*2*r/beta**2*max(1-x, 0.)**3*(1-x-4*(x-.64))

    def moving_rhs(t, z):
        c = alpha*np.array([cos(t), sin(t)])
        y = z[:2]-c
        r = np.linalg.norm(y)
        return np.r_[z[2:], -z[:2]-du(r)*y/r]

    def edge(t, z):
        return np.linalg.norm(z[:2]-alpha*np.array([cos(t), sin(t)]))-beta

    edge.terminal = True
    z0 = [alpha+p*cos(sigma), -p*sin(sigma), q*sin(sigma), alpha+q*cos(sigma)]
    def angular(sign):
        sol = solve_ivp(moving_rhs, (0, sign), z0, events=edge, method="DOP853",
                        rtol=2.e-12, atol=1.e-14)
        assert sol.status == 1
        x, y, a, b = sol.y[:, -1]
        return x*b-y*a

    actual = angular(1)-angular(-1)
    # Substitute r=p+s^2 in the exact integral.
    def inv_speed(s):
        r = p+s*s
        d = (r+p)*(q*q/r**2-1)
        if s < 1.e-6:
            d -= 2*du(p)
        else:
            d += 2*(u(p)-u(r))/s**2
        return 2/sqrt(d)

    def integrand(s):
        theta = quad(lambda t: (p*q/(p+t*t)**2-1)*inv_speed(t), 0, s)[0]
        return du(p+s*s)*cos(theta)*inv_speed(s)

    exact = 2*alpha*sin(sigma)*quad(integrand, 0, sqrt(beta-p))[0]
    assert abs(actual-exact) < 1.e-10
    return actual


if __name__ == "__main__":
    radial_certificate()
    for p in (.077, .118, .132):
        value = torque(p, .24, .04)
        print(f"pericenter {p:.3f} torque {value:.8e}")
        assert abs(value) > 1.e-8
        assert abs(value+torque(p, -.24, .04)) < 1.e-10
        assert abs(torque(p, 0., .04)) < 1.e-10
        assert abs(torque(p, .24, 0.)) < 1.e-10

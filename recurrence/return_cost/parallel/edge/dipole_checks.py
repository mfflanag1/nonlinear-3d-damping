"""Diagnostic controls for the annular dipole and the signed time test.

No part of the proofs uses numerical input.
"""
import math

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre


def radial_check():
    # Interior Lane--Emden law with kinetic index 5/4.
    r0 = 1.e-6
    index = 2.75
    start = (1 - r0**2/2, r0**3)

    def rhs(r, ym):
        y, mass = ym
        return -mass/r**2, 3*r*r*max(y, 0.)**index

    bg = solve_ivp(rhs, (r0, 30.), start, method="DOP853",
                   dense_output=True, rtol=3.e-13, atol=2.e-15)

    def potential(r):
        return 1. - bg.sol(r)[0] if r > r0 else r*r/2

    def orbit(E, ell):
        # Read the apsidal angle from velocity, including the diameter.
        q = brentq(lambda q: q*q/2 + potential(ell/q) - E,
                   math.sqrt(E), math.sqrt(3*E))
        p = ell/q

        def acc(t, z):
            x, y, vx, vy = z
            r = math.hypot(x, y)
            a = bg.sol(r)[1]/r**3 if r > r0 else 1.
            return vx, vy, -a*x, -a*y

        def event(t, z):
            return z[0]*z[2]+z[1]*z[3]

        event.direction = 1
        flow = solve_ivp(acc, (0., 20.), (p, 0., 0., q), events=event,
                         method="DOP853", dense_output=True,
                         rtol=2.e-11, atol=1.e-13)
        P = flow.t_events[0][1]
        vx, vy = flow.sol(P)[2:]
        angle = math.pi+math.atan2(vx, -vy)
        return P, angle, flow.sol

    a = .025

    def root(ell, sigma, lo=.15, hi=1.):
        def equation(E):
            P, angle, _ = orbit(E, ell)
            return P - 3*math.pi - sigma*(angle-math.pi)

        E = brentq(equation, lo, hi, xtol=2.e-12)
        P, _, trajectory = orbit(E, ell)

        def bracket(r):
            return brentq(lambda t: math.hypot(*trajectory(t)[:2])-r, 0., .25)

        values = []
        for c in (1.25, 1.75):
            def integrand(t):
                x, y = trajectory(t)[:2]
                u = (math.hypot(x, y)/a - c)/.17
                b = math.exp(-1/max(1-u*u, 1.e-15))
                return b*(x*math.cos(t)+sigma*y*math.sin(t))

            left, right = (bracket((c+w)*a) for w in (-.17, .17))
            values.append(2*quad(integrand, left, right,
                                 epsabs=2.e-15)[0]/P)
        return E, np.array(values)

    E0, raw = root(0., 1)
    E1, mirror = root(0., -1, E0-.01, E0+.01)
    assert abs(E0-E1) < 1.e-8 and np.max(abs(raw+mirror)) < 1.e-12
    assert min(raw) > 0.
    weights = np.array([1., -raw[0]/raw[1]]) / a
    assert abs(weights @ raw) < 1.e-16
    print(f"First diameter at E={E0:.6f}, uncorrected signs opposite.")
    for sign in (1, -1):
        slopes = []
        for ell in (.0005, .00025):
            E, modes = root(ell, sign, E0-.01, E0+.01)
            assert sign*(E-E0) > 0.
            slopes.append(weights @ modes / ell)
        assert min(slopes) > 0. and abs(slopes[0]/slopes[1]-1) < .01
        print(f"Corrected slope sigma={sign:+d} approximated by {slopes[-1]:.6f}.")


def projection_check():
    # V(r e)=(1+e_1)^4 here. Only the first identity is tested.
    grid = 2*math.pi*np.arange(32)/32
    alpha, gamma = np.meshgrid(grid, grid)
    nodes, weights = roots_legendre(16)
    target = weights @ (nodes*(1+nodes)**4)/2
    for sigma in (1, -1):
        result = 0.
        for mu, w in zip(nodes, weights):
            x = np.cos(gamma)*np.cos(alpha)-mu*np.sin(gamma)*np.sin(alpha)
            C = np.mean((1+x)**4*np.exp(-1j*(gamma+sigma*alpha)))
            result += w*(1+sigma*mu)*C / 2
        assert abs(result-target) < 1.e-12
    print("Both normalized frame projections agree with the same sphere integral.")


def time_check():
    # u'' = beta cos(2(ws+u)). At beta=0 the time-positive
    # first variation integrated in w is i*pi*s/4, not zero.
    # Approximate the real scalar multiplier by finite quadrature.
    nodes, weights = roots_legendre(32)
    s = .5*(nodes+1)
    ws = weights/2
    psi = 6*s*(1-s)
    corrected = psi*(6-10*s)
    np.testing.assert_allclose([ws @ psi, ws @ corrected, ws @ (corrected*s)],
                               [1, 1, 0], atol=1.e-12)
    # Change frequency to z=w*s. The expression integrates
    # cos(z)(1-cos(2z))/(4 z^2), even in z.
    integrand = lambda z: math.cos(z)*(math.sin(z)/z)**2
    value = sum(quad(integrand, j*math.pi, (j+1)*math.pi)[0] for j in range(400))
    assert abs(value-math.pi/4) < 1.e-7
    assert value*(ws @ (s*psi)) > .3
    assert abs(value*(ws @ (s*corrected))) < 1.e-12
    print("One-sided first variation survives mass normalization and cancels at zero first moment.")

    def trajectory(w, stop):
        return solve_ivp(lambda t, y: (y[1], .7*math.cos(2*(w*t+y[0]))),
                         (0., stop), (0., 0.), dense_output=True,
                         rtol=1.e-11, atol=1.e-13).sol

    def odd(w):
        forward, backward = trajectory(w, 1.), trajectory(w, -1.)
        a = np.exp(1j*(w*s+forward(s)[0]))
        b = np.exp(1j*(-w*s+backward(-s)[0]))
        return ws @ (psi*(a-b))

    for w in (.1, 1., 3., 8.):
        assert abs(odd(w)+odd(-w)) < 1.e-10
    print("Odd temporal test cancels the frozen nonlinear angular response under frequency reversal.")


if __name__ == "__main__":
    radial_check()
    projection_check()
    time_check()

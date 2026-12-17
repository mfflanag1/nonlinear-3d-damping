"""Diagnostics for the parabolic passage lemma, in units R=M=1."""
import math

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar


def orbit_test(k):
    def rhs(r, state):
        y, m = state
        return -m / r**2, r**2 * max(0.0, y)**(k + 1.5)

    def edge(r, state):
        return state[0]

    edge.terminal = True
    d = 1.e-7
    star = solve_ivp(rhs, (d, 1.e4), (1 - d*d/6, d**3/3), method="DOP853",
                     events=edge, dense_output=True, rtol=2.e-12, atol=1.e-14)
    radius, = star.t_events[0]
    mass = star.y[1, -1]

    def psi(r):
        return star.sol(max(d, radius*r))[0] * radius/mass

    L = -minimize_scalar(lambda r: -2*r*r*psi(r), bounds=(0, 1),
                         method="bounded").fun
    half = quad(lambda u: 2*u/math.sqrt(2*psi(1-u*u)), 0, 1, epsabs=1.e-9)[0]
    assert 0 < L < .5
    assert half >= math.pi/(2*math.sqrt(2)) - 1.e-7
    times = []
    for ell in L * np.array([0., .01, .5, .9999, 1.]):
        per = brentq(lambda r: 2*r*r*(1+psi(r)) - ell, 0, 1, xtol=1.e-15)

        def clock(u):
            r = per + u*u
            return 2*u / math.sqrt(2*(1+psi(r)) - ell/r**2)

        times.append(quad(clock, 0, math.sqrt(1-per), epsabs=1.e-9)[0])
    assert 0 < min(times) <= max(times) <= 1
    print(f"k={k:.2f} L={L:.6f} half={half:.6f} max transit to R={max(times):.6f}")


def sine_test():
    # The first pole in the scalar one-mode model has residue proportional
    # to sinc(sqrt(b) tau). A zero at the endpoint erases that pole.
    sinc = lambda x: math.sin(x) / x
    assert sinc(math.sqrt(8)) > .1
    assert abs(sinc(math.pi)) < 1.e-14
    # Dropping the one-sign requirement lets a signed input cancel a mode.
    A = np.array([[3., -1.], [-1., 3.]])
    q = np.ones(2)
    assert np.min(np.linalg.inv(A)) > 0
    for power in range(1, 8):
        v = np.linalg.matrix_power(np.linalg.inv(A), power)
        assert q @ v @ q > 0
        assert abs(q @ v @ [1., -1.]) < 1.e-14
    print("Endpoint and signed cancellation controls passed.")


for k in [1.1, 2., 3., 3.4]:
    orbit_test(k)
sine_test()

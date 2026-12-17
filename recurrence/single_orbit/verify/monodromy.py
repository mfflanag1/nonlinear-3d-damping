"""Periodic base component of Corollary 15 in physical tangent variables.
The period and trajectory come from Cartesian events, not a radial derivative.
"""
import numpy as np
from scipy.integrate import solve_ivp
from orbits import Star, pi


def check(k):
    g = Star(k)
    u, _, half_l, _ = g.orbit(1.64, .90)
    period, flight = g.fly(.74, half_l, 2.2*pi/u)
    def rhs(t, state):
        r = np.linalg.norm(flight(t)[:2])
        a = -g.U(r, 2)
        full = a-6*half_l/r**4
        m, b = state.reshape(2, 2, 2)
        return np.stack((m[1], full*m[0], b[1], a*b[0])).ravel()
    tr = solve_ivp(rhs, (0., period), np.tile(np.eye(2).ravel(), 2),
                   method="DOP853", rtol=1.e-10, atol=1.e-11,
                   max_step=period/240)
    assert tr.success
    m, b = tr.y[:, -1].reshape(2, 2, 2)
    shear = m-np.eye(2)
    err = max(abs(np.linalg.det(m)-1), abs(m.trace()-2),
              np.linalg.norm(shear@shear))
    wrong = abs(b.trace()-2)
    print(f"k={k:.2f} nilpotent/determinant error={err:.2e}"
          f" shear norm={np.linalg.norm(shear):.3e} missing barrier={wrong:.3f}")
    assert err < 2.e-5 and wrong > .1 and np.linalg.norm(shear) > .01


for index in (1.02, 1.5, 2.35, 3.47):
    check(index)

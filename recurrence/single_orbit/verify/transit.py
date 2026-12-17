"""Measure diameter/circle action splitting and twist on Lane-Emden stars.

Force from a real radial ODE and Cartesian integration. No divided-difference
chart is used to evolve the test particles.
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq


def check(k):
    n = k + 1.5
    a, b = 1/6, -n/120

    def ode(r, z):
        return z[1], (1-z[0])**n - 2*z[1]/r

    r0 = 1e-6
    sol = solve_ivp(ode, (r0, 1.2), (a*r0**2, 2*a*r0),
                    method="DOP853", rtol=3e-14, atol=3e-16,
                    max_step=.01, dense_output=True)
    assert sol.success

    def u(r):
        if r < r0:
            return a*r*r+b*r**4, 2*a*r+4*b*r**3
        return sol.sol(r)

    def vector(t, z):
        x, v = z[:2], z[2:4]
        r = np.linalg.norm(x)
        return np.r_[v, -x*(u(r)[1]/r if r else 2*a), v@v]

    ph = 2*np.pi/np.sqrt(2*a)
    errors = []
    for depth in (.04, .01, .0025):
        rc = brentq(lambda r: u(r)[0]+r*u(r)[1]/2-depth, 0, 1)
        pc = 2*np.pi*np.sqrt(rc/u(rc)[1])
        bc = 2*np.pi*rc*np.sqrt(rc*u(rc)[1])

        def crossing(t, y):
            return y[0]

        crossing.direction = 1
        tr = solve_ivp(vector, (0, 1.35*ph),
                       (0, 0, np.sqrt(2*depth), 0, 0), method="DOP853",
                       atol=5e-15, rtol=4e-14, events=crossing, max_step=.075)
        assert tr.success and len(tr.t_events[0]) == 2
        pd = tr.t_events[0][-1]
        bd = tr.y_events[0][-1][-1]
        pred = -ph*b*depth/(4*a*a)
        errors.append(max(abs((pd-pc)/pred-1),
                          abs(2*(bd-bc)/(depth*pred)-1)))
        assert bd > bc and pd > pc
    assert errors[-1] < .012 and errors[0] > 10*errors[-1]

    # At a central section, x=(0,-j/speed), v=(speed,0).
    depth = .04
    ra = brentq(lambda r: u(r)[0]-depth, 0, 1)
    w = 2*depth

    def kernel(t):
        r = ra*np.sin(t)
        return ra*np.cos(t)*((w-2*u(r)[0])**(-.5)
                -1/(np.sqrt(w)*np.cos(t)))/r**2

    twist = quad(kernel, 0, np.pi/2, epsabs=2e-9, epsrel=2e-9)[0]

    def section(t, y):
        return np.dot(y[:2], y[2:4])

    section.direction = 1
    errs = []
    for j in (2e-3, 2e-4, 2e-5):
        speed = brentq(lambda v: v*v/2+u(j/v)[0]-depth, .24, .32)
        tr = solve_ivp(vector, (0, 1.35*ph),
                       (0, -j/speed, speed, 0, 0), method='DOP853',
                       atol=5e-15, rtol=4e-14, events=section, max_step=.075)
        assert tr.success and len(tr.t_events[0]) == 3
        end = tr.y_events[0][-1]
        ang = np.arctan2(end[3], end[2])
        errs.append(abs(ang/(4*twist*j)-1))
    wrong = abs(ang/(2*twist*j)-1)
    assert twist > 0 and max(errs) < 2e-4 and errs[-1] < 2e-7
    assert wrong > .99
    print(f"k={k:.2f}  split rel {errors[0]:.5f} -> {errors[-1]:.6f}"
          f"  D={twist:.7f}  return rel={errs[-1]:.2e}"
          f"  twofold control={wrong:.4f}")


for k in (1.01, 1.5, 2.0, 2.7, 3.49):
    check(k)

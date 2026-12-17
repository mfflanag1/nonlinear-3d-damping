"""Finite controls for the rational vectors and the eccentric contact."""
import math

import numpy as np
from scipy.integrate import solve_ivp


def shortest(Q, m, l):
    # Integer arithmetic modulo Q, both forbidden points at half-period.
    k = np.arange(1, Q+1, dtype=np.int64)
    u = np.abs((k*m+Q//2) % Q-Q//2)
    v = np.abs((k*l+Q//2) % Q-Q//2)
    twice = np.minimum(2*np.maximum(u, v), np.maximum(Q-2*u, Q-2*v))
    return np.min(twice[twice > 0]) / (2*math.sqrt(Q))


def rational_point():
    # F(x) = 1/2 + (x-1/2) + (x-1/2)^2. Use m,l primitive.
    for m in [43, 127, 257]:
        for step in [-1, 1]:
            Q = 4*round((m*m + step*m)/4)
            x = .5+m/Q
            y = .5+(m+1)/Q
            residual = Q*(y-.5-(x-.5)-(x-.5)**2)
            sep = shortest(Q, Q//2+m, Q//2+m+1)
            assert 0 < step*residual < 1.1/m and sep > .1
        print(f"rational m={m:3d} Qgap={residual:.6f} scaled separation={sep:.5f}")
    # Omitting primitivity lets a multiple approach the origin too closely.
    assert shortest(65536, 255, 255) < .1


def irrational_point():
    # F(x) = 1/2 + (x^2-2) at sqrt(2).
    x0 = math.sqrt(2)
    for n in [29, 70, 169]:
        for sign in [-1, 1]:
            q = np.arange(4*math.ceil(n*n/4), 2*n*n, 4)
            m = np.rint(q*x0+1/(2*x0)).astype(np.int64)
            gap = q*(2-(m/q)**2)+1
            idx = np.argmin(np.abs(gap-sign/n))
            Q, a = int(q[idx]), int(m[idx])
            sep = shortest(Q, a, Q//2+1)
            assert 0 < sign*gap[idx] < 2/n and sep > .03
        print(f"irrational N={n:3d} Qgap={gap[idx]:.6f} scaled separation={sep:.5f}")


def contact(p, beta=.12, alpha=.085, minor=.034, time=.27):
    def center(t):
        return np.array([alpha*math.cos(t), minor*math.sin(t)])

    def rate(t):
        return np.array([-alpha*math.sin(t), minor*math.cos(t)])

    def field(t, z):
        x = z[:2]
        y = x-center(t)
        return np.r_[z[2:], -x*(1-.15*x@x)+.30*max(0., 1-y@y/beta**2)**3*y]

    def edge(t, z):
        return np.linalg.norm(z[:2]-center(t))-beta

    edge.terminal = True
    u = center(time)
    direction = u/np.linalg.norm(u)
    z = np.r_[u+p*direction, rate(time)+1.12*np.array([-direction[1], direction[0]])]

    def reading(sign):
        sol = solve_ivp(field, (time, time+sign), z, events=edge, method="DOP853",
                        rtol=1.e-13, atol=1.e-15)
        assert sol.status == 1
        x, y, a, b = sol.y[:, -1]
        r2 = x*x+y*y
        return np.array([.5*(a*a+b*b+r2)-.15*r2*r2/4, x*b-y*a])

    return reading(1) - reading(-1)


if __name__ == "__main__":
    rational_point()
    irrational_point()
    ratios = []
    for d in [.025, .01, .004]:
        work, torque = contact(.12-d)
        ratios.append(abs(torque/work))
        print(f"depth {d:.3f} torque/work {ratios[-1]:.5f}")
    assert ratios[0] > ratios[1] > ratios[2] > 0
    # In the circular case work must equal angular velocity times torque.
    work, torque = contact(.095, minor=.085)
    assert abs(work-torque) < 1.e-11

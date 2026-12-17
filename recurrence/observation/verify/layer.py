"""Shoot the auxiliary potential in log(1+V) on both sides of p=3.
Compute the time-of-flight difference inside the ODE, independently
of the binomial formula used to predict the first fractional term.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta

def check(k):
    p = k+1.5
    nu = (p-1)/2
    g, Q, h, R = 1.31, 1.37, .323, 1.17
    # Integral of V**r / sqrt(1+V**(p+1)), r < nu.
    def moment(r):
        a = (1+r)/(p+1)
        return beta(a, .5-a)/(p+1)
    scale = g/moment(0)
    zstar = .5*(p+1)*g*g/scale**(p+1)
    c0 = np.sqrt((p+1)/(2*zstar))
    def series(y):
        term = 1.
        total = 0.
        for i in range(1, 80):
            term *= (1-.5/i)*y/Q
            total += term/(i-nu)
        return R*c0/np.sqrt(Q)*total*y**(-nu)
    L = series(h)
    ratios = []
    negative = []
    for b in (1.e-3, 1.e-5, 1.e-7, 1.e-9):
        def shoot(z):
            def ode(t, vec):
                u, a, lag = vec
                v = np.expm1(t)
                du = np.exp(-nu*t)/np.sqrt(a)
                da = 2*z*(-np.expm1(-t))**p/(1+b*u)**4-(p+1)*a
                x = np.sqrt(Q-b*v)
                y = np.sqrt(Q)
                return du, da, du*R/(1+b*u)**2*b*v/(x*y*(x+y))
            sol = solve_ivp(ode, [0., np.log1p(h/b)], [0., g*g, 0.],
                            method="DOP853", rtol=2.e-13, atol=[2.e-15, 1.e-15, 1.e-24])
            assert sol.success
            return sol.y[:, -1]
        # The trial scaled derivative stays positive in this range.
        z = brentq(lambda z: shoot(z)[0]-1, .5*zstar, 1.5*zstar,
                   xtol=1.e-14, rtol=3.e-14)
        u, a, lag = shoot(z)
        assert abs(u-1)<1.e-10 and a>0.
        correction = b*R*scale**2*moment(1)/(2*g*Q**1.5) if nu>1 else 0.
        ratios.append((lag-correction)/(b**nu*L))
        negative.append(lag/(b**nu*L) if nu>1 else lag/(b*L))
    print(f"nu={nu:.6f} coeff={L:.7f} ratios="+",".join(f"{v:.6f}" for v in ratios)
          +f" wrong={negative[-1]:.3g}")
    assert abs(ratios[-1]-1) < .04 and abs(negative[-1]-1)>.4
    assert abs(ratios[-1]-1)<abs(ratios[0]-1)
for k in (np.sqrt(1.10), np.sqrt(5.3), np.sqrt(8.5)):
    check(k)
print("PASS singular flight time, wrong exponent and omitted regular term")

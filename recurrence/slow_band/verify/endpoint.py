"""Velocity integral near a real radial apocenter on three stellar models.
Tests the singular local term, not the feedback equation or spectral exclusion."""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from osc import Model

mu, weights = leggauss(12)
x, weights_v = leggauss(340)
r = .87
c = r*r
u_end = .037
n = 11                        # geometry only, no spectral interpretation
C0 = np.pi*(np.sqrt(2j)-np.sqrt(1j))

def trial(k):
    model = Model(k, .006)
    E, _ = model.Eder(0., c)
    T, dT = model.period(0., c, True)
    ell_u = c*(1.-mu**2)
    a_u = ell_u/(2*E-model.P(0.))
    c_u = (c-ell_u)/(model.P(c)-2*E)
    d = n*2*np.pi/T**2*(dT[0]*a_u+dT[1]*c_u)
    target = np.pi*C0*np.dot(weights,d**(-1.5))
    # Independently use actual turning roots and new shooting periods
    # at nonzero velocity. The derivative is not used for this table.
    ugrid = np.linspace(0.,u_end,13)
    tab = [np.zeros_like(mu)]
    for u in ugrid[1:]:
        row = []
        for ell in ell_u[:len(mu)//2]*u:
            def q(s):
                return (2*E+u)*s-model.B(s)-ell
            a = brentq(q,0.,c,xtol=1.e-14)
            b = brentq(q,c,6.,xtol=1.e-14)
            P, _ = model.period(a,b,True)
            row.append(2*np.pi*n*(1/T-1/P))
        tab.append(np.array(row+row[::-1]))
    y = CubicSpline(ugrid,tab)
    rel = np.max(np.abs(y(0.,1)/d-1))
    assert d.min()>0. and rel<2.e-5, rel
    # Transformed Gauss integration, u ~ x^6, with no use of y'(0).
    a = .5*(1+x)
    u = u_end*a**6
    du = 3*u_end*a**5*weights_v
    grid = y(u)
    w = np.pi*np.sqrt(u)*(1-u/u_end)**3
    errs, zeros = [], []
    for beta in (1.e-4,1.e-6,1.e-8):
        diff = 1j*np.sqrt(beta)/((grid+1j*beta)*(grid+2j*beta))
        val = w*(diff@weights)
        errs.append(abs((du@val)/target-1))
        zeros.append(abs((du@(val*u/u_end))/target))
    print(f"k={k:.1f} R={model.star.R:.3f} slope rel={rel:.2e} coefficient={target.real:.6f}+{target.imag:.6f}i")
    print("relative error",*(f"{v:.5g}" for v in errs),"zero-trace control",f"{zeros[-1]:.3g}")
    assert errs[-1]<.003 and errs[-1]<.02*errs[0] and zeros[-1]<.002
    # Dropping the tangential action from the Jacobian would treat all
    # directions as radial.
    d_wrong = n*2*np.pi/T**2*dT[1]*c/(model.P(c)-2*E)
    assert abs(2*d_wrong**(-1.5)/np.dot(weights,d**(-1.5))-1)>.001

for index in (2.6,3.,3.3):
    trial(index)
print("PASS apocenter square root from velocity integration, with trace and angular controls")

"""Differentiate the angular average at fixed energy on an exponential grid.

The trace test uses a regularized codimension-two hole and the actual
pericenter Pi_E, then compares with one sharp shell. Angular inversion is
evaluated independently by quadrature before numerical differentiation.
"""
import numpy as np
from scipy.special import expit, roots_legendre
from math import pi


def run():
    E = .36
    def energy(f, t):
        return np.trapezoid(np.gradient(f,t)**2, t)
    t = np.linspace(-115., -3., 3585)
    ell = np.exp(t)
    z,w = roots_legendre(160)
    y = np.sin(pi*(z+1.)/4.)**2
    s = ell[:,None]*y/(E+np.sqrt(E*E-ell[:,None]*y))
    a0 = .025
    invscale = (2*E-s)/(2*(E-s))
    def outer(N):
        # A(s) is an average of smooth, moving steps in log radius.
        # Use a logistic transition so this average has a closed primitive.
        x = np.log(s/a0**2)
        k = 2.5
        def primitive(x):
            return np.logaddexp(0.,k*x)/k
        A = (primitive(x+2*N)-primitive(x))/(2*N)
        sA = (expit(k*(x+2*N))-expit(k*x))/(2*N)
        raw = (A+2*invscale*sA) @ (.5*w)
        return energy(raw,t)
    def inner(N, single=False):
        # continuous log mixture directly discretized in the width variable
        tot = np.zeros_like(t)
        for a in a0*np.exp(-np.linspace(0.,N,721)):
            cutoff = expit(6.*(np.log(a*a*(2*E-a*a))-t))
            tot += cutoff/721
        return energy(cutoff if single else tot,t)
    result = []
    for n in [2,4,8,16,32,48]:
        a,b,c = n*inner(n),n*outer(n),n*inner(n,True)
        print(f"N {n:2d}, N times squared derivative cost "
              f"confined {a:.5f}, exterior {b:.5f}, one width {c:.5f}")
        result.append((a,b,c))
    assert np.max(np.abs(np.asarray(result[-2:])[:,:2]-.5)) < .045
    assert result[-1][2] > 10*result[0][2]
    print("PASS logarithmic energy cost, single scale fails")


if __name__ == "__main__":
    run()

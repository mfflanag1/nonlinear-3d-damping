"""Direct velocity quadrature of the paired-energy lift in an actual star."""
from math import factorial, pi, sqrt
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import eval_legendre, roots_legendre
from scipy.special import beta as beta_fn

def sample(k):
    # Stellar equation with central depth 1, central harmonic frequency 1.
    n = k + 1.5
    def rhs(r, z):
        return [z[1], -2*z[1]/r - 3*max(0, z[0])**n]
    sol = solve_ivp(rhs, (1.e-6, 3.), [1-0.5e-12, -1.e-6],
                    rtol=2.e-13, atol=2.e-15, method="DOP853",
                    max_step=.035, dense_output=True)
    assert sol.success
    def Y(r):
        return sol.sol(r)[0] - .38
    def pair(r):
        return 2*r*r*Y(r)
    edge = brentq(Y, .5, 2.8)
    mid = minimize_scalar(lambda r: -pair(r), bounds=(0, edge),
                          method="bounded").x
    Q = .72*pair(mid)
    def outer(q):
        return brentq(lambda r: pair(r) - q, mid, edge, xtol=2.e-14)
    t = np.arange(56)
    arg = np.cos((t+.5)*pi/56)
    vals = np.array([Y(outer(Q*(1+x)/2)) for x in arg])
    coeff = np.polynomial.chebyshev.chebfit(arg, vals, 24)
    Yplus = Chebyshev(coeff, domain=[0, Q])
    deg = 4
    m = 4
    q = Chebyshev([Q/2, Q/2], domain=[0, Q])
    P1 = 5.e4*(q/Q)**2*(1-q/Q)**8
    P0 = -Yplus*P1
    def inverse(P, j):
        c = 2*pi*sqrt(2)*beta_fn(.5, j-.5)
        return ((q**j)*P).deriv(j)/(c*factorial(j-1))

    h0, h1 = inverse(P0, m), inverse(P1, m+1)
    # w is radial, wt is the tangential speed. N is formed as x cross v.
    X, A = roots_legendre(80)
    th = pi*X/2
    az = np.arange(16)*(2*pi/16)
    def integrate(r, cz):
        tmax = min(sqrt(2*Y(r)), sqrt(Q)/r)
        wt = (1+X)*tmax/2
        W = np.sqrt(2*Y(r)-wt**2)
        w = W[:,None]*np.sin(th)
        measure = (wt*A*tmax/2*W)[:,None] * (pi/2*np.cos(th)*A)
        e = np.array([sqrt(1-cz*cz), 0., cz])
        v = (np.outer(np.cos(az), [cz,0.,-e[0]]) +
             np.outer(np.sin(az), [0.,1.,0.]))
        normal = np.cross(e, v)
        av = 2*pi*np.mean(eval_legendre(deg, normal[:,2]))
        energy = np.maximum(Y(r)-.5*(w**2+wt[:,None]**2), 0.)
        part = []
        for j, h in ((m,h0),(m+1,h1)):
            part.append(av*np.sum(measure*energy**(j-1.5) *
                                   h((r*wt)**2)[:,None]))
        return sum(part), part[1]

    err, lost, wrong, size = [], [], [], []
    for u in (.09,.22,.39,.57,.72,.86):
        radius = brentq(lambda r: pair(r)-Q*u, 1.e-6, mid)
        for cz in (-.87,.06,.56,.97):
            target = (Y(radius)**m*(Y(radius)-Y(outer(Q*u))) *
                      P1(Q*u)*eval_legendre(deg,0.)*eval_legendre(deg,cz))
            size.append(abs(target))
            inside, _ = integrate(radius,cz)
            outside, omit = integrate(outer(Q*u),cz)
            err.extend([abs(inside-target),abs(outside)])
            lost.append(abs(omit))
            wrong.append(abs(inside-target/eval_legendre(deg,0.)))
    print(f"k={k:.2f} peak={max(size):.4f} error={max(err):.2e} "
          f"omit paired term={max(lost):.2e} omit Funk factor={max(wrong):.3f}")
    assert max(err) < 1.e-7 and max(lost)>1.e-7 and max(wrong)>.01

for k in (1.01,1.50,2.25,3.49):
    sample(k)

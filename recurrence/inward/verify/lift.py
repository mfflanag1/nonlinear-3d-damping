"""Direct physical velocity test of the signed lift and its moving dipole.

At x=(sqrt(s),0,0), integrate in radial velocity w and transverse
kinetic energy q=|v_perp|^2/2. No Abel formula is used for this integral.
The input B is flat off a transition interval. It is C^13 for this test.
"""
from math import pi
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre, betainc, beta


@lru_cache(None)
def nodes(n):
    x, w = roots_legendre(n)
    return (1+x)*0.5, w*0.5


def B(s):
    return betainc(14, 14, np.clip((1.5-s)/1.0, 0, 1))


def profile(t):
    u = np.clip(t-0.5, 0, 1)
    r = u*(1-u)
    g = -2*r**13/beta(14, 14)
    dg = -26*r**12*(1-2*u)/beta(14, 14)
    return g, dg


def P(H, ell, delta, bad=False):
    lam = np.sqrt(np.maximum(H*H-ell, 0.0))
    ok = (lam > delta/2) & (lam < delta)
    out = np.zeros_like(lam)
    a = lam[ok].reshape(-1, 1)
    t = H[ok].reshape(-1, 1)
    z = 2*a/delta-1
    # chi(z) = 1-I_z(9,9), giving an eighth-order join
    dchi = -(2/delta)*(z*(1-z))**8/beta(9, 9)
    ddchi = -(2/delta)**2*8*(z*(1-z))**7*(1-2*z)/beta(9, 9)
    y, weight = nodes(72)
    theta = pi*(0.5-0.5*np.cos(pi*y))
    weight = weight * (pi/2)*np.sin(pi*y)
    shift = np.cos(theta)
    h = t+a*shift
    g, dg = profile(h)
    A = np.sqrt(h)*g/(4*pi**2)
    dA = (np.sqrt(h)*dg + 0.5*g/np.sqrt(h))/(4*pi**2)
    logker = np.log(a) if bad else np.log(a)+2*np.log(np.sin(theta))
    V = (A*logker) @ weight
    dV = (A/a+dA*shift*logker) @ weight
    val = -(ddchi+dchi/a).ravel()*V - 2*dchi.ravel()*dV
    out[ok] = val
    return out


def density(s, delta, n=88, bad=False):
    # rectangular velocity grid, symmetric in w. q >= 0 on the used grid
    t, weight = nodes(n)
    w = delta*(2*t[:, None]-1)/np.sqrt(s)
    q = s/2 - w**2/2 + delta*(2*t[None, :]-1)
    assert np.min(q) > 0
    H, ell = s/2+w*w/2+q, 2*s*q
    value = P(H, ell, delta, bad)
    quadrature = (8*pi*delta**2/np.sqrt(s))*weight[:, None]*weight[None, :]
    return np.sum(value*quadrature), np.sum(w*value*quadrature)


def run():
    for delta in (0.075, 0.151):
        good, wrong = [], []
        for s in (0.55, 0.7, 0.82, 0.935, 1, 1.125, 1.26, 1.4, 1.58):
            target = profile(np.asarray(s))[0]
            good.append(abs(density(s, delta, 124)[0]-target))
            wrong.append(abs(density(s, delta, 124, True)[0]-target))
        print(f"width {delta:.3f} max density error {max(good):.3e}, "
              f"omit log(1-y^2) {max(wrong):.3e}")
        assert max(good) < 1e-4 and max(wrong) > 0.02
    C, V = np.array([.083, -.024, .056]), np.array([-.11, .09, .15])
    x = np.array([.78, -.51, -.38])
    s1 = (x-C) @ (x-C)
    target = B(x @ x)-B(s1)
    D = wrong = 0.
    for sigma, weight in zip(*nodes(15)):
        y = x - sigma*C
        s = y@y
        g, flux = density(s, .135, 104)
        D += weight*((C@y)*g + (V@y)/np.sqrt(s)*flux)
        wrong += weight*((C@x)*g + (V@y)/np.sqrt(s)*flux)
    print(f"integrated moving dipole {D:.7f} target {target:.7f}, "
          f"unshifted dot product {wrong:.7f}")
    assert abs(D-target) < 2e-5 and abs(wrong-target) > 1e-3
    print("PASS velocity-space lift and translated density, both controls rejected")


if __name__ == "__main__":
    run()

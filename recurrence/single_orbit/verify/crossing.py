"""Crossing formula in visits, Lemma 7, on a fixed terminal velocity slice.
Compare a direct angular momentum integral evaluated by backwards flight
to the sum over roots in frequency. No fixed-time asymptotic is assumed.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from orbits import Star, pi


def check(k):
    g = Star(k)
    r0, w0 = .9, .51
    x0 = r0*r0
    E0 = g.U(r0)+.5*w0*w0
    lo, hi = .016, .38
    ra, rb = 1., 1.23
    def occupation(L):
        y = (L-lo)/(hi-lo)
        return (4*y*(1-y))**3*(1+1.8*abs(y-.47)**1.5)
    def v(r):
        return (4*(r-ra)*(rb-r)/(rb-ra)**2)**3*(1+2*(r-ra))
    def omega(L):
        E = E0+L/(2*x0)
        def H(x):
            return E*x-g.W(x)-.5*L
        a = brentq(H, 0., x0, xtol=2.e-14)
        c = brentq(H, x0, 32., xtol=2.e-14)
        return g.orbit(.5*(a+c), .5*(c-a))[0]
    L = np.linspace(lo, hi, 601)
    u = CubicSpline(L, np.array([omega(l) for l in L]))
    amin = min(-u(L, 1))
    assert amin > .05
    x, a = roots_legendre(16)
    def speed(r, L):
        return np.sqrt(2*(E0-g.U(r))+L*(1/x0-1/r**2))
    def transit(r, L):
        y = r0+.5*(r-r0)[..., None]*(x+1)
        return .5*(r-r0)*((1/speed(y, L[..., None])) @ a)
    def transit_derivative(r, L):
        y = r0+.5*(r-r0)[..., None]*(x+1)
        return -.25*(r-r0)*(((1/x0-1/y**2)/speed(y, L[..., None])**3) @ a)
    def sample(T):
        # At fixed terminal r,w integrate directly in L. The previous
        # point is on the outgoing patch if the residual time lies
        # between its two flight times. Invert flight time there.
        M = 2**19
        arr = lo+(hi-lo)*(np.arange(M)+.5)/M
        back = (-T*u(arr) % (2*pi))/u(arr)
        small = (back > .1) & (back < .95)
        L, back = arr[small], back[small]
        ok = (transit(np.array(ra), L) <= back) & (back <= transit(np.array(rb), L))
        L, back = L[ok], back[ok]
        r = np.full_like(L, .5*(ra+rb))
        for i in range(6):
            r -= (transit(r, L)-back)*speed(r, L)
        raw = (hi-lo)/M*np.sum(occupation(L)*v(r)*speed(r, L)/u(L))
        # Evaluate the crossing density on an independent radial grid.
        X, W = roots_legendre(80)
        radii = (ra+rb)/2+X*(rb-ra)/2
        n = np.arange(int(u(hi)*T/(2*pi))-2, int(u(lo)*T/(2*pi))+3)
        R, J = np.meshgrid(radii, n)
        def lhs(L):
            return (T+transit(R, L))*u(L)-2*pi*J
        active = (lhs(np.full_like(R, lo)) > 0) & (lhs(np.full_like(R, hi)) < 0)
        assert np.min(np.sum(active, axis=0)) > 2
        lookup = CubicSpline(u(arr[::800])[::-1], arr[::800][::-1])
        L = lookup(2*pi*J/T).clip(lo, hi)
        for i in range(5):
            d = (T+transit(R, L))*u(L, 1)+transit_derivative(R, L)*u(L)
            L = (L-lhs(L)/d).clip(lo, hi)
        assert np.max(abs(lhs(L)[active])) < 1.e-10
        H = occupation(L)/abs(u(L, 1))
        den = T+transit(R, L)+transit_derivative(R, L)*u(L)/u(L, 1)
        def integral(den):
            return .5*(rb-ra)*np.sum(active*(H/den)*v(R)*W)
        return abs(integral(den)/raw-1), abs(integral(T)/raw-1), np.sum(active[:, 0])
    err, bad, count = np.array([sample(T) for T in (201., 701., 2029.)]).T
    print(f"k={k:.2f} min shear={amin:.4f} crossings={int(count[0])}-{int(count[-1])}"
          f" error={max(err):.2e} missing phase derivative={min(bad):.2e}")
    assert max(err) < 1.e-6 and min(bad) > 5.e-5


for idx in (1.02, 1.5, 2.35, 3.47):
    check(idx)

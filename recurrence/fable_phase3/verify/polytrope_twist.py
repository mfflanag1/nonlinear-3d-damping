"""Radial period T(h,L) inside isotropic polytropes f0 = (E0-E)_+^k (Lane-Emden index n = k+3/2, units r = xi, U = -theta).
h = energy above the circular orbit.  Question: is T strictly increasing in L at fixed h (and in E at fixed L)?"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
x, wx = np.polynomial.legendre.leggauss(120); th = np.pi/2*x; wth = np.pi/2*wx
def star(n):
    f = lambda s, y: [y[1], -2*y[1]/s-np.maximum(y[0], 0)**n]
    s0 = 1e-3; y0 = [1-s0**2/6+n*s0**4/120, -s0/3+n*s0**3/30]
    ev = lambda s, y: y[0]; ev.terminal = True; ev.direction = -1
    sol = solve_ivp(f, (s0, 400), y0, rtol=1e-12, atol=1e-14, events=ev, dense_output=True, method='DOP853')
    x1 = sol.t[-1]; mu = -x1**2*sol.sol(x1)[1]
    g = np.r_[np.linspace(s0, 5, 8001)[:-1], np.geomspace(5, x1, 8001)] if x1 > 5 else np.linspace(s0, x1, 12001)
    v = sol.sol(g); t0 = CubicHermiteSpline(g, v[0], v[1]); t1 = CubicHermiteSpline(g, v[1], f(g, v)[1])
    def U(r):
        ri = np.clip(r, s0, x1); t = t0(ri)
        return np.where(r < s0, -(1-r*r/6), np.where(r <= x1, -t, mu/x1-mu/r))
    def dU(r):
        ri = np.clip(r, s0, x1); d = t1(ri)
        return np.where(r < s0, r/3, np.where(r <= x1, -d, mu/r**2))
    return x1, mu, U, dU
def bis(F, lo, hi, it=90):
    for _ in range(it):
        mid = .5*(lo+hi); s = F(mid) < 0; lo = np.where(s, mid, lo); hi = np.where(s, hi, mid)
    return .5*(lo+hi)
def period(h, L, U, dU, x1):
    """h, L arrays of equal length"""
    h = h[:, None]; L = L[:, None]
    rc = bis(lambda r: r**3*dU(r)-L**2, np.full_like(L, 1e-6), np.full_like(L, 50*x1))
    V = lambda r: L**2/(2*r*r)+U(r); dV = lambda r: -L**2/r**3+dU(r); Vc = V(rc)
    X = np.sqrt(h)*np.sin(th)[None, :]; pos = X > 0
    lo = np.where(pos, rc, 1e-3*rc*np.minimum(1, L/np.sqrt(2*h+L*L))); hi = np.where(pos, 60*x1, rc)
    r = bis(lambda r: np.sign(r-rc)*np.sqrt(np.maximum(V(r)-Vc, 0))-X, lo*np.ones_like(X), hi*np.ones_like(X))
    return np.sqrt(2)*np.sum(wth*2*X/dV(r), axis=1), (Vc+h)[:, 0]
print("grid: r_c/x1 from 0.02 to 2 (17 values), E from just above the circular orbit to 0.9 of the way to the escape energy (17 values)")
for k in (1.05, 1.5, 2.0, 2.5, 3.0, 3.4):
    x1, mu, U, dU = star(k+1.5); Einf = mu/x1
    res = []
    for r0 in x1*np.geomspace(.02, 2, 17):
        L = np.sqrt(r0**3*dU(np.array([r0])))[0]; Vc = L*L/(2*r0*r0)+U(np.array([r0]))[0]
        hh = (Einf-Vc)*np.r_[.003, .01, .03, np.linspace(.07, .9, 14)]
        vals = []
        for d in (2e-3, 1e-3):                          # two step sizes as an error check
            LL = np.full(len(hh), L)
            Tp = period(hh, LL*(1+d), U, dU, x1)[0]; Tm = period(hh, LL*(1-d), U, dU, x1)[0]
            dh = d*hh; Hp = period(hh+dh, LL, U, dU, x1)[0]; Hm = period(hh-dh, LL, U, dU, x1)[0]
            t = .5*(Tp+Tm); vals.append(((Tp-Tm)/(2*d)/t, (Hp-Hm)/(2*dh)/t*(Einf-Vc)))
        err = np.max(abs(vals[0][0]-vals[1][0])/abs(vals[1][0]))
        res += [(r0/x1, a/(Einf-Vc), u, v, err) for a, u, v in zip(hh, *vals[1])]
    res = np.array(res); i = np.argmin(res[:, 2]/np.minimum(res[:, 0], 1)**2); j = np.argmin(res[:, 3])
    print(f"k={k:4.2f}: dlnT/dlnL at fixed h: min {res[:,2].min():.4f}, min of ratio to min(1,r_c/x1)^2 {res[i,2]/min(res[i,0],1)**2:.2f} (r_c/x1={res[i,0]:.2f}, h-fraction={res[i,1]:.3f}), step error {res[:,4].max():.1e};"
          f"  dlnT/dh at fixed L: min {res[j,3]:.4f} (r_c/x1={res[j,0]:.2f}, h-fraction={res[j,1]:.3f})")

"""Independent stellar background and orbit integrals for the audit.

Written from the definitions in the two manuscripts, without reference to the
authors' verify/star.py.  Units: Lane-Emden variables, y(0)=1,
y'' + 2y'/r = -y^n, n = k + 3/2, so 4*pi*rho = y^n and
U(r) = e0 - y(r) inside, -M/r outside, e0 = -M/R.
The distribution is f = a0 (e0-E)_+^k with a0 = 1/(4 pi c_k),
c_k = (2 pi)^{3/2} Gamma(k+1)/Gamma(k+5/2).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.special import gamma


class Star:
    def __init__(self, k, nr=60001):
        self.k = float(k)
        n = self.k + 1.5
        self.n = n
        r0 = 1e-4
        y0 = 1 - r0**2 / 6 + n * r0**4 / 120
        yp0 = -r0 / 3 + n * r0**3 / 30

        def rhs(r, Y):
            y, yp = Y
            return [yp, -max(y, 0.0) ** n - 2 * yp / r]

        def hit(r, Y):
            return Y[0]
        hit.terminal = True
        hit.direction = -1
        sol = solve_ivp(rhs, [r0, 200.0], [y0, yp0], method="DOP853",
                        rtol=1e-13, atol=1e-15, events=hit, dense_output=True)
        R = float(sol.t_events[0][0])
        self.R = R
        self.M = -R**2 * float(sol.y_events[0][0][1])
        self.e0 = -self.M / R
        self.U0 = self.e0 - 1.0
        rg = np.linspace(0.0, R, nr)
        yg = np.empty(nr)
        ypg = np.empty(nr)
        small = rg < r0
        rs = rg[small]
        yg[small] = 1 - rs**2 / 6 + n * rs**4 / 120
        ypg[small] = -rs / 3 + n * rs**3 / 30
        Y = sol.sol(rg[~small])
        yg[~small] = Y[0]
        ypg[~small] = Y[1]
        yg[-1] = 0.0
        ug = rg**2
        dydu = np.empty(nr)
        dydu[1:] = ypg[1:] / (2 * rg[1:])
        dydu[0] = -1.0 / 6
        self._y = CubicHermiteSpline(ug, yg, dydu)
        self._yu = self._y.derivative()
        self.R2 = R * R
        self.ck = (2 * np.pi) ** 1.5 * gamma(self.k + 1) / gamma(self.k + 2.5)
        self.a0 = 1.0 / (4 * np.pi * self.ck)

    # potential as a function of u = r^2
    def U(self, u):
        u = np.asarray(u, dtype=float)
        ins = u <= self.R2
        out = np.empty_like(u)
        out[ins] = self.e0 - self._y(u[ins])
        out[~ins] = -self.M / np.sqrt(u[~ins])
        return out

    def Uu(self, u):
        u = np.asarray(u, dtype=float)
        ins = u <= self.R2
        out = np.empty_like(u)
        out[ins] = -self._yu(u[ins])
        out[~ins] = 0.5 * self.M / u[~ins] ** 1.5
        return out

    def p(self, E):
        """p = -G'(E)."""
        return self.k * self.a0 * np.clip(self.e0 - E, 0, None) ** (self.k - 1)

    def G(self, E):
        return self.a0 * np.clip(self.e0 - E, 0, None) ** self.k

    # ---- orbits ---------------------------------------------------------
    def D0(self, u, E, j):
        return 2 * u * (E - self.U(u)) - j * j

    def uE(self, E):
        """squared radius where U = E (E < 0)."""
        if E >= self.e0:
            return (self.M / E) ** 2
        return brentq(lambda u: float(self._y(u)) - (self.e0 - E), 0.0, self.R2,
                      xtol=1e-300, rtol=1e-15)

    def ucirc(self, E):
        """squared radius of the circular orbit of energy E."""
        f = lambda u: (E - float(self.U(np.array([u]))[0])
                       - u * float(self.Uu(np.array([u]))[0]))
        return brentq(f, 0.0, self.uE(E), xtol=1e-300, rtol=1e-15)

    def jcirc(self, E):
        uc = self.ucirc(E)
        return np.sqrt(max(self.D0(np.array([uc]), E, 0.0)[0], 0.0))

    def turns(self, E, j):
        uE = self.uE(E)
        if j == 0.0:
            return 0.0, uE
        uc = self.ucirc(E)
        f = lambda u: float(self.D0(np.array([u]), E, j)[0])
        if f(uc) <= 0:
            raise ValueError("no regular orbit")
        up = brentq(f, uc, uE, xtol=1e-300, rtol=1e-15)
        um = brentq(f, 0.0, uc, xtol=1e-300, rtol=1e-15)
        # polish the inner root by the fixed point u = j^2 / (2(E-U(u)))
        for _ in range(3):
            um = j * j / (2 * (E - float(self.U(np.array([um]))[0])))
        return um, up

    def orbit(self, E, j, n=96):
        """Period, apsidal advance and cosine data on midpoint nodes.

        u_theta = um + (up-um) sin^2(theta/2), dt = Q^{-1/2} dtheta / 2,
        Delta = pi + j H (manuscript XVI eq. (10)).
        """
        um, up = self.turns(E, j)
        th = np.pi * (np.arange(n) + 0.5) / n
        s2 = np.sin(th / 2) ** 2
        u = um + (up - um) * s2
        Q = self.D0(u, E, j) / ((u - um) * (up - u))
        if j == 0.0:
            Q0 = 2 * (E - self.U0) / up
        else:
            Q0 = j * j / (um * up)
        w = np.pi / n
        a = Q ** -0.5
        b = (a - Q0 ** -0.5) / u
        T = w * a.sum()
        H = w * b.sum()
        return dict(E=E, j=j, um=um, up=up, T=T, H=H, Delta=np.pi + j * H,
                    th=th, u=u, a=a, b=b, Q0=Q0, n=n)

    def g(self, E, j):
        o = self.orbit(E, j)
        return 2 * o["H"] / o["T"]

    def omega_slow(self, E, j):
        o = self.orbit(E, j)
        return 2 * j * o["H"] / o["T"]

    def half_path(self, o, th):
        """time and azimuth from pericentre at parameters th in [0, pi]."""
        n = o["n"]
        k = np.arange(1, n)
        ca = np.array([(o["a"] * np.cos(m * o["th"])).sum() for m in range(n)]) * 2 / n
        cb = np.array([(o["b"] * np.cos(m * o["th"])).sum() for m in range(n)]) * 2 / n
        th = np.asarray(th, dtype=float)
        S = np.sin(np.outer(th, k)) / k
        ia = ca[0] / 2 * th + S @ ca[1:]
        ib = cb[0] / 2 * th + S @ cb[1:]
        t = 0.5 * ia
        um, up, j = o["um"], o["up"], o["j"]
        if j == 0.0:
            phi = np.where(th > 0, np.pi / 2, 0.0)
        else:
            phi0 = np.arctan2(np.sqrt(up) * np.sin(th / 2), np.sqrt(um) * np.cos(th / 2))
            phi = phi0 + 0.5 * j * ib
        u = um + (up - um) * np.sin(th / 2) ** 2
        Qm = np.cos(np.outer(th, np.arange(n))) @ np.r_[ca[0] / 2, ca[1:]]
        return t, phi, u, Qm  # Qm = Q^{-1/2} interpolated


def panels(o, per=16, layers=None):
    """Gauss-Legendre nodes on [0, pi] graded towards theta = 0 at the
    pericentre scale sqrt(um/up); returns nodes and weights."""
    x, w = np.polynomial.legendre.leggauss(per)
    um, up = o["um"], o["up"]
    c = np.sqrt(um / up) if um > 0 else 1e-6
    c = min(max(c / 8, 1e-9), np.pi / 4)
    edges = [0.0, c]
    while edges[-1] * 1.5 < np.pi:
        edges.append(edges[-1] * 1.5)
    edges[-1] = np.pi if edges[-1] > np.pi * 0.8 else edges[-1]
    if edges[-1] != np.pi:
        edges.append(np.pi)
    edges = np.array(edges)
    a, b = edges[:-1], edges[1:]
    th = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * x[None, :]).ravel()
    wt = (0.5 * (b - a)[:, None] * w[None, :]).ravel()
    return th, wt


def coefficients(star, o, funcs, th=None, wt=None):
    """Radial mean and slow coefficient W_{-1,2} of radial functions.

    funcs(r) must return an array (nfunc, len(r)).  Uses the reflection
    symmetry about pericentre: W = (2/T) int_0^{T/2} v(r) cos(2 phi - w t) dt.
    """
    if th is None:
        th, wt = panels(o)
    t, phi, u, Qm = star.half_path(o, th)
    r = np.sqrt(u)
    V = funcs(r)
    dt = 0.5 * Qm * wt
    ws = 2 * (o["Delta"] - np.pi) / o["T"]
    mean = 2 * (V * dt).sum(axis=1) / o["T"]
    slow = 2 * (V * (np.cos(2 * phi - ws * t) * dt)).sum(axis=1) / o["T"]
    return mean, slow

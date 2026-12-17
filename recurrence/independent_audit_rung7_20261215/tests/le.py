"""Independent Lane-Emden helper (auditor-written; does not use author code).

Units: 4*pi*rho = y_+^n, U = e0 - y inside, Kepler outside, n = k + 3/2.
m(r) = r^2 U'(r) = -r^2 y'(r) is the enclosed mass (times 1, in these units).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


class Star:
    def __init__(self, k, npts=4000):
        self.k = k
        n = self.n = k + 1.5
        r0 = 1e-4
        y0 = 1 - r0**2 / 6 + n * r0**4 / 120
        yp0 = -r0 / 3 + n * r0**3 / 30

        def rhs(r, Y):
            y, yp = Y
            return [yp, -max(y, 0.0) ** n - 2 * yp / r]

        ev = lambda r, Y: Y[0]
        ev.terminal, ev.direction = True, -1
        sol = solve_ivp(rhs, [r0, 5000], [y0, yp0], events=ev, rtol=1e-12,
                        atol=1e-14, dense_output=True)
        self.R = sol.t_events[0][0]
        rr = np.concatenate([[0.0], np.geomspace(r0, self.R, npts)])
        yy = np.empty_like(rr)
        yyp = np.empty_like(rr)
        yy[0], yyp[0] = 1.0, 0.0
        Z = sol.sol(rr[1:])
        yy[1:], yyp[1:] = Z[0], Z[1]
        self.mR = -self.R**2 * sol.sol(self.R)[1]
        self.e0 = -self.mR / self.R
        self._y = CubicSpline(rr, yy)
        self._yp = CubicSpline(rr, yyp)

    def y(self, r):
        r = np.asarray(r, float)
        return np.where(r < self.R, self._y(np.minimum(r, self.R)), 0.0)

    def U(self, r):
        r = np.asarray(r, float)
        inside = self.e0 - self._y(np.minimum(r, self.R))
        return np.where(r < self.R, inside, -self.mR / np.maximum(r, 1e-300))

    def m(self, r):
        r = np.asarray(r, float)
        inside = -r**2 * self._yp(np.minimum(r, self.R))
        return np.where(r < self.R, inside, self.mR)

    def Up(self, r):
        r = np.asarray(r, float)
        return self.m(r) / np.maximum(r, 1e-300) ** 2

    def rho4pi(self, r):
        return np.maximum(self.y(r), 0.0) ** self.n

    # squared-radius functions
    def B(self, s):
        s = np.asarray(s, float)
        return 2 * s * self.U(np.sqrt(s))

    def L(self, s):  # r U'(r) = m/r
        r = np.sqrt(np.asarray(s, float))
        return self.m(r) / np.maximum(r, 1e-300)

    def Y(self, s):  # s L(s) = r m(r)
        r = np.sqrt(np.asarray(s, float))
        return r * self.m(r)

    def Bppp(self, s):
        r = np.sqrt(np.asarray(s, float))
        y = np.maximum(self.y(r), 0.0)
        yp = np.where(r < self.R, self._yp(np.minimum(r, self.R)), 0.0)
        mm = self.m(r)
        d = y**self.n / r - 3 * mm / r**4 + self.n * y**(self.n - 1) * yp
        return d / (4 * r)

    def Ypp(self, s):
        return self.Bpp(s) + np.asarray(s, float) * self.Bppp(s)

    def Bpp(self, s):
        r = np.sqrt(np.asarray(s, float))
        return 0.5 * (self.m(r) / np.maximum(r, 1e-300) ** 3 + self.rho4pi(r))


def dd2(f, a, c, s):
    """Second divided difference f[a,c,s] for distinct nodes."""
    return ((f(s) - f(c)) / (s - c) - (f(c) - f(a)) / (c - a)) / (s - a)


def dd1(f, a, c):
    return (f(c) - f(a)) / (c - a)


_g, _w = np.polynomial.legendre.leggauss(40)
_g = 0.5 * (_g + 1); _w = 0.5 * _w


def dd2_int(fpp, a, c, s):
    """f[a,c,s] = int_simplex f''(a + t1 (c-a) + t2 (s-a)), Duffy-mapped Gauss."""
    T1, T2 = np.meshgrid(_g, _g, indexing="ij")
    W = np.outer(_w, _w)
    t1 = T1
    t2 = (1 - T1) * T2
    J = (1 - T1)
    x = a + t1 * (c - a) + t2 * (s - a)
    return float(np.sum(W * J * fpp(x)))

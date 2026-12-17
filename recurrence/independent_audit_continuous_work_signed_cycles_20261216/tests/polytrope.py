"""Isotropic polytrope G = c (e0-E)_+^k in units rho = theta^n/(4 pi), r = xi, n = k + 3/2."""
import math
import numpy as np
from scipy.integrate import solve_ivp


class Polytrope:
    def __init__(self, k=2.0, ngrid=400001):
        n = k + 1.5
        self.k, self.n = k, n
        xi0 = 1e-6

        def le(xi, y):
            th, dth = y
            return [dth, -max(th, 0.0)**n - 2 * dth / xi]
        ev = lambda xi, y: y[0]
        ev.terminal = True; ev.direction = -1
        sol = solve_ivp(le, (xi0, 60), [1 - xi0**2 / 6, -xi0 / 3], events=ev,
                        rtol=1e-12, atol=1e-14, dense_output=True)
        self.sol, self.xi0 = sol, xi0
        self.Rs = sol.t_events[0][0]
        self.M = -self.Rs**2 * sol.y_events[0][0][1]
        self.e0 = -self.M / self.Rs
        self.Uc = self.e0 - 1.0
        r = np.linspace(0.0, self.Rs, ngrid)
        th, dth = sol.sol(np.maximum(r, xi0))
        th = np.maximum(th, 0.0)
        Mr = np.where(r > 0, -np.maximum(r, xi0)**2 * dth, 0.0)
        Mr[-1] = self.M
        self.r, self.Mr = r, Mr
        self.Ur = self.e0 - th
        # cumulative I1 = int_0^r M/s^2, I2 = int_0^r M^2/s^2
        with np.errstate(divide="ignore", invalid="ignore"):
            f1 = np.where(r > 0, Mr / r**2, 0.0)
            f2 = np.where(r > 0, Mr**2 / r**2, 0.0)
        self.I1 = np.concatenate([[0.0], np.cumsum(0.5 * (f1[1:] + f1[:-1]) * np.diff(r))])
        self.I2 = np.concatenate([[0.0], np.cumsum(0.5 * (f2[1:] + f2[:-1]) * np.diff(r))])

    def Mstar(self, x):
        x = np.asarray(x, float)
        return np.where(x < self.Rs, np.interp(x, self.r, self.Mr), self.M)

    def U(self, x):
        x = np.asarray(x, float)
        return np.where(x < self.Rs, np.interp(x, self.r, self.Ur), -self.M / np.maximum(x, 1e-300))

    def _th(self, r):
        r = np.atleast_1d(np.asarray(r, float))
        th = np.zeros_like(r); dth = np.zeros_like(r)
        ins = r < self.Rs
        if ins.any():
            v = self.sol.sol(np.maximum(r[ins], self.xi0))
            th[ins], dth[ins] = np.maximum(v[0], 0.0), v[1]
        return th, dth, ins

    def B(self, a):
        """B(a) = 2 a U(sqrt a), from the dense ODE solution (smooth)."""
        a = np.atleast_1d(np.asarray(a, float)); r = np.sqrt(a)
        th, _, ins = self._th(r)
        U = np.where(ins, self.e0 - th, -self.M / np.maximum(r, 1e-300))
        return 2 * a * U

    def B2(self, a):
        """B''(a) = M*(r)/(2 r^3) + 2 pi rho(r), r = sqrt a."""
        a = np.atleast_1d(np.asarray(a, float)); r = np.sqrt(np.maximum(a, self.xi0**2))
        th, dth, ins = self._th(r)
        Ms = np.where(ins, -r**2 * dth, self.M)
        rho = np.where(ins, th**self.n / (4 * np.pi), 0.0)
        return Ms / (2 * r**3) + 2 * np.pi * rho

    def B3(self, a):
        """B'''(a) = (1/2r) (2 pi rho/r - 3 M*/(2 r^4) + 2 pi rho'), r = sqrt a."""
        a = np.atleast_1d(np.asarray(a, float)); r = np.sqrt(np.maximum(a, self.xi0**2))
        th, dth, ins = self._th(r)
        Ms = np.where(ins, -r**2 * dth, self.M)
        rho = np.where(ins, th**self.n / (4 * np.pi), 0.0)
        drho = np.where(ins, self.n * th**(self.n - 1) * dth / (4 * np.pi), 0.0)
        return (2 * np.pi * rho / r - 1.5 * Ms / r**4 + 2 * np.pi * drho) / (2 * r)

    def cumI(self, x):
        """I1, I2 at x (x may be inf)."""
        x = np.asarray(x, float)
        ins = x < self.Rs
        I1R, I2R = self.I1[-1], self.I2[-1]
        with np.errstate(divide="ignore"):
            invx = np.where(np.isinf(x), 0.0, 1.0 / np.maximum(x, 1e-300))
        I1 = np.where(ins, np.interp(x, self.r, self.I1), I1R + self.M * (1 / self.Rs - invx))
        I2 = np.where(ins, np.interp(x, self.r, self.I2), I2R + self.M**2 * (1 / self.Rs - invx))
        return I1, I2

    def bnorm2_shells(self, rs, ms):
        """||b||_X^2 = int (M(<r) - M*(r))^2 / r^2 dr for a shell configuration, exact piecewise."""
        order = np.argsort(rs)
        rsort = rs[order]; c = np.concatenate([[0.0], np.cumsum(ms[order])])
        edges = np.concatenate([[0.0], rsort, [np.inf]])
        a, b = edges[:-1], edges[1:]
        I1a, I2a = self.cumI(a); I1b, I2b = self.cumI(b)
        with np.errstate(divide="ignore"):
            inva = np.where(a > 0, 1.0 / np.maximum(a, 1e-300), 0.0)
            invb = np.where(np.isinf(b), 0.0, 1.0 / b)
        term = np.where(c > 0, c**2 * (inva - invb), 0.0) - 2 * c * (I1b - I1a) + (I2b - I2a)
        return float(np.sum(term))

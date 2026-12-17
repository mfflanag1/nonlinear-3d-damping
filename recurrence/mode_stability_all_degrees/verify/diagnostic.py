"""Independent binary64 check using sampled orbits in a linear spline space."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import beta, roots_legendre
from scipy.linalg import eigvalsh
from scipy.fft import dct


class Star:
    def __init__(self, k):
        p = k + 1.5
        self.k = k
        self.p = p
        sol = solve_ivp(
            lambda r, y: (y[1], -2 * y[1] / r - max(0, y[0]) ** p),
            [1e-6, 12],
            [1 - 1e-12 / 6, -1e-6 / 3],
            rtol=1e-13,
            atol=1e-14,
            method="DOP853",
            dense_output=True,
            max_step=0.03,
        ).sol
        x = np.linspace(0, 11, 44001)
        self.y = CubicSpline(x, sol(x)[0])
        self.R = brentq(self.y, 1, 11)
        t, w = roots_legendre(96)
        z = (1 + t) / 2
        self.T = (
            np.sqrt(2) * self.R * np.dot(z / np.sqrt(self.y(self.R * (1 - z * z))), w)
        )

    def circ(self, h):
        r = brentq(lambda r: 2 * self.y(r) + r * self.y(r, 1) - 2 * h, 0, self.R)
        return r, -self.y(r, 1) * r**3

    def orbit(self, h, eta, m):
        c, L2 = self.circ(h)
        fn = lambda r: 2 * r * r * (self.y(r) - h) - L2 * eta
        a = brentq(fn, 0, c, xtol=1e-14)
        b = brentq(fn, c, self.R, xtol=1e-14)
        x = np.pi * (np.arange(m) + 0.5) / m
        r = np.sqrt(a * a + (b * b - a * a) * np.sin(x / 2) ** 2)
        dt = (b * b - a * a) * np.sin(x) / (2 * np.sqrt(fn(r)))
        T = np.pi * dt.mean()
        j = np.arange(1, min(m, 40))
        q = dct(dt, type=2) / (2 * m)
        theta = x + 2 * (q[j] / (q[0] * j)) @ np.sin(j[:, None] * x)
        return r, theta, dt / dt.sum(), T

    def trace(self):
        om = 1.7 * 2 * np.pi / self.T
        residual = []
        bad = []
        for eta in np.linspace(0.03, 0.94, 15):
            h = brentq(lambda h: om * self.orbit(h, eta, 128)[3] - 2 * np.pi, 0, 0.7)
            r, t, w, _ = self.orbit(h, eta, 128)
            V = -2 * self.y(r) - r * self.y(r, 1) - om**2 * r**2 / 2
            residual.append((w * np.cos(t)) @ V)
            bad.append((w * np.cos(t)) @ (V + 0.01 * r * r))
        print(
            "trace k=1.5 frequency",
            om,
            "segments sampled",
            len(bad),
            "max abs",
            max(map(abs, residual)),
            "perturbed min abs",
            min(map(abs, bad)),
        )
        if max(map(abs, residual)) > 2e-6 or min(map(abs, bad)) < 1e-4:
            raise ArithmeticError("resonant curve check")

    def matrix(self, N):
        xx, ww = roots_legendre(N)
        z = (1 + xx) / 2
        pairs = list(zip(z * z, z * ww))
        knots = np.linspace(0, self.R, 2 * N + 1)
        norm = np.sqrt(np.diff(knots**3) / 3)
        n = np.arange(1, 1 + N // 2)
        size = len(knots) - 1
        static = np.zeros((size, size))
        edge = static.copy()
        for h, dh in pairs:
            if h > 0.998:
                continue
            c, L2 = self.circ(h)
            for eta, deta in pairs:
                r, t, w, T = self.orbit(h, eta, 4 * N)
                M = (
                    self.p
                    / (2 * np.sqrt(2) * beta(self.k, 1.5))
                    * L2
                    * T
                    * h ** (self.k - 1)
                    * dh
                    * deta
                )
                # Outside the star each basis function is zero.
                phi = (
                    np.minimum(np.maximum(knots[1:] - r[:, None], 0), np.diff(knots))
                    / norm
                )
                F = (np.cos(n[:, None] * t) * w) @ phi
                static += M * (F.T @ F)
                edge += M * ((F.T / (1 - (T / (self.T * n)) ** 2)) @ F)
        return eigvalsh(static)[-1], eigvalsh(edge)[-1]


if __name__ == "__main__":
    for k in [1.01, 1.5, 2.0]:
        S = Star(k)
        if k == 1.5:
            S.trace()
        for n in [20, 36, 52]:
            a, b = S.matrix(n)
            print(
                f"FP k={k:g} grid={n} static={a:.8f} edge={b:.8f} alpha=1.35 edge={1.35 * b:.8f}",
                flush=True,
            )
            if not (
                a < 1
                and ((k == 1.01 and b > 1) or (k > 1.01 and b < 1))
                and (k != 1.5 or (1.35 * a < 1 < 1.35 * b))
            ):
                raise ArithmeticError("FP control")

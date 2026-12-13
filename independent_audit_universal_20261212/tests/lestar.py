"""Independent Lane-Emden star in the normalization of V-VIII (my own code).

Y(0)=1, (r^2 Y')' = -3 r^2 Y^N, s = r^2, y(s) = Y(sqrt s), P(s) = 2 s y(s).
In s: 4 s y'' + 6 y' = -3 y^N.  P'' = y' - (3/2) y^N  (VIII line 201 / my derivation).

Central region: power series y(s) = sum y_i s^i with y_i = -3 [z^{i-1}](sum y_j z^j)^N / (2i(2i+1)),
so divided differences of P are exact sums of complete homogeneous symmetric polynomials.
Full star: DOP853 in r with tight tolerances, P'' tabulated and splined in s for Q via
Hermite-Genocchi (no cancellation at turning points).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


def series_y(N, nterms=80):
    y = np.zeros(nterms); y[0] = 1.0
    # power series of y^N via the J.C.P. Miller recurrence for g = f^N, f = sum y_j z^j
    g = np.zeros(nterms); g[0] = 1.0
    for i in range(1, nterms):
        # y_i from g_{i-1}
        y[i] = -3.0 * g[i - 1] / (2 * i * (2 * i + 1))
        # update g_i = (1/(i f0)) sum_{k=1}^i ((N+1)k - i) f_k g_{i-k}
        k = np.arange(1, i + 1)
        g[i] = np.sum(((N + 1) * k - i) * y[k] * g[i - k]) / i
    return y


class CentralStar:
    """Exact divided differences of P in the central disk of convergence."""
    def __init__(self, N, nterms=80):
        self.N = N
        self.y = series_y(N, nterms)
        self.p = np.zeros(nterms + 1); self.p[1:] = 2 * self.y  # P = sum p_n s^n
        self.n = nterms + 1
        cr = np.abs(self.y[1:]) ** (1.0 / np.arange(1, nterms))
        self.radius_est = 1.0 / cr[-10:].max()

    def P(self, s):
        return np.polynomial.polynomial.polyval(s, self.p)

    def hsym(self, a, b, s, kmax):
        """h_k(a,b,s) for k=0..kmax, broadcast over arrays."""
        a, b, s = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float), np.asarray(s, float))
        h1 = np.ones_like(a); h2 = np.ones_like(a); h3 = np.ones_like(a)
        out = [h3.copy()]
        for k in range(1, kmax + 1):
            h1 = a * h1
            h2 = b * h2 + h1
            h3 = s * h3 + h2
            out.append(h3.copy())
        return out

    def Q(self, a, b, s):
        """Q = -P[a,b,s] = -sum_n p_n h_{n-2}(a,b,s)."""
        hs = self.hsym(a, b, s, self.n - 3)
        return -sum(self.p[n] * hs[n - 2] for n in range(2, self.n))

    def dQ_over_s(self, a, b, s):
        """(Q(a,b,s) - Q(a,b,0))/s = -P[a,b,s,0] = -sum p_n h_{n-3}(a,b,s)."""
        hs = self.hsym(a, b, s, self.n - 4)
        return -sum(self.p[n] * hs[n - 3] for n in range(3, self.n))


class FullStar:
    def __init__(self, N, ns=40001):
        self.N = N
        cen = series_y(N, 60)
        r0 = 0.05
        s0 = r0 * r0
        Y0 = np.polynomial.polynomial.polyval(s0, cen)
        dY0 = 2 * r0 * np.polynomial.polynomial.polyval(s0, np.polynomial.polynomial.polyder(cen))
        def rhs(r, u):
            Y, dY = u
            return [dY, -2 * dY / r - 3 * np.sign(Y) * abs(Y) ** N]
        ev = lambda r, u: u[0]
        ev.terminal = True; ev.direction = -1
        sol = solve_ivp(rhs, [r0, 50.0], [Y0, dY0], method='DOP853', rtol=1e-13, atol=1e-15,
                        dense_output=True, events=ev)
        self.R = sol.t_events[0][0]
        self.S = self.R ** 2
        self.sol = sol
        self.cen = cen
        self.s0 = s0
        # tabulate y, y' in s on [0,S]
        s = np.linspace(0, self.S, ns)
        y = np.empty_like(s); yp = np.empty_like(s)
        m = s <= s0
        y[m] = np.polynomial.polynomial.polyval(s[m], cen)
        yp[m] = np.polynomial.polynomial.polyval(s[m], np.polynomial.polynomial.polyder(cen))
        r = np.sqrt(s[~m]); Yr = sol.sol(r)
        y[~m] = Yr[0]; yp[~m] = Yr[1] / (2 * r)
        y[-1] = 0.0
        self.s_tab = s
        self.y_tab = np.maximum(y, 0)
        self.yp_tab = yp
        self.Ppp_tab = yp - 1.5 * self.y_tab ** N
        self.Ppp = CubicSpline(s, self.Ppp_tab)
        self.y = CubicSpline(s, self.y_tab)
        self.ys = CubicSpline(s, yp)
        self.p1 = -2 * self.S * yp[-1]  # p1 = -P'(S) = -(2y(S)+2S y'(S)) = -2 S y'(S)

    def P(self, s):
        return 2 * s * self.y(s)

    def dP(self, s):
        return 2 * self.y(s) + 2 * s * self.ys(s)

    # 2D Gauss rule on the simplex (collapsed Gauss-Legendre), weights sum to 1/2
    _xg, _wg = np.polynomial.legendre.leggauss(10)
    _t1 = (_xg + 1) / 2
    T1, T2 = np.meshgrid(_t1, _t1, indexing='ij')
    W1, W2 = np.meshgrid(_wg / 2, _wg / 2, indexing='ij')
    simplex_u = T1.ravel(); simplex_v = ((1 - T1) * T2).ravel()
    simplex_w = (W1 * W2 * (1 - T1)).ravel()

    def Q_hg(self, a, b, s):
        """-P[a,b,s] = -int_simplex P''(...)  (global Gauss; inaccurate on long chords because
        y(s) has complex singularities at |s| ~ 2; kept only for comparison)."""
        a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]; s = np.asarray(s, float)[..., None]
        pts = a + self.simplex_u * (b - a) + self.simplex_v * (s - a)
        return -(self.Ppp(pts) * self.simplex_w).sum(-1)

    def Q(self, a, b, s):
        """-P[a,b,s] by divided differences, expanding from the nearer turn:
        lower half  -(P[a,s]-P[a,b])/(s-b);  upper half  -(P[b,s]-P[a,b])/(s-a).
        Cancellation error ~ 1e-16 |P| /((s-a)(b-a)) only at the extreme quadrature nodes."""
        a, b, s = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float), np.asarray(s, float))
        Pa, Pb, Ps = self.P(a), self.P(b), self.P(s)
        Pab = (Pb - Pa) / (b - a)
        low = s <= (a + b) / 2
        out = np.empty_like(s)
        out[low] = -((Ps[low] - Pa[low]) / (s[low] - a[low]) - Pab[low]) / (s[low] - b[low])
        hi = ~low
        out[hi] = -((Ps[hi] - Pb[hi]) / (s[hi] - b[hi]) - Pab[hi]) / (s[hi] - a[hi])
        return out

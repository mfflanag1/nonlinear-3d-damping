"""Auditor's own Lane-Emden polytrope helper (written without reading any authors' verify/*.py).
Units: y'' + 2y'/r = -y^n, y(0)=1, n = k+3/2.  U = e0 - y inside, U = -M/r outside,
Poisson: Delta U = 4 pi rho, 4 pi rho = y^n.  Phase law f* = A (e0-E)_+^k."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta as Beta

class Poly:
    def __init__(self, k, rtol=1e-13, atol=1e-15):
        self.k = k; self.n = n = k + 1.5
        def rhs(r, Y):
            y, m = Y            # m = -r^2 y' = enclosed mass (4 pi rho = y^n)
            yp = max(y, 0.0)
            return [-m / r**2, r**2 * yp**n]
        r0 = 1e-6
        y0 = 1 - r0**2 / 6 + n * r0**4 / 120
        m0 = r0**3 / 3 - n * r0**5 / 30
        ev = lambda r, Y: Y[0]
        ev.terminal = True; ev.direction = -1
        sol = solve_ivp(rhs, [r0, 1.0e5], [y0, m0], method='DOP853', rtol=rtol, atol=atol,
                        events=ev, dense_output=True)
        self.R = sol.t_events[0][0]; self.M = sol.y_events[0][0][1]
        self.sol = sol; self.r0 = r0
        self.e0 = -self.M / self.R
        self.A = 1.0 / (16 * np.pi**2 * np.sqrt(2) * Beta(1.5, k + 1))
    def y(self, r):
        r = np.asarray(r, float)
        rr = np.clip(r, self.r0, self.R)
        out = self.sol.sol(rr.ravel())[0].reshape(rr.shape)      # dense output needs 1-D input
        out = np.where(r < self.r0, 1 - r**2 / 6, out)
        return np.where(r >= self.R, 0.0, np.maximum(out, 0.0))
    def m(self, r):
        r = np.asarray(r, float)
        rr = np.clip(r, self.r0, self.R)
        out = self.sol.sol(rr.ravel())[1].reshape(rr.shape)
        out = np.where(r < self.r0, r**3 / 3, out)
        return np.where(r >= self.R, self.M, out)
    def U(self, r):
        r = np.asarray(r, float)
        return np.where(r >= self.R, -self.M / np.maximum(r, 1e-300), self.e0 - self.y(r))
    def dU(self, r):
        return self.m(r) / np.asarray(r, float)**2
    def rho4pi(self, r):
        return self.y(r)**self.n

def gl(a, b, N):
    x, w = np.polynomial.legendre.leggauss(N)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

RESULTS = []
def report(name, ok, detail, control=False):
    """control=True means: this check is a NEGATIVE CONTROL and is EXPECTED to FAIL (ok must be False)."""
    if control:
        tag = 'CONTROL-FAILS-AS-EXPECTED' if not ok else 'CONTROL-UNEXPECTEDLY-PASSED(!)'
    else:
        tag = 'PASS' if ok else 'FAIL'
    line = f'[{tag}] {name}: {detail}'
    print(line, flush=True); RESULTS.append((name, tag))
    return ok
def summary():
    bad = [r for r in RESULTS if r[1] in ('FAIL', 'CONTROL-UNEXPECTEDLY-PASSED(!)')]
    print(f'SUMMARY: {len(RESULTS)} checks, {len(bad)} unexpected -> ' + ('ALL AS EXPECTED' if not bad else 'UNEXPECTED: ' + str(bad)))

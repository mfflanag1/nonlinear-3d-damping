"""T8: feedback Lemma 5 (l.253-304): precession deficit 2 pi - Delta of a penetrating orbit scales like depth^alpha,
alpha = k+3 = n+3/2, by direct orbit integration in the Lane-Emden potential (no use of the paper's Kepler-vector
formula).  Also Delta = 2 pi exactly for non-penetrating orbits, sign of the deficit, and (om): the radial
frequency changes only at order depth^(alpha-1) across the strip at fixed E.
Controls: a different index must give a different exponent; the naive exponent n+1 is rejected."""
import numpy as np, sys
from scipy.integrate import solve_ivp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, report, summary

def orbit(P, E, j, ra):
    """integrate from apocentre to the next apocentre; return angular advance and radial period."""
    def rhs(t, Y):
        x, y, vx, vy = Y; r = np.hypot(x, y); a = -float(P.m(r)) / r**3
        return [vx, vy, a * x, a * y]
    ev = lambda t, Y: Y[0] * Y[2] + Y[1] * Y[3]
    ev.direction = -1; ev.terminal = False                 # x.v crosses zero decreasing = apocentre (v2: not terminal; the start itself is a zero)
    Y0 = [ra, 0.0, 0.0, j / ra]
    T0 = 2 * np.pi * (P.M / (-2 * E))**1.5 / np.sqrt(P.M)
    sol = solve_ivp(rhs, [0, 1.5 * T0], Y0, method='DOP853', rtol=3e-14, atol=1e-16, events=ev, first_step=1e-3 * T0)
    te = sol.t_events[0]; ye = sol.y_events[0]
    te_ok = [(t, yv) for t, yv in zip(te, ye) if t > 0.2 * T0]
    t1, Y1 = te_ok[0]
    ang = np.arctan2(Y1[1], Y1[0]) % (2 * np.pi)
    return ang, t1

for k, expect in ((2.0, 5.0), (1.2, 4.2), (3.0, 6.0)):
    P = Poly(k); R = P.R; M = P.M
    a_semi = 1.5 * R; E = -M / (2 * a_semi)
    depths = np.array([0.04, 0.06, 0.09, 0.135, 0.2]) * R
    defs = []; per = []
    for dd in depths:
        p = R - dd
        j = np.sqrt(2 * p * p * (E - float(P.U(p))))
        # apocentre: solve E = U(r) + j^2/2r^2 outside (Kepler): r = (-M - sqrt(M^2 + 2 E j^2)) / (2E)
        ra = (-M - np.sqrt(M * M + 2 * E * j * j)) / (2 * E)
        ang, t1 = orbit(P, E, j, ra)
        d2 = 2 * np.pi - ang if ang > np.pi else -ang
        defs.append(d2); per.append(t1)
    defs = np.array(defs); per = np.array(per)
    sl = np.diff(np.log(defs)) / np.diff(np.log(depths))
    # Richardson-type: slope should approach alpha as depth -> 0 with O(depth) corrections
    lin = np.polyfit(0.5 * (depths[1:] + depths[:-1]) / R, sl, 1)
    report(f'k={k}: deficit 2pi-Delta > 0 (retrograde precession) at all depths', np.all(defs > 0), f'deficits {defs}')
    report(f'k={k}: local exponent -> alpha=k+3={expect}', abs(lin[1] - expect) < 0.12, f'local slopes {np.round(sl,3)}, extrapolated to zero depth {lin[1]:.3f}')
    report(f'k={k}: control: exponent n+1 = {k+2.5}', abs(lin[1] - (k + 2.5)) < 0.12, f'extrapolated {lin[1]:.3f}', control=True)
    if k == 2.0:
        report('control: k=2 data fit the k=1.2 exponent 4.2', abs(lin[1] - 4.2) < 0.12, f'extrapolated {lin[1]:.3f}', control=True)
        # non-penetrating orbit: exact closure
        p = 1.05 * R; j = np.sqrt(2 * p * p * (E + M / p)); ra = (-M - np.sqrt(M * M + 2 * E * j * j)) / (2 * E)
        ang, t1 = orbit(P, E, j, ra); d2 = min(ang, 2 * np.pi - ang)
        report('non-penetrating orbit closes: Delta = 2 pi and Kepler period', d2 < 1e-10 and abs(t1 - 2 * np.pi * M / (-2 * E)**1.5) < 1e-9 * t1, f'|2pi-Delta|={d2:.1e}, period error {abs(t1 - 2*np.pi*M/(-2*E)**1.5):.1e}')
        # (om): at fixed E the period changes across the strip only like depth^(alpha-1)... (P_r)_j = -Delta_E
        TK = 2 * np.pi * M / (-2 * E)**1.5
        dP = np.abs(per - TK)
        slP = np.diff(np.log(dP)) / np.diff(np.log(depths))
        report('(om): |P_r - P_Kepler| at fixed E vanishes to high order in depth (exponent >= alpha-1 = 4)', slP.min() > 3.7, f'local exponents {np.round(slP,3)}, values {dP}')
summary()

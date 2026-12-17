"""t01: Is B_J (dB_J = w dr - (i-J) dtheta) single-valued on the annular chart?

folds/main.tex Sec. 11 ("Every path has small excess") asserts a single-valued
primitive B_J with dB_J = w dr - (i-J) dtheta, "periods vanish by the area
formula", and Thm 14 relies on "this holds regardless of exits by intervening
paths".  We compute the period of w dr - (i-J) dtheta around the annulus for a
genuine stellar-type effective potential (Plummer + centrifugal), on (a) the
oval J itself, (b) another oval J', (c) a wiggly closed loop.  Negative control:
w dr - i dtheta (no tilt) must have zero period.

Part 2: a toy Hamiltonian flow (translations around a square loop in a harmonic
chart) where every particle returns to its start (terminal circle = launch
oval, so every terminal arc integral of (i-j0)dtheta vanishes) but particles whose
loop encircles the chart centre acquire time-lift +2pi.  The lifted tilted cost
P - J*Delta(theta-lift) then jumps by exactly 2*pi*J across the initial circle:
the identity 'cost difference = terminal arc integral' fails for exiting paths.
"""
import numpy as np
from scipy.optimize import brentq

ELL = 0.3


def V(r):
    return -1.0 / np.sqrt(1.0 + r * r) + ELL / (2.0 * r * r)


def dV(r):
    return r / (1.0 + r * r) ** 1.5 - ELL / r ** 3


rmin = brentq(dV, 0.05, 5.0)
Vmin = V(rmin)


def turns(E):
    a = brentq(lambda r: V(r) - E, 1e-3, rmin, xtol=1e-15, rtol=1e-15)
    b = brentq(lambda r: V(r) - E, rmin, 50.0, xtol=1e-15, rtol=1e-15)
    return a, b


GL_X, GL_W = np.polynomial.legendre.leggauss(160)


def _phi_integrals(E, phi_hi):
    """Gauss-Legendre in phi on (0, phi_hi): smooth integrands, no endpoint evaluation."""
    a, b = turns(E)
    m, h = 0.5 * (a + b), 0.5 * (b - a)
    ph = 0.5 * phi_hi * (GL_X + 1.0)
    wq = 0.5 * phi_hi * GL_W
    rr = m - h * np.cos(ph)
    # use the nearer turning value as the energy so that kin^2 keeps its exact sign near turns
    Eref = np.where(ph < 0.5 * np.pi, V(a), V(b))
    kin = np.sqrt(np.maximum(2.0 * (Eref - V(rr)), 1e-300))
    act = np.sum(wq * kin * h * np.sin(ph))
    tim = np.sum(wq * h * np.sin(ph) / kin)
    return act, tim, m, h


def action_period(E):
    act, tim, _, _ = _phi_integrals(E, np.pi)
    return act / np.pi, 2.0 * tim


def angle_action(r, w):
    """Action i and angle theta (from pericentre, increasing along the flow)."""
    E = 0.5 * w * w + V(r)
    J, T = action_period(E)
    a, b = turns(E)
    m, h = 0.5 * (a + b), 0.5 * (b - a)
    phi_r = np.arccos(np.clip((m - r) / h, -1, 1))
    if phi_r <= 0.0:
        return J, 0.0
    _, t, _, _ = _phi_integrals(E, phi_r)
    u = 2 * np.pi / T
    th = u * t if w >= 0 else 2 * np.pi - u * t
    return J, th


def loop_integrals(rs, ws, Jlabel):
    """Return (period of w dr - (i-J)dth, period of w dr - i dth) along closed loop."""
    ii = np.empty(len(rs))
    th = np.empty(len(rs))
    for k, (r, w) in enumerate(zip(rs, ws)):
        ii[k], th[k] = angle_action(r, w)
    # closed loop: append first point; angle increments wrapped to (-pi, pi]
    rr = np.append(rs, rs[0]); wwv = np.append(ws, ws[0])
    iic = np.append(ii, ii[0]); thc = np.append(th, th[0])
    dr = np.diff(rr)
    dth = (np.diff(thc) + np.pi) % (2 * np.pi) - np.pi
    wm = 0.5 * (wwv[1:] + wwv[:-1]); im = 0.5 * (iic[1:] + iic[:-1])
    I_wdr = np.sum(wm * dr)
    I_idth = np.sum(im * dth)
    return I_wdr - np.sum((im - Jlabel) * dth), I_wdr - I_idth, I_wdr


def oval_points(E, n):
    a, b = turns(E)
    m, h = 0.5 * (a + b), 0.5 * (b - a)
    ph = np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi / n  # avoid exact turning points
    r = m - h * np.cos(ph)
    sgn = np.where(np.sin(ph) >= 0, 1.0, -1.0)
    w = sgn * np.sqrt(np.maximum(2 * (E - V(r)), 0.0))
    return r, w


def part1():
    E0 = Vmin + 0.08
    J0, T0 = action_period(E0)
    print(f"[setup] ell={ELL} rmin={rmin:.6f} Vmin={Vmin:.6f} E0={E0:.4f} J0={J0:.6f} period={T0:.6f}")
    N = 1600
    results = []
    # (a) the oval J0 itself
    r, w = oval_points(E0, N)
    pt, ctrl, iw = loop_integrals(r, w, J0)
    results.append(("oval J0", pt, ctrl, iw, J0))
    # (b) another oval J'
    E1 = Vmin + 0.12
    r, w = oval_points(E1, N)
    pt, ctrl, iw = loop_integrals(r, w, J0)
    results.append(("oval J' (label J0)", pt, ctrl, iw, J0))
    # (c) wiggly loop between the two ovals: radial interpolation in phi with wiggle
    a0, b0 = turns(E0); a1, b1 = turns(E1)
    ph = np.linspace(0, 2 * np.pi, N, endpoint=False)
    lam = 0.5 + 0.35 * np.sin(5 * ph) * np.cos(2 * ph)
    Eph = E0 + lam * (E1 - E0)
    rs = []; ws = []
    for p, E in zip(ph, Eph):
        a, b = turns(E)
        m, h = 0.5 * (a + b), 0.5 * (b - a)
        rr = m - h * np.cos(p)
        rs.append(rr)
        ws.append((1 if np.sin(p) >= 0 else -1) * np.sqrt(max(2 * (E - V(rr)), 0.0)))
    pt, ctrl, iw = loop_integrals(np.array(rs), np.array(ws), J0)
    results.append(("wiggly loop (label J0)", pt, ctrl, iw, J0))
    ok_all = True
    for name, pt, ctrl, iw, J in results:
        rel = abs(pt - 2 * np.pi * J) / (2 * np.pi * J)
        ok = rel < 2e-3 and abs(ctrl) < 2e-3 * abs(iw)
        ok_all &= ok
        print(f"[period] {name:24s} oint(w dr-(i-J)dth)={pt:+.6f}  2*pi*J={2*np.pi*J:.6f}  rel.dev={rel:.2e}"
              f" | control oint(w dr - i dth)={ctrl:+.2e} (|oint w dr|={abs(iw):.4f})  {'OK' if ok else 'MISMATCH'}")
    print(f"PART1 {'PASS' if ok_all else 'FAIL'}: B_J has period 2*pi*J != 0 -> NOT single-valued; control exact form has zero period")
    return ok_all


def part2():
    """Harmonic chart q,p ; i=(q^2+p^2)/2 ; theta=atan2(q,p) increases along H0 flow."""
    J = 0.5
    rho = np.sqrt(2 * J)
    a = 2.5 * rho  # square loop side
    legs = [(a, 0.0), (0.0, a), (-a, 0.0), (0.0, -a)]  # translation velocities over unit time each
    nx = 721
    xs = np.linspace(0, 2 * np.pi, nx, endpoint=False) + 1e-3
    C = []
    Dl = []
    Pa = []
    for x in xs:
        q, p = rho * np.sin(x), rho * np.cos(x)
        th_prev = np.arctan2(q, p)
        lift = 0.0
        P = 0.0
        for (cq, cp) in legs:
            # H = cq*p - cp*q ; qdot=cq, pdot=cp ; Lagrangian p qdot - H = cp*q
            nsub = 400
            dt = 1.0 / nsub
            for _ in range(nsub):
                qm = q + 0.5 * cq * dt
                P += cp * qm * dt  # midpoint rule exact for linear q(t)
                q += cq * dt; p += cp * dt
                th = np.arctan2(q, p)
                d = (th - th_prev + np.pi) % (2 * np.pi) - np.pi
                lift += d
                th_prev = th
        assert abs(q - rho * np.sin(x)) < 1e-9 and abs(p - rho * np.cos(x)) < 1e-9
        Dl.append(lift)
        Pa.append(P)
        C.append(P - J * lift)  # lifted tilted action (boundary primitive terms cancel: z_T=z_0)
    C = np.array(C); Dl = np.array(Dl); Pa = np.array(Pa)
    ks = np.round(Dl / (2 * np.pi)).astype(int)
    jumps = np.diff(np.append(C, C[0]))
    big = np.abs(jumps) > 0.5 * np.pi * J
    print(f"[toy] every particle returns to its start (terminal circle = launch oval, all terminal arc integrals of (i-j0)dth = 0)")
    print(f"[toy] time-lift windings k present: {sorted(set(ks.tolist()))}; fraction with k!=0: {np.mean(ks!=0):.3f}")
    print(f"[toy] physical action P(x): max |jump| between neighbours = {np.max(np.abs(np.diff(Pa))):.3e} (continuous)")
    print(f"[toy] lifted tilted cost C=P-J*lift: jumps at {np.sum(big)} places, sizes {np.unique(np.round(jumps[big],6))} ; 2*pi*J={2*np.pi*J:.6f}")
    ok = np.sum(big) == 2 and np.allclose(np.abs(jumps[big]), 2 * np.pi * J, atol=1e-6)
    print(f"PART2 {'PASS' if ok else 'FAIL'}: cost differences between particles with identical terminal arcs differ by 2*pi*J for the subarc that winds around the chart centre")
    # negative control: loop that does NOT enclose the centre for any particle (small square)
    return ok


if __name__ == "__main__":
    np.set_printoptions(precision=6)
    ok1 = part1()
    ok2 = part2()
    print("RESULT t01:", "B_J single-valuedness FALSIFIED (period 2*pi*J); lift bookkeeping needed" if (ok1 and ok2) else "INCONCLUSIVE")

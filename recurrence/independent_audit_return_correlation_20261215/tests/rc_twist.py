#!/usr/bin/env python3
"""Independent numerical test of the angular-coefficient bounds (two) in Appendix A (auditor's code).

Operator at fixed radial frequency x0 (the paper's "fixed x"), from L^2(r^2 dr) on the central ball
to L^2(d^-2 dl):
    (K_j c)(l) = (x0/pi) int_{r_-(l)}^{2 r_c} sin(j Theta_l(r)) zeta(r) c(r) dr,
    Theta_l(r) = x0 int_{r_-}^r V^{-1/2},  V = 2(E(x0,l) - U(r)) - l/r^2.
Scaling r = d rho, l = d^2 z, kappa = j d gives ||K_j|| = d^{-1/2} ||Kt_kappa|| with
Kt: L^2(rho^2 d rho) -> L^2(dz). Claims of (two):
    ||K_j|| <~ min(d^-1/2, d^-1 j^-1/2)      <=>  ||Kt_kappa|| <~ min(1, kappa^-1/2) uniformly in d,
    ||d_E K_j|| <~ d^-1 j^{1/2}               <=>  d ||d_E Kt_kappa|| <~ kappa^{1/2}.
The star is Lane-Emden k=3/2 (n=3) scaled so that U = Uc + r^2/2 + O(r^4); E - Uc = 1/2.
Failing control: the same operator with a twist-free phase (Theta independent of l apart from its
start at r_-) loses the kappa^{-1/2} gain.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.sparse.linalg import svds

NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    if ok:
        NP += 1
    else:
        NF += 1
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


# ---------------- Lane-Emden potential, U(r) - Uc = 3 (1 - theta(r)), theta'' + 2 theta'/r = -theta^3
def lane_emden(n=3.0, rmax=2.5):
    r0 = 1e-4
    th0 = 1 - r0 ** 2 / 6 + n * r0 ** 4 / 120
    dth0 = -r0 / 3 + n * r0 ** 3 / 30
    sol = solve_ivp(lambda r, y: [y[1], -max(y[0], 0) ** n - 2 * y[1] / r], (r0, rmax), [th0, dth0],
                    rtol=1e-12, atol=1e-14, dense_output=True)
    rr = np.concatenate([[0.0], np.linspace(r0, rmax, 40001)])
    th = np.concatenate([[1.0], sol.sol(rr[1:])[0]])
    return CubicSpline(rr, 3.0 * (1.0 - th))     # U - Uc


DU = lane_emden()
XG, WG = np.polynomial.legendre.leggauss(200)


def roots(E, ell):
    """S = r^2 roots of F(S) = 2 S (E - DU(sqrt S)) - ell (E measured from Uc)."""
    Fs = lambda S: 2 * S * (E - DU(np.sqrt(S))) - ell
    Stop = brentq(lambda S: E - DU(np.sqrt(S)), 1e-12, 6.0)
    Sg = np.linspace(1e-14, Stop, 4001)
    Speak = Sg[np.argmax(Fs(Sg))]
    Sm = brentq(Fs, 0.0, Speak, xtol=1e-18, rtol=1e-15) if ell > 0 else 0.0
    Sp = brentq(Fs, Speak, Stop, xtol=1e-16, rtol=1e-15)
    return Sm, Sp, Fs


def Omega(E, ell):
    Sm, Sp, Fs = roots(E, ell)
    Sc, Sh = 0.5 * (Sp + Sm), 0.5 * (Sp - Sm)
    ph = 0.5 * np.pi * (XG + 1)
    S = Sc - Sh * np.cos(ph)
    g = Fs(S) / ((S - Sm) * (Sp - S))
    T = 0.5 * np.pi * np.sum(WG / np.sqrt(g))
    return 2 * np.pi / T


def build_Kt(d, kappa, zs, E0, x0, Eofz, rc, twist=True, dE=0.0, rho=None):
    """Discretised Kt (rows: z with weight dz; columns: rho with weight drho and input weight rho^2)."""
    rho_max = 2 * rc / d
    zeta = lambda r: np.where(r <= rc, 1.0, np.where(r >= 2 * rc, 0.0,
                              np.exp(-1.0 / np.clip((2 * rc - r) / rc, 1e-300, None)) /
                              (np.exp(-1.0 / np.clip((2 * rc - r) / rc, 1e-300, None)) +
                               np.exp(-1.0 / np.clip((r - rc) / rc, 1e-300, None)))))
    Es = Eofz(zs) + dE
    xs = np.array([Omega(E, d * d * z) for E, z in zip(Es, zs)]) if dE != 0.0 else np.full(zs.size, x0)
    # inner turning points rho_-(z): V = 2(E - DU(d rho)) - z/rho^2 = 0
    rlo = np.array([brentq(lambda p: 2 * (E - DU(d * p)) - z / p ** 2, 1e-6, 0.5 / d) for E, z in zip(Es, zs)])
    if rho is None:     # common grid for all energies: start below every turning point
        drho = min(0.01, 0.35 / (kappa * 2.0 + 1e-12))
        rho = np.arange(0.95 * rlo.min(), rho_max, drho) + 0.5 * drho
    w = np.full(rho.size, rho[1] - rho[0])
    ns = 6000
    M = np.zeros((zs.size, rho.size))
    for i, (E, z, x, r0) in enumerate(zip(Es, zs, xs, rlo)):
        s = np.linspace(0, np.sqrt(rho_max - r0), ns)
        p = r0 + s ** 2
        V = 2 * (E - DU(d * p)) - z / p ** 2
        integ = np.where(s > 0, 2 * s / np.sqrt(np.clip(V, 1e-300, None)), 0.0)
        integ[0] = 2.0 / np.sqrt(max(2 * z / r0 ** 3 - 2 * d * DU(d * r0, 1), 1e-300))   # 2/sqrt(V'(rho_-))
        Phi_s = x * np.concatenate([[0.0], np.cumsum(0.5 * (integ[1:] + integ[:-1]) * np.diff(s))])
        phi = np.interp(rho, p, Phi_s, left=0.0)
        if not twist:   # control: phase independent of z apart from its start at rho_-(z)
            phi = np.clip(rho - r0, 0, None) * x / np.sqrt(2 * E)
        inside = rho > r0
        M[i] = np.where(inside, (x / np.pi) * np.sin(kappa * phi) * zeta(d * rho), 0.0)
    dz = np.gradient(zs)
    A = np.sqrt(dz)[:, None] * M * (np.sqrt(w) / rho)[None, :]
    return A, rho


def opnorm(A):
    if min(A.shape) < 3:
        return np.linalg.norm(A, 2)
    return float(svds(A, k=1, return_singular_vectors=False, tol=1e-6)[0])


def main():
    print("Appendix A (two) angular-coefficient operator test; numpy", np.__version__)
    E0 = 0.5
    x0 = Omega(E0, 1e-14)
    xE = (Omega(E0 + 1e-4, 1e-14) - Omega(E0 - 1e-4, 1e-14)) / 2e-4
    xl = (Omega(E0, 2e-3) - Omega(E0, 1e-14)) / 2e-3
    print("   Lane-Emden n=3 core: x0 = Omega(E0,0) = %.6f (harmonic limit 2), Omega_E = %.4f, Omega_l = %.4f"
          % (x0, xE, xl))
    check("twist present: Omega_E < 0 on the tested energy (chart: -x_E >~ 1)", xE < -0.05, "%.4f" % xE)
    # E(x0, l) by tabulation in l and root solving
    ltab = np.linspace(0, 0.01, 41)
    Etab = np.array([brentq(lambda E: Omega(E, max(l, 1e-14)) - x0, E0 - 0.05, E0 + 0.05, xtol=1e-14)
                     for l in ltab])
    Ecs = CubicSpline(ltab, Etab)
    rc = 0.05
    res = {}
    for d in (0.04, 0.01, 0.0025):
        Eofz = lambda z, d=d: Ecs(d * d * z)
        for kappa in (0.05, 0.25, 1.0, 4.0, 16.0, 64.0):
            nz = int(min(1500, max(200, 60 * kappa)))
            zs = np.linspace(0.5, 2.0, nz)
            A, _ = build_Kt(d, kappa, zs, E0, x0, Eofz, rc)
            res[(d, kappa)] = opnorm(A)
            del A
            print("   d=%.4f kappa=%6.2f  ||Kt|| = %.5f   ||Kt||/min(1,kappa^-1/2) = %.4f"
                  % (d, kappa, res[(d, kappa)], res[(d, kappa)] / min(1.0, kappa ** -0.5)))
    norm = {k: v / min(1.0, k[1] ** -0.5) for k, v in res.items()}
    per_d = {d: max(v for (dd, kk), v in norm.items() if dd == d) for d in (0.04, 0.01, 0.0025)}
    check("(two) size: ||K_j|| d^{1/2} / min(1,(jd)^{-1/2}) bounded, uniformly as d decreases 0.04 -> 0.0025",
          max(per_d.values()) / min(per_d.values()) < 1.5 and max(per_d.values()) < 5,
          "max over kappa by d: %s" % {k: round(v, 4) for k, v in per_d.items()})
    sl = {}
    for d in (0.04, 0.01, 0.0025):
        ks = np.array([4.0, 16.0, 64.0])
        sl[d] = np.polyfit(np.log(ks), np.log([res[(d, k)] for k in ks]), 1)[0]
    # thresholds fixed before the first run: the paper's <~ allows C L^C, and the proof sums O(L) dyadic radial
    # pieces, so a logarithmic factor in kappa is admissible (log-slope at most 1/ln 4 ~ 0.36 above -1/2 here)
    check("(two) size: oscillatory gain, slope of log||Kt|| in log kappa on [4,64] is -1/2 up to a log factor "
          "(in (-0.75,-0.3))", all(-0.75 < v < -0.3 for v in sl.values()), str({k: round(v, 3) for k, v in sl.items()}))

    # control: twist-free phase
    d = 0.01
    Eofz = lambda z: Ecs(d * d * z)
    cn = {}
    for kappa in (4.0, 16.0, 64.0):
        zs = np.linspace(0.5, 2.0, int(min(1500, max(200, 60 * kappa))))
        cn[kappa] = opnorm(build_Kt(d, kappa, zs, E0, x0, Eofz, rc, twist=False)[0])
    slc = np.polyfit(np.log(list(cn)), np.log(list(cn.values())), 1)[0]
    print("   control (no twist) d=0.01: %s, slope %.3f" % ({k: round(v, 4) for k, v in cn.items()}, slc))
    check("control: twist-free phase keeps ||Kt|| ~ const (slope > -0.15), so the kappa^{-1/2} gain needs the twist",
          slc > -0.15, "slope %.3f" % slc)

    # derivative bound: d ||d_E Kt|| / kappa^{1/2} bounded (central difference at fixed l and c)
    dres = {}
    for d in (0.04, 0.01):
        Eofz = lambda z, d=d: Ecs(d * d * z)
        for kappa in (1.0, 4.0, 16.0, 64.0):
            zs = np.linspace(0.5, 2.0, int(min(1500, max(200, 60 * kappa))))
            h = 2e-5
            _, grid = build_Kt(d, kappa, zs, E0, x0, Eofz, rc)
            Ap, _ = build_Kt(d, kappa, zs, E0, x0, Eofz, rc, dE=+h, rho=grid)
            Am, _ = build_Kt(d, kappa, zs, E0, x0, Eofz, rc, dE=-h, rho=grid)
            dn = opnorm((Ap - Am) / (2 * h))
            del Ap, Am
            dres[(d, kappa)] = d * dn / kappa ** 0.5
            print("   d=%.4f kappa=%6.2f  ||d_E Kt|| = %.4f   d ||d_E Kt|| / kappa^{1/2} = %.5f"
                  % (d, kappa, dn, dres[(d, kappa)]))
    check("(two) derivative: d ||d_E Kt|| / kappa^{1/2} <~ 1 on the tested range (sanity size)",
          max(dres.values()) < 1.0, "max %.4f" % max(dres.values()))
    pdm = {dd: max(v for (d2, k), v in dres.items() if d2 == dd) for dd in (0.04, 0.01)}
    check("(two) derivative: uniform in d (max over kappa at d=0.01 within 2x of d=0.04)",
          pdm[0.01] <= 2 * pdm[0.04], str({k: round(v, 4) for k, v in pdm.items()}))
    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()

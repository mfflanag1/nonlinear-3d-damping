"""Independent numerical test of Lemma 9 (gap) on the Lane-Emden k=3/2 (n=3) star.

Volume- and ell-preserving spherical rearrangements p = G(E_in) are produced by the time-1
Hamiltonian flow of h = eps*phi(E)*chi(ell)*sin(k theta + alpha) in canonical (theta, J_r),
i.e. theta' = x dh/dE, E' = -x dh/dtheta (dz = 4 pi^2 x^{-1} dE dtheta dell is preserved).
Checks:
  (i)   K = int E (p - f_*) dz equals int K_z dz  (volume preservation / primitive identity)
  (ii)  pointwise |p - f_*|^2 <= 2 a_max K_z
  (iii) Hamiltonian expansion H(p)-H(f_*) = K - ||F_p - F_*||^2/2  (via int U_* h = -int m_* m_h / r^2)
  (iv)  coercivity ratio ||F_p-F_*||_X^2 / (2K) <= q_* = 3/4 (+o(1)) -> H(p)-H(f_*) >= c ||.||^2
  (v)   q_* = sup 4 pi rho/(4 pi rho + U'/r) = 3/4 at the centre for several k
Controls: a non-area-preserving map breaks (i); a_min in place of a_max breaks (ii);
          an inverted (non-monotone) profile makes the quadratic form indefinite.
Run:  python3 -B -I pb_lemma9.py
"""
import os
import sys
import numpy as np
from scipy.special import beta as Beta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # own tests dir only
from pb_free_packets import Star, bump as _bump  # noqa: E402
import mpmath as mp  # noqa: E402

# v2 (after run 1): the closed form K_z = (E-Ein)G(Ein) - (Gint(E)-Gint(Ein)) cancels catastrophically
# where |E-Ein| is tiny (run-1 FAIL of (ii) was this rounding; see logs/pb_lemma9_diag.log). The pointwise
# check now evaluates h and K_z from their defining integrals (64-point Gauss-Legendre) and rechecks every
# point the quadrature flags with 40-digit mpmath, split at the kink e0.
_XG, _WG = np.polynomial.legendre.leggauss(64)


def stable_hK(S, Ez, Ein):
    lo, hi = np.minimum(Ez, Ein), np.maximum(Ez, Ein)
    half = 0.5 * (hi - lo)
    h = np.zeros(np.broadcast(Ez, Ein).shape)
    K = np.zeros_like(h)
    for x, w in zip(_XG, _WG):
        u = 0.5 * (hi + lo) + half * x
        au = S.a(u)
        h += w * half * au
        K += w * half * np.abs(Ez - u) * au
    return h, K


def pointwise_max_ratio(S, Ez, Ein, aref):
    """max over points of h^2/(2 aref K_z); GL64 first, 40-digit recheck where GL64 exceeds 1."""
    Ez = np.broadcast_to(Ez, Ein.shape)
    h, K = stable_hK(S, Ez, Ein)
    act = h > 0
    r = np.where(act, h ** 2 / np.maximum(2 * aref * K, 1e-300), 0.0)
    flag = np.argwhere(r > 1.0)          # v3: every point above one is rechecked exactly (run 2 flagged > 1+1e-9)
    if flag.size == 0:
        return float(r.max()), 0, 0
    mp.mp.dps = 40
    kC, km1, E0 = mp.mpf(S.k) * mp.mpf(S.C), mp.mpf(S.k) - 1, mp.mpf(S.st.e0)
    worst, nviol = 0.0, 0
    for idx in flag:
        t = tuple(idx)
        E, Ei = mp.mpf(float(Ez[t])), mp.mpf(float(Ein[t]))
        lo, hi = min(E, Ei), max(E, Ei)
        top = min(hi, E0)
        if top <= lo:
            continue
        af = (lambda u: kC * (E0 - u) ** km1)
        hh = mp.quad(af, [lo, top])
        KK = mp.quad(lambda u: abs(E - u) * af(u), [lo, top])
        ar = mp.mpf(float(aref[t])) if np.ndim(aref) else mp.mpf(float(aref))
        rr = float(hh ** 2 / (2 * ar * KK))
        worst = max(worst, rr)
        nviol += rr > 1.0
    r[r > 1.0] = 0.0
    return max(float(r.max()), worst), int(flag.shape[0]), nviol


def bump(s):
    return _bump(s) / np.exp(-4.0)   # normalised to max 1


NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    NP += bool(ok)
    NF += (not ok)
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


def qstar(st):
    r = np.linspace(1e-4, st.xi1 * 0.999, 20000)
    rho4 = st.th(r) ** st.n            # 4 pi rho in these units
    Upr = st.Up(r)
    q = rho4 / (rho4 + Upr / r)
    return q.max(), r[q.argmax()]


class Setup:
    def __init__(self, st, Ea, Eb, la, lb, nE=200, nth=128, nl=16, nr=1500):
        self.st = st
        self.k = st.n - 1.5
        k = self.k
        Bk = 0.5 * Beta(1.5, k + 1)
        ck = 4 * np.pi * 2 ** 1.5 * Bk
        self.C = 1.0 / (4 * np.pi * ck)             # 4 pi rho = Psi^n  <=>  G = C (e0-E)_+^k
        self.Ea, self.Eb, self.la, self.lb = Ea, Eb, la, lb
        self.dE = (Eb - Ea) / nE
        self.E = Ea + (np.arange(nE) + 0.5) * self.dE
        self.dl = (lb - la) / nl
        self.l = la + (np.arange(nl) + 0.5) * self.dl
        self.th = -np.pi + 2 * np.pi * np.arange(nth) / nth
        self.nth = nth
        # orbit tables
        self.tab = []
        Efine = np.linspace(Ea, Eb, 801)
        self.xfine = []
        rmax = 0.0
        for ell in self.l:
            a, b, x, phi, theta = st.orbit_table(self.E, ell, nphi=4097)
            self.tab.append((a, b, x, phi, theta))
            self.xfine.append(st.orbit_table(Efine, ell, nphi=2049)[2])
            rmax = max(rmax, np.sqrt(b.max()))
        self.Efine = Efine
        self.r = np.linspace(0, rmax * 1.001, nr)
        # r at grid points (for int U_* h) and theta_+(r) per orbit
        self.rpt = np.zeros((nl, nE, nth))
        self.thp = np.zeros((nl, nE, nr))
        for il, (a, b, x, phi, theta) in enumerate(self.tab):
            for ie in range(nE):
                ph = np.interp(np.abs(self.th), theta[ie], phi)
                S = 0.5 * (a[ie] + b[ie]) - 0.5 * (b[ie] - a[ie]) * np.cos(ph)
                self.rpt[il, ie] = np.sqrt(S)
                c = ((a[ie] + b[ie]) / 2 - self.r ** 2) / ((b[ie] - a[ie]) / 2)
                self.thp[il, ie] = np.interp(np.arccos(np.clip(c, -1, 1)), phi, theta[ie])
        self.W = np.array([4 * np.pi ** 2 / t[2] * self.dE * self.dl * (2 * np.pi / nth) for t in self.tab])  # (nl,nE)

    def G(self, E, inverted=False):
        g = self.C * np.clip(self.st.e0 - E, 0, None) ** self.k
        if inverted:   # population inversion: a smooth step up across [Uc+0.6,Uc+0.8], dropped again above Uc+0.93
            Uc = self.st.Uc
            S1 = 0.5 * (1 + np.tanh((E - (Uc + 0.70)) / 0.04))
            S2 = 0.5 * (1 + np.tanh((E - (Uc + 0.96)) / 0.01))
            g = g + 2.0 * self.C * S1 * (1 - S2)
        return g

    def Gint(self, E):
        return -self.C * np.clip(self.st.e0 - E, 0, None) ** (self.k + 1) / (self.k + 1)

    def a(self, E):
        return self.k * self.C * np.clip(self.st.e0 - E, 0, None) ** (self.k - 1)

    def E_in(self, eps, kk, alpha, phiE, chil, area_preserving=True, nsteps=60):
        E = np.broadcast_to(self.E[None, :, None], (self.l.size, self.E.size, self.nth)).copy()
        th = np.broadcast_to(self.th[None, None, :], E.shape).copy()
        chi = chil[:, None, None]
        xf = self.xfine

        def xof(Ecur):
            out = np.empty_like(Ecur)
            for il in range(self.l.size):
                out[il] = np.interp(Ecur[il], self.Efine, xf[il])
            return out

        def rhs(E, th):
            # backward flow of h = eps phi(E) chi sin(k th + alpha)
            x = xof(E)
            ph, dph = phiE(E)
            s, c = np.sin(kk * th + alpha), np.cos(kk * th + alpha)
            if area_preserving:
                dth = -x * eps * chi * dph * s           # -(x dh/dE)
                dE = x * eps * chi * ph * kk * c        # -(-x dh/dtheta)
            else:                                      # control: drop the Jacobian/coupling
                dth = 0.0 * th
                dE = eps * chi * ph * kk * c
            return dE, dth

        h = 1.0 / nsteps
        for _ in range(nsteps):
            k1 = rhs(E, th)
            k2 = rhs(E + 0.5 * h * k1[0], th + 0.5 * h * k1[1])
            k3 = rhs(E + 0.5 * h * k2[0], th + 0.5 * h * k2[1])
            k4 = rhs(E + h * k3[0], th + h * k3[1])
            E = E + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            th = th + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        return E

    def evaluate(self, Ein, inverted=False):
        Ez = self.E[None, :, None]
        hpt = self.G(Ein, inverted) - self.G(Ez, inverted)
        W = self.W[:, :, None]
        K_moment = np.sum(Ez * hpt * W)
        if inverted:
            Kz = None
        else:
            Kz = (Ez - Ein) * self.G(Ein) - (self.Gint(Ez) - self.Gint(Ein))
        Kint = None if Kz is None else np.sum(Kz * W)
        mass = np.sum(hpt * W)
        # enclosed mass m_h(r): even part of h in theta, integrated over |theta| < theta_+(r)
        sgn = (-1.0) ** np.arange(self.nth // 2 + 1)            # theta grid starts at -pi
        hf = np.fft.rfft(hpt, axis=2) / self.nth * sgn
        c0 = hf[..., 0].real
        A = 2 * hf[..., 1:].real
        kk = np.arange(1, A.shape[-1] + 1)
        m = np.zeros(self.r.size)
        for il in range(self.l.size):
            tp = self.thp[il]                                  # (nE, nr)
            enc = 2 * c0[il][:, None] * tp
            enc += np.einsum("ek,ekr->er", A[il] / kk, 2 * np.sin(kk[None, :, None] * tp[:, None, :]))
            m += np.sum(self.W[il][:, None] / (2 * np.pi / self.nth) * enc, axis=0)
        r = self.r[1:]
        F2 = np.trapezoid((m[1:] / r) ** 2, r) + m[-1] ** 2 / self.r[-1]
        # Poisson identity int U_* h dz = - int m_* m_h / r^2 dr
        Upt = self.st.U(self.rpt)
        lhs = np.sum(Upt * hpt * W)
        mstar = r ** 2 * self.st.Up(r)
        rhs = -np.trapezoid(mstar * m[1:] / r ** 2, r) + m[-1] * self.st.U(self.r[-1])
        kin = np.sum((Ez - Upt) * hpt * W)
        Hdiff = kin - np.trapezoid(mstar * m[1:] / r ** 2, r) - self.st.M * m[-1] / self.r[-1] - 0.5 * F2
        # (1/2)(||F_p||^2-||F_*||^2) = <F_*,F_h> + ||F_h||^2/2, tails beyond the grid included
        amax = None if inverted else self.a(np.minimum(Ez, Ein))
        amin = None if inverted else self.a(np.maximum(Ez, Ein))
        return dict(h=hpt, Kz=Kz, Kmom=K_moment, Kint=Kint, mass=mass, F2=F2, Ulhs=lhs, Urhs=rhs,
                    Hdiff=Hdiff, amax=amax, amin=amin, Ein=Ein)


def main():
    print("Lemma 9 (gap) numerical test; numpy", np.__version__)
    for kk in (1.5, 2.0, 3.0):
        stk = Star(kk)
        q, rq = qstar(stk)
        check("q_* <= 3/4 for Lane-Emden k=%.1f (n=%.1f)" % (kk, stk.n), q <= 0.75 + 1e-6,
              "sup %.6f at r=%.4f" % (q, rq))
    st = Star(1.5)
    e0, Uc = st.e0, st.Uc
    cases = {
        "interior": (Uc + 0.50, Uc + 0.92),
        "vacuum-edge": (Uc + 0.80, e0 + 0.06),
    }
    la, lb = 0.005, 0.20
    allratio = []
    for name, (Ea, Eb) in cases.items():
        S = Setup(st, Ea, Eb, la, lb)
        chil = bump((S.l - la) / (lb - la))

        def phiE(E, Ea=Ea, Eb=Eb):
            s = (E - Ea) / (Eb - Ea)
            f = bump(s)
            ds = 1e-6
            df = (bump(s + ds) - bump(s - ds)) / (2 * ds) / (Eb - Ea)
            return f, df

        for kk, alpha in ((1, 0.3), (2, 1.1), (3, -0.4)):
            for eps in (0.02, 0.05, 0.1):
                Ein = S.E_in(eps, kk, alpha, phiE, chil)
                R = S.evaluate(Ein)
                sig = np.abs(R["Ein"] - S.E[None, :, None]).max()
                K = R["Kint"]
                relK = abs(R["Kmom"] - K) / K
                Ezb = np.broadcast_to(S.E[None, :, None], Ein.shape)
                rmax, nflag, nviol2 = pointwise_max_ratio(S, Ezb, Ein, R["amax"])
                hs_, Ks_ = stable_hK(S, Ezb, Ein)
                ptmin = (hs_ ** 2 <= 2 * R["amin"] * Ks_ * (1 + 1e-9) + 1e-30)
                relU = abs(R["Ulhs"] - R["Urhs"]) / max(abs(R["Ulhs"]), 1e-300)
                Hid = abs(R["Hdiff"] - (K - 0.5 * R["F2"])) / K
                ratio = R["F2"] / (2 * K)
                allratio.append(ratio)
                print("   %-11s k=%d eps=%.2f sigma=%.3e  K=%.4e  relK=%.1e  mass/|h|_1=%.1e  relU=%.1e  "
                      "Hid=%.1e  ||F||^2/(2K)=%.4f  Hdiff/K=%.4f  max h^2/(2a_max K_z)=%.15f (GL-flagged %d, exact viol %d)  pts(a_min) viol=%d"
                      % (name, kk, eps, sig, K, relK, abs(R["mass"]) / np.sum(np.abs(R["h"]) * S.W[:, :, None]),
                         relU, Hid, ratio, R["Hdiff"] / K, rmax, nflag, nviol2, (~ptmin).sum()))
                check("%s k=%d eps=%.2f: (i) K = int E(p-f*) = int K_z (rel < 1e-3)" % (name, kk, eps), relK < 1e-3,
                      "%.2e" % relK)
                check("%s k=%d eps=%.2f: (ii) |p-f*|^2 <= 2 a_max K_z at all %d points (cancellation-free, "
                      "40-digit recheck)" % (name, kk, eps, Ein.size), rmax <= 1.0 and nviol2 == 0, "max ratio %.15f" % rmax)
                check("%s k=%d eps=%.2f: (iii) H(p)-H(f*) = K - ||F_p-F_*||^2/2 (rel < 2e-3)" % (name, kk, eps),
                      Hid < 2e-3 and relU < 2e-3, "Hid %.1e relU %.1e" % (Hid, relU))
                check("%s k=%d eps=%.2f: (iv) ||F_p-F_*||^2/(2K) <= 3/4" % (name, kk, eps), 0 < ratio <= 0.75,
                      "%.4f" % ratio)
        # controls on this setup
        Ein = S.E_in(0.05, 2, 1.1, phiE, chil, area_preserving=False)
        R = S.evaluate(Ein)
        relK = abs(R["Kmom"] - R["Kint"]) / R["Kint"]
        check("%s control: non-area-preserving map breaks (i) by > 100x the tolerance" % name, relK > 0.1,
              "relK %.3e" % relK)
        Ein = S.E_in(0.05, 2, 1.1, phiE, chil)
        R = S.evaluate(Ein)
        hs_, Ks_ = stable_hK(S, np.broadcast_to(S.E[None, :, None], Ein.shape), Ein)
        rmin = np.where(hs_ > 0, hs_ ** 2 / np.maximum(2 * R["amin"] * Ks_, 1e-300), 0.0)
        nviol = int((rmin > 1 + 1e-3).sum())   # margin far above quadrature rounding
        check("%s control: a_min in place of a_max violates (ii) somewhere" % name, nviol > 0, "%d points" % nviol)
        if name == "interior":
            Rinv = S.evaluate(Ein, inverted=True)
            check("interior control: inverted profile (a_*<0 on a band) gives int E (p-f) < 0 (no coercivity)",
                  Rinv["Kmom"] < 0, "K = %.3e" % Rinv["Kmom"])
    print("   coercivity ratios: min %.4f max %.4f (bound q_* = 0.75)" % (min(allratio), max(allratio)))
    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()

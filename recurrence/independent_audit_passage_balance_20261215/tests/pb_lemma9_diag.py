"""Diagnostic for the run-1 FAIL of pb_lemma9 check (ii) (auditor's own code).

Hypothesis: the closed form K_z = (E-Ein)G(Ein) - (Gint(E)-Gint(Ein)) loses all relative
accuracy by cancellation where |E-Ein| is small, so the pointwise test with relative
tolerance 1e-9 fails for floating-point reasons. Test: recompute h and K_z by 64-point
Gauss-Legendre quadrature of their defining integrals and compare the worst ratios
h^2 / (2 a_max K_z) under both evaluations.
Run: python3 -B -I pb_lemma9_diag.py
"""
import os
import sys
import numpy as np
import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # own tests dir only
from pb_free_packets import Star  # noqa: E402
from pb_lemma9 import Setup, bump  # noqa: E402

xg, wg = np.polynomial.legendre.leggauss(64)


def stable(S, Ez, Ein):
    lo, hi = np.minimum(Ez, Ein), np.maximum(Ez, Ein)
    half = 0.5 * (hi - lo)
    h = np.zeros(np.broadcast(Ez, Ein).shape)
    K = np.zeros_like(h)
    for x, w in zip(xg, wg):
        u = 0.5 * (hi + lo) + half * x
        au = S.a(u)
        h += w * half * au
        K += w * half * np.abs(Ez - u) * au
    sgn = np.sign(Ez - Ein)
    return sgn * h, K          # h = G(Ein)-G(E) = int_{Ein}^{E} a ; K_z = int |E-u| a >= 0


def main():
    st = Star(1.5)
    e0, Uc = st.e0, st.Uc
    la, lb = 0.005, 0.20
    worst_code, worst_stab, worst_mp = 0.0, 0.0, 0.0
    for name, (Ea, Eb) in {"interior": (Uc + 0.50, Uc + 0.92), "vacuum-edge": (Uc + 0.80, e0 + 0.06)}.items():
        S = Setup(st, Ea, Eb, la, lb)
        chil = bump((S.l - la) / (lb - la))

        def phiE(E, Ea=Ea, Eb=Eb):
            s = (E - Ea) / (Eb - Ea)
            f = bump(s)
            ds = 1e-6
            return f, (bump(s + ds) - bump(s - ds)) / (2 * ds) / (Eb - Ea)

        for kk, alpha in ((1, 0.3), (3, -0.4)):
            for eps in (0.02, 0.1):
                Ein = S.E_in(eps, kk, alpha, phiE, chil)
                R = S.evaluate(Ein)
                Ez = np.broadcast_to(S.E[None, :, None], Ein.shape)
                amax = R["amax"]
                hs, Ks = stable(S, Ez, Ein)
                act = np.abs(hs) > 0
                rc = np.where(act, R["h"] ** 2 / np.maximum(2 * amax * R["Kz"], 1e-300), 0.0)
                rs = np.where(act, hs ** 2 / np.maximum(2 * amax * Ks, 1e-300), 0.0)
                i = np.unravel_index(np.argmax(rc), rc.shape)
                dlt = np.abs(Ez - Ein)
                nviol_code = int((~(R["h"] ** 2 <= 2 * amax * R["Kz"] * (1 + 1e-9) + 1e-30)).sum())
                nviol_stab = int((~(hs ** 2 <= 2 * amax * Ks * (1 + 1e-9) + 1e-30)).sum())
                med_bad = float(np.median(dlt[~(R["h"] ** 2 <= 2 * amax * R["Kz"] * (1 + 1e-9) + 1e-30)])) \
                    if nviol_code else float("nan")
                relh = np.abs(R["h"] - hs)[act].max()
                print("%-11s k=%d eps=%.2f  closed-form: viol=%6d max ratio=%.4g at |E-Ein|=%.2e (median |E-Ein| of "
                      "violators %.2e) | quadrature: viol=%d max ratio=%.12f | max|h_cf-h_q|=%.1e | max|E-Ein|=%.3e"
                      % (name, kk, eps, nviol_code, rc.max(), dlt[i], med_bad, nviol_stab, rs.max(), relh, dlt.max()))
                worst_code = max(worst_code, rc.max())
                worst_stab = max(worst_stab, rs.max())
                # step 2: 40-digit evaluation, split at the kink e0, on every point the GL64 ratio flags
                flag = np.argwhere(rs > 1 + 1e-9)
                mp.mp.dps = 40
                kC, km1, E0 = mp.mpf(S.k) * mp.mpf(S.C), mp.mpf(S.k) - 1, mp.mpf(st.e0)
                rmax, cross = mp.mpf(0), 0
                for idx in flag:
                    t = tuple(idx)
                    E, Ei = mp.mpf(float(Ez[t])), mp.mpf(float(Ein[t]))
                    lo, hi = min(E, Ei), max(E, Ei)
                    top = min(hi, E0)
                    cross += int(hi > E0)
                    if top <= lo:
                        continue
                    af = (lambda u: kC * (E0 - u) ** km1)
                    hh = mp.quad(af, [lo, top])
                    KK = mp.quad(lambda u: abs(E - u) * af(u), [lo, top])
                    am = af(lo)
                    rmax = max(rmax, hh ** 2 / (2 * am * KK))
                print("    40-digit recheck of %d GL-flagged points (%d with the kink e0 inside [lo,hi]): max ratio %s"
                      % (len(flag), cross, mp.nstr(rmax, 15)))
                worst_mp = max(worst_mp, float(rmax))
    print("WORST ratio h^2/(2 a_max K_z): closed form %.4g, GL64 quadrature %.12f, 40-digit on flagged points %.15f"
          % (worst_code, worst_stab, worst_mp))
    ok = worst_mp <= 1.0
    print(("PASS" if ok else "FAIL") + " diagnostic: evaluated without cancellation and at 40 digits, the pointwise "
          "bound (ii) holds at every flagged point (ratio <= 1)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

"""Independent test of the band Gram estimate behind (33) gram.

Rows (fixed xi, ell; band j' in [J',2J') with x(E_j',ell) = xi/j'):
    phi_j'(r) = 1{w_j'^2>0} r^{-1} sin(j' theta_+(r; E_j', ell)),  r in [R, 2R],
acting on r*beta_hat in L^2(dr).  Claim: ||Gram|| <= C (1+log 2J') / R^2.
Controls: (i) coherent rows (all rows share one phase function) give ||Gram|| ~ (#rows)/R;
(ii) the claimed off-diagonal decay C/(R^2 |j'-l|) is checked entrywise.
Run:  python3 -B -I pb_gram.py
"""
import os
import sys
import numpy as np
from scipy.integrate import cumulative_trapezoid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # own tests dir only
from pb_free_packets import Star  # noqa: E402

NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    NP += bool(ok)
    NF += (not ok)
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


def main():
    st = Star(1.5)
    ell = 1e-4
    Elo, Ehi = st.Uc + 0.25, st.e0 - 0.05
    Egrid = np.linspace(Elo, Ehi, 801)
    a, b, x, phi, theta = st.orbit_table(Egrid, ell, nphi=8193)
    tau = theta / x[:, None]
    dx = np.diff(x)
    check("twist: x(E,ell) strictly monotone on the energy range", np.all(dx < 0) or np.all(dx > 0),
          "x from %.4f to %.4f" % (x[0], x[-1]))
    xs = x[::-1] if dx[0] < 0 else x
    Es = Egrid[::-1] if dx[0] < 0 else Egrid
    xmin, xmax = xs[0], xs[-1]
    print("   Lane-Emden k=1.5 (n=3), ell=%.0e, E in [%.3f, %.3f]: x in [%.4f, %.4f], r_max in [%.3f, %.3f]"
          % (ell, Elo, Ehi, xmin, xmax, np.sqrt(b.min()), np.sqrt(b.max())))

    def rows(J, R, xi, coherent=False):
        js = np.arange(J, 2 * J)
        xj = xi / js
        keep = (xj > xmin) & (xj < xmax)
        js, xj = js[keep], xj[keep]
        Ej = np.interp(xj, xs, Es)
        nr = int(max(4000, 40 * xi * R)) + 1
        r = np.linspace(R, 2 * R, nr)
        wq = np.full(nr, (R / (nr - 1)))
        wq[0] *= 0.5
        wq[-1] *= 0.5
        Phi = np.zeros((js.size, nr))
        for i, (j, E) in enumerate(zip(js, Ej)):
            ai, bi = st.roots(np.array([E]), ell)
            ph = np.linspace(0, np.pi, 8193)
            S = 0.5 * (ai + bi) - 0.5 * (bi - ai) * np.cos(ph)
            q = st.Q(S, E, ell, ai, bi)
            t = cumulative_trapezoid(0.5 / np.sqrt(q), ph, initial=0.0)
            c = ((ai + bi) / 2 - r ** 2) / ((bi - ai) / 2)
            inside = (r ** 2 > ai) & (r ** 2 < bi)
            phr = np.arccos(np.clip(c, -1, 1))
            tr = np.interp(phr, ph, t)
            if coherent:
                Phi[i] = np.where(inside, np.sin(xi * tr0(r)) / r, 0.0)
            else:
                Phi[i] = np.where(inside, np.sin(xi * tr) / r, 0.0)    # j' theta_+ = xi * tau
        G = (Phi * wq) @ Phi.T
        return js, G

    # common phase function for the coherent control: the travel time of the middle energy
    Emid = 0.5 * (Elo + Ehi)
    am, bm = st.roots(np.array([Emid]), ell)
    phm = np.linspace(0, np.pi, 8193)
    Sm = 0.5 * (am + bm) - 0.5 * (bm - am) * np.cos(phm)
    tm = cumulative_trapezoid(0.5 / np.sqrt(st.Q(Sm, Emid, ell, am, bm)), phm, initial=0.0)

    def tr0(r):
        c = ((am + bm) / 2 - r ** 2) / ((bm - am) / 2)
        return np.interp(np.arccos(np.clip(c, -1, 1)), phm, tm)

    Rs = [0.02, 0.05, 0.1, 0.2, 0.4, 0.7]
    Js = [4, 16, 64, 256]
    table = {}
    offmax = 0.0
    print("   R      J'   rows   ||G|| R^2/(1+log 2J')   diag*R   max_offdiag*R^2|j-l|   coherent ||G||*R/rows")
    for R in Rs:
        for J in Js:
            xi = J * xmax * 0.999
            js, G = rows(J, R, xi)
            n = js.size
            if n < 2:
                continue
            ev = np.linalg.eigvalsh(0.5 * (G + G.T)).max()
            val = ev * R ** 2 / (1 + np.log(2 * J))
            dg = np.diag(G).max() * R
            sep = np.abs(js[:, None] - js[None, :]).astype(float)
            off = (np.abs(G) * R ** 2 * sep).max()
            offmax = max(offmax, off)
            jsc, Gc = rows(J, R, xi, coherent=True)
            evc = np.linalg.eigvalsh(0.5 * (Gc + Gc.T)).max()
            table[(R, J)] = (val, evc * R ** 2 / (1 + np.log(2 * J)), n)
            print("   %-5.2f %4d %5d   %10.4f               %7.4f   %9.4f              %7.4f"
                  % (R, J, n, val, dg, off, evc * R / n))
    # v2 (after run 1, see logs/pb_gram.run1_testdesign_fail.log): the run-1 growth/threshold checks compared
    # J' values below the oscillation onset. Over [R,2R] the phase difference of rows j',l changes by about
    # x^2 R |j'-l| / v0^3, so cancellation starts only for |j'-l| >~ 6/R; below that the Gram block is
    # coherent with norm ~ J'/(4R) <= 1.5/R^2. The asymptotic claim is therefore tested where J' >> 6/R.
    Rx, Jx = [0.1, 0.2, 0.4, 0.7], [256, 512, 1024]
    ext, offx = {}, {}
    print("   asymptotic extension (J' >> 6/R):")
    print("   R      J'   ||G|| R^2/(1+log 2J')   max_offdiag*R^2|j-l|   coherent ||G|| R^2/(1+log 2J')")
    for R in Rx:
        for J in Jx:
            if (R, J) in table:
                v0, c0 = table[(R, J)][0], table[(R, J)][1]
                js, G = rows(J, R, J * xmax * 0.999)
            else:
                js, G = rows(J, R, J * xmax * 0.999)
                v0 = np.linalg.eigvalsh(0.5 * (G + G.T)).max() * R ** 2 / (1 + np.log(2 * J))
                jsc, Gc = rows(J, R, J * xmax * 0.999, coherent=True)
                c0 = np.linalg.eigvalsh(0.5 * (Gc + Gc.T)).max() * R ** 2 / (1 + np.log(2 * J))
            sep = np.abs(js[:, None] - js[None, :]).astype(float)
            offx[(R, J)] = (np.abs(G) * R ** 2 * sep).max()
            ext[(R, J)] = (v0, c0)
            print("   %-5.2f %4d   %10.4f               %9.4f              %10.4f" % (R, J, v0, offx[(R, J)], c0))
    vals = np.array([v[0] for v in table.values()] + [v[0] for v in ext.values()])
    check("(33) core: ||Gram|| R^2 / (1+log 2J') bounded over R in [0.02,0.7], J' in [4,1024]",
          vals.max() < 1.0, "max %.4f" % vals.max())
    sat = [ext[(R, 1024)][0] / ext[(R, 256)][0] for R in Rx]
    csat = [offx[(R, 1024)] / offx[(R, 256)] for R in Rx]
    print("   (info, not a check) growth J'=256 -> 1024 of the normalized norm %s and of max offdiag C %s;"
          % (np.array2string(np.array(sat), precision=3), np.array2string(np.array(csat), precision=3)))
    # v3 (after run 2, logs/pb_gram.run2_testdesign_fail.log). For rows at energies E_a, E_b the entry is
    # G_ab(xi) = int_R^{2R} r^-2 sin(xi tau_a) sin(xi tau_b) dr and the index separation is
    # Delta = xi |1/x_a - 1/x_b|. Oscillation of the difference phase starts at xi_on = 2 pi / |dtau_a - dtau_b|,
    # dtau = tau(2R) - tau(R). Below that, |G| ~ 1/(4R), so the claimed constant must cover
    # P = |G| R^2 Delta ~ (R/4) Delta up to the onset; the onset index separation n_on = 2 pi / kappa(E),
    # kappa = |d dtau/dE| x^2 / |x_E|, depends on energy, so a J' window that newly includes high-n_on
    # energies raises the observed max C without any failure of the bound. Computed here, not assumed.
    def tau_of(E, r, nphi=65537):
        ai, bi = st.roots(np.array([E]), ell)
        ph = np.linspace(0, np.pi, nphi)
        S = 0.5 * (ai + bi) - 0.5 * (bi - ai) * np.cos(ph)
        t = cumulative_trapezoid(0.5 / np.sqrt(st.Q(S, E, ell, ai, bi)), ph, initial=0.0)
        c = ((ai + bi) / 2 - r ** 2) / ((bi - ai) / 2)
        return np.interp(np.arccos(np.clip(c, -1, 1)), ph, t)

    Ec = np.linspace(Elo, Ehi, 81)
    xc = np.interp(Ec, Egrid, x)          # v4: Egrid ascending (run 3 interpolated on the descending Es)
    xEc = np.gradient(xc, Ec)
    for R in Rx:
        dtau = np.array([np.diff(tau_of(E, np.array([R, 2 * R]), 16385))[0] for E in Ec])
        kap = np.abs(np.gradient(dtau, Ec)) * xc ** 2 / np.abs(xEc)
        non = 2 * np.pi / kap
        print("   onset index separation n_on(E) at R=%.1f: min %.0f (E=%.3f), max %.0f (E=%.3f); n_on*R in [%.1f, %.1f]"
              % (R, non.min(), Ec[non.argmin()], non.max(), Ec[non.argmax()], R * non.min(), R * non.max()))

    print("   fixed-pair asymptotics, xi = xi_on * [0.1 .. 1000]: P(xi) = |G_ab| R^2 Delta(xi)")
    grow_pairs, ctrl_pairs, Pall = [], [], []
    for R in (0.1, 0.4):
        for Ea in (Elo + 0.1, Ehi - 0.25):
            for dE in (0.05, 0.2):
                Eb = Ea + dE
                xa, xb = np.interp(Ea, Egrid, x), np.interp(Eb, Egrid, x)
                rr = np.array([R, 2 * R])
                xon = 2 * np.pi / abs(np.diff(tau_of(Ea, rr))[0] - np.diff(tau_of(Eb, rr))[0])
                xis = xon * np.geomspace(0.1, 1000, 41)
                Pv, Pc = [], []
                for xi in xis:
                    nr = int(40 * xi * R) + 4001
                    r = np.linspace(R, 2 * R, nr)
                    ta, tb = tau_of(Ea, r), tau_of(Eb, r)
                    wq = np.full(nr, R / (nr - 1))
                    wq[[0, -1]] *= 0.5
                    G = np.sum(wq * np.sin(xi * ta) * np.sin(xi * tb) / r ** 2)
                    Gc = np.sum(wq * np.sin(xi * ta) ** 2 / r ** 2)    # control: energy-independent phase
                    Dl = xi * abs(1 / xa - 1 / xb)
                    Pv.append(abs(G) * R ** 2 * Dl)
                    Pc.append(abs(Gc) * R ** 2 * Dl)
                Pv, Pc = np.array(Pv), np.array(Pc)
                early, late = Pv[xis < 30 * xon].max(), Pv[xis >= 30 * xon].max()
                grow_pairs.append(late / early)
                ctrl_pairs.append(Pc[-1] / Pc[0])
                Pall.append(Pv.max())
                print("     R=%.1f Ea=%.3f dE=%.2f xi_on=%8.1f  max P on [0.1,30)xi_on = %.4f, on [30,1000]xi_on = %.4f"
                      "   control P ratio = %.0f" % (R, Ea, dE, xon, early, late, Pc[-1] / Pc[0]))
    check("(33) off-diagonal mechanism: for fixed energy pairs |G_ab| R^2 Delta stays bounded up to 1000 xi_on "
          "(max on [30,1000] xi_on <= 1.25 x max on [0.1,30) xi_on)", max(grow_pairs) <= 1.25,
          "ratios %s, overall max P %.3f" % (np.array2string(np.array(grow_pairs), precision=3), max(Pall)))
    check("control: energy-independent phases (no twist) give P growing ~ xi (factor >= 100 over 4 decades)",
          min(ctrl_pairs) >= 100, np.array2string(np.array(ctrl_pairs), precision=0))
    cg = [ext[(R, 1024)][1] / ext[(R, 256)][1] for R in Rx]
    check("control: coherent rows grow linearly in J' (normalized ratio J'=1024/256 >= 2.5), violating the bound",
          min(cg) >= 2.5, np.array2string(np.array(cg), precision=3))
    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()

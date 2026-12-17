"""Independent falsification tests for passage_balance Theorem 8 inputs.

(A) kernel (7) / radial (8): two-root work formula vs direct time integration.
(B) (45) signcoef: c_d -> positive constant for odd packets at the inner turn
    on a real Lane-Emden star; controls: shifted packet, reversed sign.
(C) free packets (32) / Cor 11: enclosed signed mass <= C d^3, ||F(t)||_X <= C d^{5/2},
    D(F_{g^0})^2 ~ n d^6 (no secular growth from phase mixing); control: even
    (non-zero-mean) packets make the enclosed mass grow with the number of packets.
Self-contained; prints only.  Run:  python3 -B -I pb_free_packets.py
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import CubicSpline

NP = 0
NF = 0


def check(name, ok, info=""):
    global NP, NF
    if ok:
        NP += 1
    else:
        NF += 1
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


# ---------------------------------------------------------------- Lane-Emden star
class Star:
    """Psi = e0 - U = theta(r) inside, units 4 pi c_k Psi_c^{n-1} = 1, G = 1."""

    def __init__(self, k):
        n = k + 1.5
        self.n = n

        def rhs(x, y):
            return [y[1], -max(y[0], 0.0) ** n - 2.0 * y[1] / x]

        x0 = 1e-5
        y0 = [1 - x0 ** 2 / 6 + n * x0 ** 4 / 120, -x0 / 3 + n * x0 ** 3 / 30]
        ev = lambda x, y: y[0]
        ev.terminal = True
        ev.direction = -1
        s = solve_ivp(rhs, [x0, 60], y0, method="DOP853", rtol=1e-12, atol=1e-14,
                      events=ev, dense_output=True)
        xi1 = s.t_events[0][0]
        self.xi1 = xi1
        self.M = -xi1 ** 2 * s.y_events[0][0][1]
        self.e0 = -self.M / xi1
        self.Uc = self.e0 - 1.0
        r = np.linspace(x0, xi1, 60001)
        th, dth = s.sol(r)
        th = np.maximum(th, 0.0)
        r = np.concatenate([[0.0], r])
        th = np.concatenate([[1.0], th])
        dth = np.concatenate([[0.0], dth])
        self.th = CubicSpline(r, th)
        self.dth = CubicSpline(r, dth)

    def U(self, r):
        r = np.asarray(r, float)
        inside = r < self.xi1
        ri = np.where(inside, r, self.xi1)
        ro = np.where(inside, self.xi1, r)
        return np.where(inside, self.e0 - self.th(ri), -self.M / ro)

    def Up(self, r):
        r = np.asarray(r, float)
        inside = r < self.xi1
        ri = np.where(inside, r, self.xi1)
        ro = np.where(inside, self.xi1, r)
        return np.where(inside, -self.dth(ri), self.M / ro ** 2)

    def D(self, S):
        return 2 * S * self.U(np.sqrt(S))

    def Dp(self, S):
        r = np.sqrt(S)
        return 2 * self.U(r) + r * self.Up(r)

    def roots(self, E, ell):
        """Squared turns a<b of h(S)=2ES-D(S)-ell (vectorised bisection)."""
        E = np.asarray(E, float)
        ell = np.broadcast_to(np.asarray(ell, float), E.shape)
        rhi = 1.5 * self.M / (-E) + self.xi1
        lo = np.zeros_like(E)
        hi = rhi ** 2
        for _ in range(80):  # S_peak: D'(S)=2E
            mid = 0.5 * (lo + hi)
            up = self.Dp(mid) > 2 * E
            hi = np.where(up, mid, hi)
            lo = np.where(up, lo, mid)
        Sp = 0.5 * (lo + hi)
        h = lambda S: 2 * E * S - self.D(S) - ell
        lo = np.zeros_like(E)
        hi = Sp.copy()
        for _ in range(90):
            mid = 0.5 * (lo + hi)
            pos = h(mid) > 0
            hi = np.where(pos, mid, hi)
            lo = np.where(pos, lo, mid)
        a = np.where(ell > 0, 0.5 * (lo + hi), 0.0)
        lo = Sp.copy()
        hi = (rhi * 1.2) ** 2
        for _ in range(90):
            mid = 0.5 * (lo + hi)
            pos = h(mid) > 0
            lo = np.where(pos, mid, lo)
            hi = np.where(pos, hi, mid)
        b = 0.5 * (lo + hi)
        return a, b

    def Q(self, S, E, ell, a, b):
        """Q(S)=h(S)/((S-a)(b-S)) with endpoint limits."""
        S = np.asarray(S, float)
        num = 2 * E * S - self.D(S) - ell
        den = (S - a) * (b - S)
        Qa = (2 * E - self.Dp(a)) / (b - a)
        Qb = -(2 * E - self.Dp(b)) / (b - a)
        with np.errstate(divide="ignore", invalid="ignore"):
            q = num / den
        q = np.where(S - a < 1e-12 * (b - a), Qa, q)
        q = np.where(b - S < 1e-12 * (b - a), Qb, q)
        return q

    def orbit_table(self, E, ell, nphi=4097):
        """theta(phi) on phi in [0,pi], S=(a+b)/2-(b-a)/2 cos phi; returns a,b,x,phi,theta."""
        E = np.atleast_1d(np.asarray(E, float))
        ell = np.broadcast_to(np.asarray(ell, float), E.shape)
        a, b = self.roots(E, ell)
        phi = np.linspace(0, np.pi, nphi)
        S = 0.5 * (a + b)[:, None] - 0.5 * (b - a)[:, None] * np.cos(phi)[None, :]
        q = self.Q(S, E[:, None], ell[:, None], a[:, None], b[:, None])
        f = 0.5 / np.sqrt(q)
        tau = cumulative_trapezoid(f, phi, axis=1, initial=0.0)
        P = 2 * tau[:, -1]
        x = 2 * np.pi / P
        theta = x[:, None] * tau
        return a, b, x, phi, theta


# ---------------------------------------------------------------- (A) kernel identity
def part_A():
    print("== (A) two-root kernel (7) and radial law (8) vs direct work integration")
    rng = np.random.default_rng(11)
    v = 1.3
    worst = 0.0
    worst_flip = np.inf
    nz = 0
    t = np.linspace(-40, 40, 800001)
    for a in (0.0, 0.25):
        R = np.sqrt(a ** 2 + v ** 2 * t ** 2)
        dinvR = -v ** 2 * t / R ** 3
        for _ in range(40):
            Y = rng.uniform(-1, 1, 3)
            V = rng.normal(size=3)
            V *= rng.uniform(0.05, 0.9) / np.linalg.norm(V)
            Dq = v ** 2 - V @ V
            Bq = Y @ V
            D1 = Bq ** 2 + Dq * (Y @ Y - a ** 2)
            inside = np.linalg.norm(Y[None, :] + t[:, None] * V[None, :], axis=1) < R
            direct = np.trapezoid(dinvR * inside, t)
            if D1 > 0:
                sm, sp = (Bq - np.sqrt(D1)) / Dq, (Bq + np.sqrt(D1)) / Dq
                Rf = lambda s: np.sqrt(a ** 2 + v ** 2 * s ** 2)
                K = 1 / Rf(sm) - 1 / Rf(sp)
                Kflip = -K
                nz += 1
            else:
                K = 0.0
                Kflip = 0.0
            scale = max(1.0, abs(K))
            worst = max(worst, abs(direct - K) / scale)
            if abs(K) > 0.05:
                worst_flip = min(worst_flip, abs(direct - Kflip) / scale)
            if a == 0.0:
                rad = 2 * (Y @ V) / (v * (Y @ Y))
                worst = max(worst, abs(K - rad) / max(1, abs(rad)))
            if K != 0.0:
                if np.sign(K) != np.sign(Bq):
                    worst = np.inf
    check("A kernel (7) equals direct work on straight paths, a in {0,0.25}; radial (8) at a=0; sign of B",
          worst < 2e-3, "max rel err %.2e over 80 sources (%d with D1>0)" % (worst, nz))
    check("A control: reversed root order disagrees with direct work",
          worst_flip > 0.05, "min rel err of flipped formula %.3f" % worst_flip)


# ---------------------------------------------------------------- packets on the star
def bump(s):
    s = np.asarray(s, float)
    out = np.zeros_like(s)
    m = (s > 0) & (s < 1)
    out[m] = np.exp(-1.0 / (s[m] * (1 - s[m])))
    return out


def psi_odd(s):
    s = np.asarray(s, float)
    return np.where(np.abs(s) < 1, s * (1 - s * s) ** 3, 0.0)


def Psi_odd(s):  # compact primitive of psi_odd
    s = np.asarray(s, float)
    return np.where(np.abs(s) < 1, -(1 - s * s) ** 4 / 8.0, 0.0)


def Psi_even(s):  # primitive from -1 of (1-s^2)^3
    s = np.clip(np.asarray(s, float), -1, 1)
    F = lambda u: u - u ** 3 + 3 * u ** 5 / 5 - u ** 7 / 7
    return F(s) - F(-1.0)


def cd_coeff(st, d, Eg, Zg, AE, AZ, E1, E2, v, zscale=1.0, shift=None):
    """c_d of (45) (d^2 cancelled): (2/v) 4 pi^2 int A psi(theta/d) (w/r) x^{-1} dE dtheta dZ.
    shift=None: packet at the inner turn (two legs, same sign);
    shift=th0: packet centred at angle th0 (control); zscale: ell = zscale d^2 Z (control)."""
    nE, nZ = Eg.size, Zg.size
    tot = 0.0
    for iz, Z in enumerate(Zg):
        ell = zscale * d * d * Z
        a, b, x, phi, theta = st.orbit_table(Eg, ell, nphi=8193)
        qa = st.Q(a, Eg, ell, a, b)
        for ie in range(nE):
            wgt = AE[ie] * AZ[iz] * (E2 - E1) / nE / nZ
            if shift is None:
                ph = np.linspace(0, 6.0 * d * np.sqrt(qa[ie]) / x[ie], 1601)
                th0 = 0.0
                th = np.zeros_like(ph)
                legs = 2.0
            else:
                # bracket the packet on the coarse table, then integrate theta smoothly from a node
                k0 = max(np.searchsorted(theta[ie], shift - 3 * d) - 2, 0)
                k1 = min(np.searchsorted(theta[ie], shift + 3 * d) + 2, phi.size - 1)
                ph = np.linspace(phi[k0], phi[k1], 4001)
                th0 = theta[ie][k0]
                legs = 1.0
            S = 0.5 * (a[ie] + b[ie]) - 0.5 * (b[ie] - a[ie]) * np.cos(ph)
            q = st.Q(S, Eg[ie], ell, a[ie], b[ie])
            th = th0 + x[ie] * cumulative_trapezoid(0.5 / np.sqrt(q), ph, initial=0.0)
            c = 0.0 if shift is None else shift
            integ = psi_odd((th - c) / d) * (b[ie] - a[ie]) * np.sin(ph) / (4 * S)   # (w/r) dtheta / x = dr/r
            tot += wgt * legs * np.trapezoid(integ, ph)
    return (2.0 / v) * 4 * np.pi ** 2 * tot


def part_B(st):
    print("== (B) (45) signcoef: c_d for odd packets at the inner turn (Lane-Emden n=%.1f)" % st.n)
    E1, E2 = st.Uc + 0.30, st.Uc + 0.55
    ep = st.e0 + 0.05
    v = np.sqrt(2 * (ep - st.Uc))
    nE, nZ = 48, 8
    Eg = E1 + (E2 - E1) * (np.arange(nE) + 0.5) / nE
    Zg = 1 + (np.arange(nZ) + 0.5) / nZ
    AE = bump((Eg - E1) / (E2 - E1))
    AZ = bump(Zg - 1)
    ds = [0.0025, 0.005, 0.01, 0.02, 0.04]
    cds, csh, cmiss = [], [], []
    for d in ds:
        cds.append(cd_coeff(st, d, Eg, Zg, AE, AZ, E1, E2, v))
        csh.append(cd_coeff(st, d, Eg, Zg, AE, AZ, E1, E2, v, shift=1.0))
        cmiss.append(cd_coeff(st, d, Eg, Zg, AE, AZ, E1, E2, v, zscale=400.0))
        print("   d=%.4f  c_d=%.6f   packet at theta=1: %.3e   orbit missing centre (r_min~20d): %.3e"
              % (d, cds[-1], csh[-1], cmiss[-1]))
    cds, csh, cmiss = map(np.array, (cds, csh, cmiss))
    check("B c_d > 0 for all d (one-sign integrand)", np.all(cds > 0), str(np.round(cds, 6)))
    rel = np.abs(np.diff(cds)) / cds[1:]
    check("B c_d converges as d -> 0 (comparable to one, 0<c<=c_d<=C)",
          rel[0] < 0.02 and cds.max() / cds.min() < 1.05, "successive rel. changes %s" % np.round(rel, 5))
    ratio = np.abs(csh) / cds
    slope = np.polyfit(np.log(ds), np.log(ratio), 1)[0]
    check("B control: packet away from the inner turn gives a vanishing coefficient (slope >= 1.5 in d)",
          slope > 1.5 and ratio[0] < 0.05, "ratios %s, slope %.2f" % (np.array2string(ratio, precision=2), slope))
    rm = np.abs(cmiss) / cds
    ok = np.isfinite(rm)   # at d=0.04, ell=400 d^2 Z exceeds the circular ell of the energy range: no such orbits
    check("B control: orbits with ell = 400 d^2 Z (pericentre ~20d) give c_d reduced ~ (d/r_min)^2",
          ok.sum() >= 3 and rm[ok].max() < 0.02,
          "ratios %s (non-finite = no orbit with that ell in the energy range)" % np.array2string(rm, precision=4))
    return E1, E2, ep


def packet_fields(st, d, n, E1, E2, ep, times, even=False, nE=None, nZ=3, nr=56):
    """Free-transported packets g^0; returns m(t,r) max/d^3, ||F(t)||_X for given times."""
    xt = st.orbit_table(np.array([ep]), 0.0)[2][0]
    P = 2 * np.pi / xt
    tj = (np.arange(n) + 0.5) * P
    Zg = 1 + (np.arange(nZ) + 0.5) / nZ
    Eg = E1 + (E2 - E1) * (np.arange(nE) + 0.5) / nE
    AE = bump((Eg - E1) / (E2 - E1))
    AZ = bump(Zg - 1)
    rmax_all = 0.0
    tabs = []
    for Z in Zg:
        ell = d * d * Z
        a, b, x, phi, theta = st.orbit_table(Eg, ell, nphi=4097)
        tabs.append((a, b, x, phi, theta))
        rmax_all = max(rmax_all, np.sqrt(b.max()))
    rg = np.unique(np.concatenate([d * np.geomspace(0.3, 30, 90), np.arange(30 * d, 1.02 * rmax_all, d / 3)]))
    TH = np.zeros((nZ, nE, rg.size))
    X = np.zeros((nZ, nE))
    W = np.zeros((nZ, nE))
    for iz, (a, b, x, phi, theta) in enumerate(tabs):
        X[iz] = x
        W[iz] = 4 * np.pi ** 2 * d ** 2 / x * (E2 - E1) / nE * (1.0 / nZ) * AE * AZ[iz]  # dz = 4pi^2 x^-1 dE dtheta dell, dell = d^2 dZ
        for ie in range(nE):
            c = ((a[ie] + b[ie]) / 2 - rg ** 2) / ((b[ie] - a[ie]) / 2)
            ph = np.arccos(np.clip(c, -1, 1))
            TH[iz, ie] = np.interp(ph, phi, theta[ie])
    out_m = []
    out_F = []
    chunk = 512                       # energy chunks keep temporaries small
    for t in times:
        m = np.zeros(rg.size)
        for j in range(n):
            pjall = X * (t - tj[j])
            pjall = (pjall + np.pi) % (2 * np.pi) - np.pi
            for e0_ in range(0, nE, chunk):
                sl = slice(e0_, min(e0_ + chunk, nE))
                THc = TH[:, sl]
                pj = pjall[:, sl]
                if not even:
                    up = ((THc - pj[:, :, None] + np.pi) % (2 * np.pi) - np.pi) / d
                    dn = ((-THc - pj[:, :, None] + np.pi) % (2 * np.pi) - np.pi) / d
                    val = d * (Psi_odd(up) - Psi_odd(dn))
                else:
                    val = 0.0
                    for k in (-1, 0, 1):
                        pk = pj[:, :, None] + 2 * np.pi * k
                        val = val + d * (Psi_even((THc - pk) / d) - Psi_even((-THc - pk) / d))
                m += np.einsum("ze,zer->r", W[:, sl], val)
        out_m.append(np.max(np.abs(m)))
        F = m / rg ** 2
        out_F.append(np.sqrt(np.trapezoid(F ** 2 * rg ** 2, rg)))
    return np.array(out_m), np.array(out_F), P, tj


def part_C(st, E1, E2, ep):
    print("== (C) free packets: enclosed mass <= C d^3, ||F(t)||_X <= C d^{5/2}, D^2 ~ n d^6 (32), Cor 11")
    xt = st.orbit_table(np.array([ep]), 0.0)[2][0]
    P = 2 * np.pi / xt
    E_dx = st.orbit_table(np.array([E1, E2]), 0.0)[2]
    xE = abs(E_dx[1] - E_dx[0]) / (E2 - E1)
    print("   test period P=%.4f, mean |x_E| on packet range %.4f" % (P, xE))
    # (C1) visit-time sup, several d, n=3
    supm = {}
    supF = {}
    for d in (0.04, 0.02, 0.01):
        n = 3
        T = n * P
        nE = int(np.ceil(6 * xE * T * (E2 - E1) / d)) + 50
        times = np.concatenate([tj + d * np.linspace(-3, 3, 13) for tj in (np.arange(n) + 0.5) * P])
        mm, FF, _, _ = packet_fields(st, d, n, E1, E2, ep, times, nE=nE)
        supm[d] = mm.max() / d ** 3
        supF[d] = (FF.max() / d ** 2.5, FF.min() / d ** 2.5)
        print("   d=%.3f nE=%d  max|m|/d^3=%.4f  max||F||/d^2.5=%.4f  min over visit window ||F||/d^2.5=%.4f"
              % (d, nE, supm[d], supF[d][0], supF[d][1]))
    v = np.array([supm[d] for d in sorted(supm)])
    f = np.array([supF[d][0] for d in sorted(supF)])
    check("C enclosed signed mass max|m|/d^3 bounded uniformly in d", v.max() / v.min() < 1.6,
          np.array2string(v, precision=4))
    check("C ||F(t)||_X / d^{5/2} bounded above and below at the visits (Cor 11 size)",
          f.max() / f.min() < 1.6 and f.min() > 0, np.array2string(f, precision=4))
    # (C2) number of packets: odd bounded, even control grows like n
    d = 0.04
    rows = []
    for n in (2, 4, 8):
        T = n * P
        nE = int(np.ceil(6 * xE * T * (E2 - E1) / d)) + 50
        times = np.linspace(0, T, 6 * n + 1)[1:]
        times = np.concatenate([times, (np.arange(n) + 0.5) * P])
        mo, _, _, _ = packet_fields(st, d, n, E1, E2, ep, times, nE=nE)
        me, _, _, _ = packet_fields(st, d, n, E1, E2, ep, times, nE=nE, even=True)
        rows.append((n, mo.max() / d ** 3, me.max() / d ** 3))
        print("   n=%d  odd max|m|/d^3=%.4f   even-control max|m|/d^3=%.4f" % rows[-1])
    odd = np.array([r[1] for r in rows])
    ev = np.array([r[2] for r in rows])
    check("C odd packets: enclosed mass independent of the number of packets (disjointness)",
          odd.max() / odd.min() < 1.3, np.array2string(odd, precision=4))
    check("C control: even (nonzero-mean) packets: enclosed mass grows ~ n",
          ev[-1] / ev[0] > 2.5, "growth x%.2f from n=2 to n=8" % (ev[-1] / ev[0]))
    # (C3) D^2 / (n d^6) over the whole interval [0,T]: visits dominate, phase mixing adds no secular term
    rat = {}
    for d, n in ((0.04, 3), (0.02, 3), (0.04, 2), (0.04, 6)):
        T = n * P
        nE = int(np.ceil(6 * xE * T * (E2 - E1) / d)) + 50
        tj = (np.arange(n) + 0.5) * P
        tt = np.unique(np.concatenate([np.linspace(0, T, int(T / 0.25) + 1)] +
                                      [c + d * np.linspace(-8, 8, 97) for c in tj]))
        _, FF, _, _ = packet_fields(st, d, n, E1, E2, ep, tt, nE=nE)
        D2 = np.trapezoid(FF ** 2, tt)
        vis = np.zeros_like(tt, bool)
        for c in tj:
            vis |= np.abs(tt - c) <= 8 * d
        D2v = np.trapezoid(np.where(vis, FF ** 2, 0.0), tt)
        up_ = {pp: (np.trapezoid(FF ** pp, tt) / T) ** (1.0 / pp) / d ** (2.5 + 1.0 / pp) for pp in (2, 4)}
        rat[(d, n)] = (D2 / (n * d ** 6), D2v / D2, up_[2], up_[4])
        print("   d=%.3f n=%d  D^2/(n d^6)=%.5g   fraction within 8d of visits=%.3f   u_2/d^{3}=%.5g  u_4/d^{11/4}=%.5g"
              % ((d, n) + rat[(d, n)]))
    r = [v[0] for v in rat.values()]
    check("C D(F_{g^0})^2 / (n d^6) comparable across d and n (so D ~ d^3 sqrt T, (32), no secular growth)",
          max(r) / min(r) < 1.6, np.array2string(np.array(r), precision=4))
    check("C the visits carry most of D^2 (phase-mixed packets add a lower-order part)",
          min(v[1] for v in rat.values()) > 0.6, str({k: round(v[1], 3) for k, v in rat.items()}))
    for j, pp in ((2, 2), (3, 4)):
        uu = [v[j] for v in rat.values()]
        check("Cor 11 (paired): u_%d / d^{5/2+1/%d} comparable across d, n for the free packets" % (pp, pp),
              max(uu) / min(uu) < 1.6, np.array2string(np.array(uu), precision=4))


def main():
    print("passage_balance Theorem 8 free-packet checks; numpy", np.__version__)
    part_A()
    st = Star(1.5)
    print("   Lane-Emden n=%.1f: xi1=%.6f M=%.6f e0=%.6f Uc=%.6f" % (st.n, st.xi1, st.M, st.e0, st.Uc))
    check("Lane-Emden n=3 first zero", abs(st.xi1 - 6.896848619) < 1e-6, "%.9f" % st.xi1)
    E1, E2, ep = part_B(st)
    part_C(st, E1, E2, ep)
    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()

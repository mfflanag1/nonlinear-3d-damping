#!/usr/bin/env python3
"""Independent exponent bookkeeping for return_correlation (auditor's own code).

Exact rational arithmetic in monomials d^a L^b (d -> 0, L = log(1/d^2) -> oo).
Every check states the claim, recomputes it, and most carry a failing control
showing that the check can fail when an ingredient is changed.
Also a small numeric part: the two-arc common area used in Lemma 3 / Theorem 9,
and the min-sum lemma of Appendix A.
"""
import sys
import itertools
from fractions import Fraction as F

import numpy as np

NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    if ok:
        NP += 1
        print("PASS", name, "::", info)
    else:
        NF += 1
        print("FAIL", name, "::", info)


def control(name, failed, info=""):
    """A control must FAIL the corresponding claim; record PASS if it does."""
    check("control: " + name + " (claim must break)", failed, info)


class M:
    """monomial d^a L^b"""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __mul__(self, o):
        o = o if isinstance(o, M) else M(0, 0)
        return M(self.a + o.a, self.b + o.b)

    __rmul__ = __mul__

    def __truediv__(self, o):
        return M(self.a - o.a, self.b - o.b)

    def __pow__(self, e):
        return M(self.a * F(e), self.b * F(e))

    def __add__(self, o):       # x + y ~ the dominant monomial as d -> 0 (valid for <~ bookkeeping)
        if self.a != o.a:
            return self if self.a < o.a else o
        return self if self.b >= o.b else o

    def __repr__(self):
        return "d^(%s) L^(%s)" % (self.a, self.b)

    def small(self):            # -> 0 as d -> 0
        return self.a > 0 or (self.a == 0 and self.b < 0)

    def logbounded(self):       # <= C L^C
        return self.a >= 0

    def powersmall(self):       # <= d^eps
        return self.a > 0


def le(x, y):          # x <~ y up to logs
    return (x / y).logbounded()


def ll(x, y):          # x << y
    return (x / y).small()


d = M(1)
L = M(0, 1)
one = M(0)
N = d ** -2


def Qof(q):            # Q = d^{-q}
    return M(-q)


def main():
    print("return_correlation exponent bookkeeping (auditor)")
    q = F(3)           # budget power D_I <= d^2 L^q (any fixed q)
    DI = d ** 2 * L ** q
    qs = [F(0), F(1, 50), F(1, 10), F(1, 5)]   # Q = d^{-qq}, endpoints of the ranges

    # ---------------- Lemma 6 (loc) grid sum and (max), (direct), (lin)
    v = d ** -1
    S = d ** F(-1, 2) * ((N / v) ** F(1, 2) * DI + v ** F(1, 2) * d ** -2 * DI ** 2)
    check("Lemma 6: grid sum of (path) right sides with v=1/d is <~ d", le(S, d) and le(d, S), repr(S))
    for qq in qs:
        Q = Qof(qq)
        P = Q / d
        mx = S * P ** 2 / (N * P)
        dr = d ** F(-1, 2) * (P ** 2 / (N * P)) * N ** F(1, 2) * DI
        ok = le(mx, d ** 2 * Q) and le(dr, d ** F(3, 2) * Q)
        check("Lemma 6 (max) <~ d^2 Q and (direct) <~ d^{3/2} Q at Q=d^-%s" % qq, ok, "%r | %r" % (mx, dr))
    Qt = Qof(F(1, 5))
    lin = [d ** F(8, 15) * Qt, d ** F(8, 15) * Qt ** 2, d ** F(1, 2) * Qt]
    check("Lemma 6 (lin): d^{8/15}(Q+Q^2)+d^{1/2}Q <~ d^{2/15} at the top Q=d^{-1/5}",
          all(le(x, d ** F(2, 15)) for x in lin), str(lin))
    control("(lin) at Q=d^{-1/4} (outside the range)", not le(d ** F(8, 15) * Qof(F(1, 4)) ** 2, d ** F(2, 15)))

    # ---------------- Theorem 8 grid costs (costgrid) and their uses
    for u, lab in ((d ** -1, "1/d"), (d ** -1 * L ** -5, "L^-J1/d")):
        g2 = N * d ** 6 * L ** (2 * q)          # sum_J g_J^2 <~ D_I^2 + N d^40
        sumE = d ** F(-1, 2) * ((N / u) ** F(1, 2) * g2 ** F(1, 2) + u ** F(1, 2) * d ** -2 * g2)
        avg = (u / N) * sumE
        target = d ** 2 * ((u * d) ** F(1, 2))
        intR = u * sumE / (d ** 2 * (u * d) ** F(1, 2))
        check("Thm 8 (costgrid) with u=%s: (u/N) sum e_J <~ d^2 sqrt(ud) and int R_u <~ N" % lab,
              le(avg, target) and le(intR, N), "%r ; %r" % (avg, intR))
    for qq in qs[1:]:
        Q = Qof(qq)
        P = Q / d
        u = d ** -1
        sE = (P / u) * d ** 2 * (u * d) ** F(1, 2)
        check("Thm 8 retained start: sum of e_J over [v,v+P] <~ d^2 Q at Q=d^-%s" % qq, le(sE, d ** 2 * Q), repr(sE))
    u = d ** -1 * L ** -8
    bd = (u / (d ** -1 * L ** 3)) * ((d ** -1 * L ** 3) / u) * d ** 2 * (u * d) ** F(1, 2)
    check("Thm 8 backward-difference cost with u=L^-J1/d is d^2 L^{-J1/2}", bd.a == 2 and bd.b == -4, repr(bd))

    # ---------------- Lemma 3 (sliding): failure volumes and the cost series
    for vv in (F(0), F(1, 2), F(1)):
        vl = d ** -vv      # descendant length v = d^-vv (1 <= v <= 1/d)
        gJ = vl ** F(1, 2) * d ** 3 * L ** q
        MJ = vl * d ** F(-3, 2) * gJ
        MJ2 = vl * d ** F(-3, 2) * gJ * (vl ** F(1, 2) * gJ / d ** 2)
        lhs1 = (vl / N) * (N / vl) * MJ
        lhs2 = (vl / N) * (N / vl) * MJ2
        ok = le(lhs1, (vl * d) ** F(3, 2)) and le(lhs2, (vl * d) ** F(5, 2))
        cost = d * (N / vl) * (vl * d * (MJ + MJ2)) ** F(1, 2)
        ok2 = le(cost, (vl * d) ** F(1, 4))
        check("Lemma 3: (v/N) sum M_J <~ (vd)^{3/2}+(vd)^{5/2} and parent cost <~ (vd)^{1/4} at v=d^-%s" % vv,
              ok and ok2, "%r %r | cost %r" % (lhs1, lhs2, cost))
    lam = L ** -4
    for D in (17, 16):
        top = (d ** -1 * L ** -D * d) ** F(1, 4)
        if D == 17:
            check("Lemma 3: top-level cost (pd)^{1/4}=L^{-D/4} is o(lambda)=o(L^-4) for D=17", ll(top, lam), repr(top))
        else:
            control("Lemma 3 with D=16: (pd)^{1/4} is not o(L^-4)", not ll(top, lam), repr(top))
    p = d ** -1 * L ** -20
    check("Lemma 3: end loss (p+1)d^2 = o(lambda)", ll(p * d ** 2, lam), repr(p * d ** 2))
    B2 = ((p * d) ** F(1, 2)) / (p * d)
    check("Lemma 3 note: ||B_s^0||_2 ~ (pd)^{-1/2} = L^{D/2}: a fixed log power, absorbed in the convention",
          B2.a == 0 and B2.b == 10, repr(B2))
    B1 = (p * d * L ** 2) / (p * d)
    check("Lemma 3: ||B_s^0||_1 <~ 1 (p arcs of volume d L^C, divided by pd)", B1.a == 0, repr(B1))

    # ---------------- Lemma 4 (clip): arc smoothing and derivative costs
    J = 7
    delta = d * L ** J
    sm = d / delta
    check("Lemma 4: angular smoothing of zero-mean arcs costs d/delta = L^-J", sm.a == 0 and sm.b == -J, repr(sm))
    dx = d ** 2 * (p * p) / (p * d)      # d^2 * sum_i ||d_x A_i o Psi||_1 /(pd), each ||d_x A_i||_1 ~ p
    dth = d * (p * one) / (p * d)
    check("Lemma 4: d^2||d_x B||_1 ~ dp = L^-D and d||d_theta B||_1 ~ 1", le(dx, one) and le(dth, one) and le(one, dth),
          "%r, %r" % (dx, dth))

    # ---------------- Theorem 9 (trains): budget, counts and the band placement
    A0 = 12
    levels = []
    for jlev in range(0, 4):
        Rj = d ** -1 * L ** A0           # times 2^jlev: constant factors are invisible to monomials
        Q0 = Rj * L ** -4 * d
        pulses = (N / Rj) * (d ** -1)                      # tau/d pulses per train dominate
        D2 = pulses * d ** 6 / Q0 ** 2
        levels.append(D2)
    check("Thm 9: per-scale D_I^2 = d^4 L^{8-3A0} (geometric in 2^-3j)",
          all(x.a == 4 and x.b == 8 - 3 * A0 for x in levels), repr(levels[0]))
    for A0t in (8, 7):
        DI9 = (d ** 4 * L ** (8 - 3 * A0t)) ** F(1, 2)
        ok = le(DI9, d ** 2 * L ** -A0t) and (DI9 / (d ** 2 * L ** -A0t)).b <= 0
        if A0t == 8:
            check("Thm 9 (small): D_I <= C d^2 L^{-A0} iff A0 >= 8 (here A0=8)", ok, repr(DI9))
        else:
            control("Thm 9 (small) with A0=7", not ok, repr(DI9))
    # band placement: dj = -k'(t-s)/(u_i-s) with s in u*+[-.38,-.32]p0, t in u*+[.32,.38]p0, u_i=u*+o(p0)
    r_lo = F(64, 100) / F(38, 100)
    r_hi = F(76, 100) / F(32, 100)
    mdj = (r_lo * 1, r_hi * 2)          # -dj/kappa range for k' in [kappa, 2 kappa]
    band = ((r_lo - 1) * 1, (r_hi - 1) * 2)
    check("Thm 9 (jselect): -dj in [1.68,4.75]kappa and |dj+k'| in [0.68,2.75]kappa (both ~ kappa)",
          mdj[0] > 1 and band[0] > F(1, 2), "-dj/k in [%.3f,%.3f], |dj+k'|/k in [%.3f,%.3f]"
          % (float(mdj[0]), float(mdj[1]), float(band[0]), float(band[1])))
    # control: pulse at the late end (u_i near t): ratio -> 1, |dj+k'| -> 0
    for frac in (F(1, 10), F(1, 100)):
        ui_s = F(64, 100) * (1 - frac)
        ratio = F(64, 100) / ui_s
        control("Thm 9 placement: pulse at fraction %s before t gives |dj+k'|/k'=%.3f -> 0" % (frac, float(ratio - 1)),
                ratio - 1 < F(1, 5), "%.4f" % float(ratio - 1))
    # (sign): m (c/(d Q0)) d^2 with m = tau/(d Q0) gives tau/Q0^2; error m d = tau/Q0
    for Q0e in (F(1, 10), F(1, 5)):
        Q0 = M(-Q0e)
        m1 = (d * Q0) ** -1
        energy = m1 * (d * Q0) ** -1 * d ** 2
        err = m1 * d
        check("Thm 9 (sign): Bessel energy = tau/Q0^2 and (other) error = tau/Q0 at Q0=d^-%s" % Q0e,
              energy.a == 2 * Q0e and err.a == Q0e, "%r %r" % (energy, err))
    # [S] >= (p0/P)^2/Q0^2 = 1/Q^2, M >= (p0/P)^2 >= L^-8/1024
    Pm = d ** -1 * L ** A0
    p0 = Pm * L ** -4
    S9 = (p0 / Pm) ** 2 / (p0 * d) ** 2          # (p0/P)^2 / Q0^2 with Q0 = p0 d
    rat = S9 / (Pm * d) ** -2
    check("Thm 9: [S]_{v,P} >= (p0/P)^2/Q0^2 = Q^-2 exactly (Q = P d)", rat.a == 0 and rat.b == 0, repr(S9))
    Mlow = (p0 / Pm) ** 2
    check("Thm 9: M_{v,P,z} >= (p0/P)^2 ~ L^-8", Mlow.a == 0 and Mlow.b == -8, repr(Mlow))
    Mexp = 5
    for A0t, expect in ((Mexp + 5, True), (Mexp + 4, False)):
        Q0 = L ** (A0t - 4)
        sep = Q0 * d * L ** -Mexp        # (u_i - s) H ~ d Q0 L^-M
        ok = ll(d, sep)
        if expect:
            check("Thm 9 shifted arcs disjoint: (u_i-s)H ~ d Q0 L^-M = d L^{A0-4-M} >> d iff A0 > M+4 (A0=M+5)",
                  ok, repr(sep))
        else:
            control("Thm 9 shifted arcs at the threshold A0 = M+4", not ok, repr(sep))

    # ---------------- Theorem 10 (gaps), (trace)
    for qq in (F(0), F(1, 10), F(1, 5)):
        Q = Qof(qq) * L ** A0
        P = Q / d
        m0 = L + P * d * L ** -A0              # pulses met in a window of length P (dominant term kept)
        G = m0 / (P * d)                       # residence 1/d per mode over the length P
        check("Thm 10 (gaps) for pulses: ||G|| <~ L^{1-A0} at Q=L^A0 d^-%s" % qq, le(G, L ** (1 - A0)) and G.a >= 0,
              repr(G))
    Lval = np.array([20.0, 60.0, 200.0])
    tr = np.exp(1.5 * Lval / np.ceil(Lval))
    check("Thm 10 (trace): (d^-3)^{1/ceil(L)} = e^{3L/(2 ceil L)} <= e^{3/2}", np.all(tr <= np.exp(1.5) + 1e-12), str(tr))

    # ---------------- Theorem 11 (rank): pair count, modulation errors, band fit, free bound, n-th power
    T = 9
    Dp = 6
    for qq in qs[1:] + [F(0)]:
        Q = Qof(qq) * (L ** 30 if qq == 0 else one)
        gm = L ** -T / (d ** 2 * Q)
        jm = L ** -T / (d * Q ** 2)
        cnt = gm * jm
        ok = cnt.a == -3 + 3 * qq * 1 if qq else True
        ok = ok and (gm.a < 0) and (jm.a < 0)
        e1 = gm * d ** 2 * Q
        e2 = jm * d * Q ** 2
        shift = jm * (Q / d)
        okb = le(shift, L ** Dp / d ** 2) and ll(jm * d, L ** -Dp)
        check("Thm 11 at Q=d^-%s: #pairs ~ L^-2T d^-3 Q^-3 (both sides -> oo), phase errors L^-T, shifts fit Pi_D" % qq,
              ok and e1.a == 0 and e1.b == -T and e2.a == 0 and e2.b == -T and okb, "count %r" % cnt)
    control("Thm 11 low angular edge with T < D: d|j| reaches L^-T >> L^-D", not ll(L ** -3, L ** -Dp))
    for n in (5, 4, 3):
        Qx = Qof(F(1, 5))
        val = d ** 3 * Qx ** 3 * d ** -3 * Qx ** -(n - 1)
        if n == 5:
            check("Thm 11 free: d^3 Q^3 tr G^5 <~ d^3Q^3 d^-3 Q^-4 = Q^-1 (power small)", val.powersmall(), repr(val))
        else:
            control("Thm 11 free bound with power n=%d is not power small" % n, not val.powersmall(), repr(val))
    pul = (L ** A0) ** 3 * (L ** (1 - A0)) ** 4
    check("Thm 11 pulses at P=d^-1 L^A0: Q^3 ||G||^4 = L^{4-A0} (below any fixed L^-6C6 for A0 large)",
          pul.a == 0 and pul.b == 4 - A0, repr(pul))

    # ---------------- Theorem 13: selection exponent, gap removal, repetitions, window
    def sel_ok(beta, lo):
        # last dyadic Q ~ d^-1/5: Q^beta Q^-3 ; small Q < d^-lo: Q^beta * 1
        top = (F(1, 5)) * (beta - 3)
        low = lo * beta
        return top > low
    def gap_exp(beta, a):
        return -a + F(a + 1) * beta / 5      # eta * Z(eta P/m)^{1/5} relative to Z(P)^{1/5}
    def rep_exp(beta, r):
        return -r + F(r, 4) * beta           # m^-r (m^beta)^{r/4}
    beta = F(7, 2)
    check("Thm 13 selection: Q^{7/2}Z at the top beats Q<d^{-1/50} (1/10 > 7/100)", sel_ok(beta, F(1, 50)),
          "%s vs %s" % (F(1, 5) * (beta - 3), F(1, 50) * beta))
    check("Thm 13 gap removal: eta=m^-4, b=m^5 gives m^{-1/2}", gap_exp(beta, 4) == F(-1, 2), str(gap_exp(beta, 4)))
    check("Thm 13 repetitions: m^-r (m^{7/2})^{r/4} = m^{-r/8}, r=1..4",
          all(rep_exp(beta, r) == F(-r, 8) for r in range(1, 5)), str([rep_exp(beta, r) for r in range(1, 5)]))
    control("Thm 13 with beta=3: selection cannot leave small Q", not sel_ok(F(3), F(1, 50)))
    control("Thm 13 with beta=4: repetition costs m^0", not all(rep_exp(F(4), r) < 0 for r in range(1, 5)))
    control("Thm 13 with gap fraction m^-2: cost m^{+1/10}", gap_exp(beta, 2) >= 0, str(gap_exp(beta, 2)))
    control("Thm 13 window lower end d^{-1/30}: 1/10 < 7/60", not sel_ok(beta, F(1, 30)))
    # admissible beta interval: 10/3 < beta < 4
    adm = [b for b in (F(3), F(10, 3), F(7, 2), F(15, 4), F(4)) if sel_ok(b, F(1, 50)) and
           all(rep_exp(b, r) < 0 for r in range(1, 5))]
    check("Thm 13: exponents beta with both selection (lower end d^-1/50) and repetition control lie in (10/3,4)",
          F(7, 2) in adm and F(10, 3) not in adm and F(4) not in adm, str(adm))
    check("Thm 13 separation: retained parts of adjacent m-intervals are P m^-4 / m = P/m^5 apart",
          F(1, 8) * F(1, 8 ** 4) == F(1, 8 ** 5), "m=8")
    for qq in (F(1, 50), F(1, 5)):
        Q = Qof(qq)
        fr = Q ** 3 * (Q ** -1) ** 4
        check("Thm 13 free: Q^3 (m/Q)^4 = m^4/Q power small at Q=d^-%s" % qq, fr.powersmall(), repr(fr))

    # ---------------- Lemma 12: Moebius constants and Hoelder exponents
    def setparts(s):
        if not s:
            yield []
            return
        first, rest = s[0], s[1:]
        for p in setparts(rest):
            for i in range(len(p)):
                yield p[:i] + [[first] + p[i]] + p[i + 1:]
            yield [[first]] + p
    parts = list(setparts(list(range(5))))
    Cr = {r: 0 for r in range(0, 5)}
    for p in parts:
        mu = 1
        for blk in p:
            k = len(blk)
            mu *= (-1) ** (k - 1) * np.prod(range(1, k)) if k > 1 else 1
        Cr[5 - len(p)] += abs(int(mu))
    check("Lemma 12: Bell(5)=52 set partitions; sum |mu| by r = {1:10,2:35,3:50,4:24}",
          len(parts) == 52 and Cr == {0: 1, 1: 10, 2: 35, 3: 50, 4: 24}, str(Cr))
    okh = True
    info = []
    for types in ([2, 1, 1, 1], [2, 2, 1], [3, 1, 1], [3, 2], [4, 1], [5]):
        r = 5 - len(types)
        holder = sum(F(j, 5) for j in types)
        zp = sum(F(j - 1, 4) for j in types)
        z = sum(F(5 - j, 20) for j in types)
        okh &= holder == 1 and zp == F(r, 4) and z == 1 - F(r, 4)
        info.append("%s:r=%d Z'^%s Z^%s" % (types, r, zp, z))
    check("Lemma 12: each multiplicity type bounded by prod ||M_j||_{5/j} gives Z'^{r/4} Z^{1-r/4}", okh, "; ".join(info))
    okm = all(F(5 * (j - 1), 4 * j) + F(5 - j, 4 * j) == 1 for j in range(1, 6))
    check("Lemma 12 (mixed): Hoelder exponents a=5(j-1)/(4j), b/5=(5-j)/(4j) sum to one", okm)

    # ---------------- Appendix A exponent arithmetic
    rng = np.random.default_rng(7)
    worst = 0.0
    for _ in range(20000):
        dd = 10 ** rng.uniform(-6, -1)
        h = 10 ** rng.uniform(0, np.log10(1 / dd))
        g = 10 ** rng.uniform(np.log10(dd ** 20 * np.sqrt(h)), np.log10(dd ** 2))
        k1 = 2.0 ** rng.integers(0, 60)
        A = 10 ** rng.uniform(0, 6)
        # long parents: U sqrt(k1 s0) with U = d^-1 k1^-1/2 g, s0 = A w0 d^-1/2 g; summed levels
        w0s = h / 2.0 ** np.arange(0, 80)
        w0s = w0s[w0s >= 1]
        longsum = sum(np.sqrt(A) * np.sqrt(w) * dd ** -1.25 * (h / w) ** 0.25 * g ** 1.5 for w in w0s)
        w0s2 = 2.0 ** -np.arange(1, 200)
        a = dd ** -1 * k1 ** -0.5 * np.sqrt(h) * g
        b = dd ** -2 * k1 ** 0.5 * g ** 2
        shortsum = sum(min(a / np.sqrt(w), b * np.sqrt(w)) for w in w0s2)
        rest = np.sqrt(A) * h ** 0.25 * dd ** -1.5 * g ** 1.5
        worst = max(worst, (longsum + shortsum) / rest)
    cgeo = 1 / (1 - 2 ** -0.25) + 2 / (1 - 2 ** -0.5)   # analytic: long (hd)^{1/4}/(1-2^-1/4) + short min-sum
    check("App A: long-parent levels + short-parent geometric sum <= C sqrt(A*) h^{1/4} d^{-3/2} g^{3/2} (rest), "
          "C = %.2f the explicit geometric constant" % cgeo,
          worst <= cgeo, "max ratio %.3f over 20000 random (d,h,g,k1,A*) with h d <= 1" % worst)
    # control: without the hd <= 1 restriction the long-parent sum is not bounded by (rest)
    dd, h, g, A = 1e-3, 1e6, 1e-6, 1.0
    w0s = h / 2.0 ** np.arange(0, 80)
    w0s = w0s[w0s >= 1]
    longsum = sum(np.sqrt(A) * np.sqrt(w) * dd ** -1.25 * (h / w) ** 0.25 * g ** 1.5 for w in w0s)
    rest = np.sqrt(A) * h ** 0.25 * dd ** -1.5 * g ** 1.5
    control("App A (rest) when h d = 1000 > 1", longsum / rest > 3, "ratio %.2f" % (longsum / rest))
    # bootstrap A* <= C(1 + sqrt(A* X)) => A* <= C'(1+X); final remainder <= target
    worst = 0.0
    for _ in range(20000):
        X = 10 ** rng.uniform(-8, 8)
        C = 10 ** rng.uniform(0, 2)
        s = C * np.sqrt(X) / 2 + np.sqrt(C ** 2 * X / 4 + C)   # largest sqrt(A*) solving A = C(1+sqrt(A X))
        Amax = s ** 2
        worst = max(worst, Amax / (C ** 2 * (1 + X)))
    check("App A bootstrap: A* <= C(1+sqrt(A* X)) implies A* <= 4C^2(1+X)", worst <= 4 + 1e-9, "max %.3f" % worst)
    worst = 0.0
    for _ in range(20000):
        dd = 10 ** rng.uniform(-6, -1)
        u = 10 ** rng.uniform(0, np.log10(1 / dd))
        g = 10 ** rng.uniform(np.log10(dd ** 20 * np.sqrt(u)), np.log10(dd ** 2))
        X = np.sqrt(u) * g / dd ** 2
        rem = dd ** -1.5 * u ** 0.25 * g ** 1.5 * np.sqrt(1 + X)
        tgt = dd ** -0.5 * g * (1 + X)
        worst = max(worst, rem / tgt)
    check("App A final: d^{-3/2}u^{1/4}g^{3/2} sqrt(A*) <~ d^{-1/2} g (1 + sqrt(u) g/d^2)", worst <= 1.0 + 1e-9,
          "max ratio %.3f" % worst)
    # TT* sums over dyadic h
    hs = 2.0 ** -np.arange(0, 200)
    s0 = np.sum(hs ** 0.75)
    s1 = np.sum(hs ** 0.25)
    check("App A (two): sums over dyadic h of h^{3/4} (size) and h^{1/4} (derivative) converge",
          s0 < 5 and s1 < 7, "%.3f %.3f" % (s0, s1))
    control("App A (two) derivative without the h^{1/2} margin (A_h=|j|h^{-3/4}) diverges",
            np.sum(hs[:60] ** 0.0) > 50)

    # ---------------- numeric: two free arcs at times separated by tau share area <~ d^2
    def area(dd, tau, x1=0.8, x2=2.2, nx=400001):
        x = np.linspace(x1, x2, nx)
        ph = np.mod(tau * x + np.pi, 2 * np.pi) - np.pi
        ov = np.clip(2 * dd - np.abs(ph), 0, None)
        return np.trapezoid(ov, x)
    worst = 0.0
    for dd in (0.02, 0.01, 0.005):
        for tau in np.concatenate([np.linspace(1, 20, 191), np.geomspace(20, 2000, 60)]):
            worst = max(worst, area(dd, tau) / dd ** 2)
    check("Lemma 3/Thm 9: two arcs of width 2d at separation tau>=1 have common (x,theta) area <= C d^2",
          worst < 10, "max area/d^2 = %.3f" % worst)
    a_small = area(0.01, 0.002) / 0.01 ** 2
    control("two arcs at separation tau=d/5 (not >= 1): area/d^2 ~ 1/d", a_small > 50, "%.1f" % a_small)

    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()

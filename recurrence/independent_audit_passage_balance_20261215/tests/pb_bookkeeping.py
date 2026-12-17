"""Exact exponent bookkeeping for passage_balance (independent re-derivation).

Monomials d^a L^b (Lambda ~ L for Theorem 8), with N = d^{-2}.  Each claim is
re-derived from the displayed ingredients and compared with the printed result.
Controls: deliberately wrong inputs must fail the same check.
Run:  python3 -B -I pb_bookkeeping.py
"""
import sys
from fractions import Fraction as Fr
import math

NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    NP += bool(ok)
    NF += (not ok)
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))


class M:
    """monomial c * d^a * L^b (c only tracked as sign-free bookkeeping)."""

    def __init__(self, a=0, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __mul__(self, o):
        return M(self.a + o.a, self.b + o.b)

    def __truediv__(self, o):
        return M(self.a - o.a, self.b - o.b)

    def __pow__(self, k):
        return M(self.a * Fr(k), self.b * Fr(k))

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def small(self):
        """-> 0 as d -> 0 with L = log(1/d): d-exponent > 0, or = 0 and L-exponent < 0."""
        return self.a > 0 or (self.a == 0 and self.b < 0)

    def __repr__(self):
        return "d^%s L^%s" % (self.a, self.b)


d = M(1, 0)
L = M(0, 1)
one = M()
N = d ** -2

# ------------------------------------------------------------------ Theorem 8
print("== Theorem 8 (example): durations and error budgets with T = d^{-1/2} L^{-6}")
T = d ** Fr(-1, 2) * L ** -6
D0 = d ** 3 * T ** Fr(1, 2)
check("dT^2 = L^{-12} -> 0", d * T ** 2 == L ** -12 and (d * T ** 2).small())
# Lemma 9 step:  D(b_p)^2 <= C L^4 d T^2 eps D0 D(b), D(b) <= K0 eps D0  -> ratio to (eps D0)^2
r = L ** 4 * d * T ** 2
check("energy step: D(b_p)^2/(eps D0)^2 <= C L^4 dT^2 = L^{-8} -> 0", r == L ** -8 and r.small(), repr(r))
# (38) gd: claimed Lambda^4 d D(b); my derivation gives Lambda d D(b) -- both used against eps D0 with
# the extra factor T sqrt(d T)?  The use is D(F_{b}-part) <= C L^4 d T^2 ... check the final o(1):
r38 = L ** 4 * d * T ** 2
check("(38) with printed L^4 still closes: L^4 dT^2 -> 0", r38.small(), repr(r38))
# path comparison: C T R T^2 d^2 L^{2/3} with R = d L^2 must be o(T d^2)
R = d * L ** 2
pc = (T * R * T ** 2 * d ** 2 * L ** Fr(2, 3)) / (T * d ** 2)
check("path comparison error / (T d^2) = R T^2 L^{2/3} -> 0", pc.small(), repr(pc))
check("exterior cost T d^2 L^{-1/2} = o(T d^2)", (L ** Fr(-1, 2)).small())
# control: the bound must fail at the borderline T = d^{-1/2} L^{+1}
Tbad = d ** Fr(-1, 2) * L
check("control: T = d^{-1/2} L kills the energy step (L^4 d T^2 not small)", not (L ** 4 * d * Tbad ** 2).small())
# sup ||b_p||_X <= C L^2 sqrt(dT) eps D0 = o(eps d^{5/2})   (Cor 11)
s = L ** 2 * (d * T) ** Fr(1, 2) * D0 / d ** Fr(5, 2)
check("Cor 11: L^2 sqrt(dT) D0 / d^{5/2} -> 0", s.small(), repr(s))

# ------------------------------------------------------------------ Theorem 10 shell sums
print("== Theorem 10: shell sum  sum_R R^2 min(1,(R^-nu u)^{3/4})  vs u^{2/nu}")


def shell_sum_log(p, lnu):
    """log of sum_{k<=0} R^2 min(1,(R^-nu u)^{3/4}), R = 2^k, computed in log space (no underflow)."""
    import numpy as np
    nu = 2.5 + 1.0 / p
    k = np.arange(int(4 * lnu / (nu * math.log(2))) - 50, 1)   # lnu < 0: reaches well below R0 = u^{1/nu}
    t = 2 * k * math.log(2) + np.minimum(0.0, 0.75 * (lnu - nu * k * math.log(2)))
    m = t.max()
    return m + math.log(np.exp(t - m).sum()), nu


lnus = [-1e1, -1e2, -1e3, -1e4]
res = {}
for p in (2, 4, 5.5, 6, 6.5, 8):
    vals = []
    for lnu in lnus:
        lS, nu = shell_sum_log(p, lnu)
        vals.append(lS - (2 / nu) * lnu)          # log of S / u^{2/nu}
    res[p] = (vals, nu)
    print("   p=%-4s  log(S/u^{2/nu}) at ln u = -1e1..-1e4: %s" % (p, ["%.4g" % x for x in vals]))
for p in (2, 4, 5.5):
    vals, nu = res[p]
    e = 2 - 0.75 * nu
    bound = math.log(4.0 / 3 + 1.0 / (1 - 2 ** e))
    check("p=%s<6: S/u^{2/nu} <= 4/3 + 1/(1-2^{2-3nu/4}) uniformly and increments shrink" % p,
          max(vals) <= bound + 1e-9 and abs(vals[-1] - vals[-2]) <= abs(vals[1] - vals[0]) + 1e-12,
          "max %.4f <= bound %.4f" % (max(vals), bound))
v6, _ = res[6]
check("p=6: S/u^{2/nu} grows like log(1/u) (log-log slope ~ 1)",
      abs((v6[3] - v6[2]) / math.log(10) - 1) < 0.05, "slope %.4f" % ((v6[3] - v6[2]) / math.log(10)))
for p in (6.5, 8):
    vals, nu = res[p]
    slope = (vals[3] - vals[2]) / (lnus[3] - lnus[2])
    pred = 0.75 - 2 / nu
    check("control p=%s>6: power divergence, d log(S/u^{2/nu})/d log u = 3/4-2/nu" % p,
          abs(slope - pred) < 1e-3 * abs(pred) + 1e-4 and vals[3] > vals[0] + 5, "slope %.5f pred %.5f" % (slope, pred))
# exponent threshold: 2 - 3 nu/4 < 0  <=>  p < 6
for p in (Fr(5), Fr(6), Fr(7)):
    nu = Fr(5, 2) + 1 / p
    print("   p=%s nu=%s  2-3nu/4=%s" % (p, nu, 2 - 3 * nu / 4))
check("threshold exact: 2 - 3 nu_p/4 = 0 at p = 6", 2 - 3 * (Fr(5, 2) + Fr(1, 6)) / 4 == 0)
# (48): condition 2((p-2)B-2q) > 5p/2+1 near p = 6  <=> B > 2 + q/2
for q in (Fr(0), Fr(3), Fr(10)):
    B = 2 + q / 2
    lhs = 2 * ((6 - 2) * B - 2 * q)
    check("(48) at p=6, q=%s: boundary B=2+q/2 gives equality with 5p/2+1=16" % q, lhs == 16)
# interpolation exponent: ||.||_{L^p} with L^2 budget d^2 L^q over N and sup-peaks; ν check
check("Cor 11 sharpness: N u^{2/nu} with u = d^nu equals N d^2 for all p", all(
    (Fr(5, 2) + 1 / Fr(p)) * 2 / (Fr(5, 2) + 1 / Fr(p)) == 2 for p in (2, 3, 4, 5)))

# ------------------------------------------------------------------ Lemma 3 (fastcount)
print("== Lemma 3 (fastcount): eta = 1/10000, sigma = 1/200, R = d^{1-eta}, P = d^{-5/8}")
eta, sig = Fr(1, 10000), Fr(1, 200)
Rl = d ** (1 - eta)
P = d ** Fr(-5, 8)
I = N
Dl = d ** 2
lam = L ** -4
area = (one / lam) * I ** Fr(3, 5) * Dl ** Fr(4, 5)
check("area C lam^-1 |I|^{3/5} D_I^{4/5} = d^{2/5} (log)", area.a == Fr(2, 5), repr(area))
check("(PL)^{2/3} D_I^{2/3} = o(lam)", ((P * L) ** Fr(2, 3) * Dl ** Fr(2, 3) / lam).small())
check("pR <= 1 at the top: P R = d^{3/8-eta}", (P * Rl).a == Fr(3, 8) - eta and (P * Rl).small())
vol = d ** (Fr(2, 5) - 2 * eta)
top = (d ** 2 / Rl) * (N / P) * d ** -eta * (P * Rl) ** Fr(1, 2) * vol ** Fr(1, 2)
check("top cost = d^{1/80 - 3 eta/2}", top.a == Fr(1, 80) - Fr(3, 2) * eta, repr(top))
# M_U average: R^-2 p^3 d^{-1-sigma-2eta} * (p/N) sum D_U^2,  (p/N) sum D_U^2 <= p d^6
for pp in (Fr(0), Fr(-1, 4), Fr(-5, 8)):
    p_ = d ** pp
    MU = Rl ** -2 * p_ ** 3 * d ** (-1 - sig - 2 * eta) * p_ * d ** 6
    check("M_U average = p^4 d^{3-sigma} at p = d^%s" % pp, MU == p_ ** 4 * d ** (3 - sig))
    child = (d ** 2 / Rl) * (N / p_) * d ** -eta * (p_ * Rl) ** Fr(1, 2) * (p_ ** 4 * d ** (3 - sig)) ** Fr(1, 2)
    check("child cost = p^{3/2} d^{1-(sigma+eta)/2} at p = d^%s" % pp,
          child == p_ ** Fr(3, 2) * d ** (1 - (sig + eta) / 2), repr(child))
childtop = P ** Fr(3, 2) * d ** (1 - (sig + eta) / 2)
unit = (d ** 2 / Rl) * N * d ** (3 - sig)
exps = {"strip 2sigma": 2 * sig, "top": top.a, "children at P": childtop.a, "unit": unit.a}
print("   exponents:", {k: "%s=%.5f" % (v, float(v)) for k, v in exps.items()})
check("unit cost d^{2+eta-sigma}", unit.a == 2 + eta - sig)
check("all Lemma 3 exponents exceed 1/125", all(v > Fr(1, 125) for v in exps.values()))
# control: with R = d (eta-free) the printed child exponent would be off by eta/2 -> detect mismatch
childR = (d ** 2 / d) * (N / P) * d ** -eta * (P * d) ** Fr(1, 2) * (P ** 4 * d ** (3 - sig)) ** Fr(1, 2)
check("control: R = d instead of d^{1-eta} does not reproduce the printed child exponent",
      not childR == childtop, "%s vs %s" % (childR, childtop))

# ------------------------------------------------------------------ Theorem 12
print("== Theorem 12: level series, separations, pair counts")
Dv = Fr(40)  # 'D sufficiently large' -- any large fixed value


def series56(p_):
    """level u costs (ud)^{-1/2} ((u/N) sum M_U)^{1/2} with (56): (u/N) sum M_U <= u^4 d^3; top level dominates"""
    return (p_ * d) ** Fr(-1, 2) * (p_ ** 4 * d ** 3) ** Fr(1, 2)


def series57(p_):
    """with (57): (u/N) sum M_U <= (ud)^{3/2} + (ud)^{5/2}; for ud <= 1 the first term dominates"""
    return (p_ * d) ** Fr(-1, 2) * ((p_ * d) ** Fr(3, 2)) ** Fr(1, 2)


p56 = d ** Fr(-2, 3) * L ** -Dv
p57 = d ** -1 * L ** -Dv
s56 = series56(p56)
s57 = series57(p57)
check("(56) series p^{3/2} d at p = d^{-2/3}L^{-D}: = L^{-3D/2} = o(lambda = L^{-4})",
      s56 == L ** (-Fr(3, 2) * Dv) and (s56 / lam).small(), repr(s56))
check("(57) series (pd)^{1/4} at p = d^{-1}L^{-D}: = L^{-D/4} = o(lambda)",
      s57 == L ** (-Dv / 4) and (s57 / lam).small(), repr(s57))
bad = series56(p57)
check("control: (56) alone at p = d^{-1}L^{-D} diverges (cost d^{-1/2})", not bad.small() and bad.a == Fr(-1, 2), repr(bad))
# (56) derivation: Chebyshev at (d L^{-D1})^2 of L^C u^3 d^{-1} D_U^2, average (u/N) sum D_U^2 <= u d^6
for uu in (Fr(0), Fr(-1, 3), Fr(-2, 3)):
    u_ = d ** uu
    av = u_ ** 3 * d ** -1 / d ** 2 * u_ * d ** 6
    check("(56) Chebyshev: u^3 d^{-1} D^2/(d^2) averaged = u^4 d^3 at u = d^%s" % uu, av == u_ ** 4 * d ** 3)
# (57) derivation: Markov M_U <= u d^{-3/2} g (1 + sqrt(u) g/d^2), mean g <= sqrt(u d^6), mean g^2 <= u d^6
for uu in (Fr(0), Fr(-1, 2), Fr(-1)):
    u_ = d ** uu
    t1 = u_ * d ** Fr(-3, 2) * (u_ * d ** 6) ** Fr(1, 2)
    t2 = u_ * d ** Fr(-3, 2) * u_ ** Fr(1, 2) / d ** 2 * (u_ * d ** 6)
    check("(57) Markov terms = (ud)^{3/2} and (ud)^{5/2} at u = d^%s" % uu,
          t1 == (u_ * d) ** Fr(3, 2) and t2 == (u_ * d) ** Fr(5, 2))
# separations N p d
check("separation N p d at p = d^{-2/3}: N^{5/6}", (N * d ** Fr(-2, 3) * d) == N ** Fr(5, 6))
check("separation N p d at p = d^{-1}: N", (N * d ** -1 * d) == N)
# near-diagonal: L^C d^2 (N/p)(1 + N d L^{-K}) p d = L^C (d + L^{-K})
K = Fr(7)
for pp in (Fr(-2, 3), Fr(-1)):
    p_ = d ** pp
    a1 = d ** 2 * (N / p_) * p_ * d
    a2 = d ** 2 * (N / p_) * N * d * L ** -K * p_ * d
    check("near-diagonal terms d and L^{-K} at p = d^%s" % pp, a1 == d and a2 == L ** -K)
# pair counting: S >= L^{-K} N, |C_UV| <= L^C p d, (N/p)^2 pairs; threshold tau = L^{-K}(pd)^2/2
p_ = p57
tau = L ** -K * (p_ * d) ** 2
count = (L ** -K * N) / (p_ * d)
check("pair count >= (N/p)^2 p d L^{-C} = (N/p)^2 L^{-C-D}",
      count / ((N / p_) ** 2) == (p_ * d) * L ** -K, repr(count / ((N / p_) ** 2)))
check("threshold * pairs = L^{-K}(pd)^2 (N/p)^2 = L^{-K} N", tau * (N / p_) ** 2 == L ** -K * N)
check("control: at p = d^{-2/3} the count factor p d = d^{1/3} is power-small (pair claim stated only for p ~ 1/d)",
      (p56 * d).small() and (p56 * d).a > 0)
# free comparison: each of p x p sample pairs correlates by <= d^2/l (phase mixing), l >= N p d L^{-K}
for p_ in (p56, p57):
    free = d ** 2 * (N / p_) ** 2 * p_ ** 2 * d ** 2 / (N * p_ * d * L ** -K)
    check("free replacement: d^2 sum |C^free| <= d^2 (N/p)^2 p^2 d^2/(N p d L^-K) = d/p L^K is power-small (p=d^%s)" % p_.a,
          free.small() and free.a > 0, repr(free))
print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
sys.exit(1 if NF else 0)

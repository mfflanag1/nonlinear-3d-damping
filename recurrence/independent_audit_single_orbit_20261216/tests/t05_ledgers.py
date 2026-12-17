"""t05: exponent / waiting-time ledgers (exact rational arithmetic + numeric scans + negative controls).

folds Sec. 6 (4/7 mollification), Sec. 7 (contradiction ledger), Sec. 11 (shiftbound 2/3,
excess 4/3, block confinement, Young absorption), Thm 14 / Cor 15 (gamma = alpha/2, 1/(1+T)),
clocks Thm 1 (eps^{-7/6} L^{-5/2}), periods Thm 1 (P log P >= c log 1/delta) and kappa condition.
"""
from fractions import Fraction as Fr
import numpy as np

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


# ---- folds Sec. 6 ----
# error lambda*h^{-3/2} + h^2 minimized at h = lambda^{2/7}
e_h = Fr(2, 7)
report("Sec6 balance lambda h^{-3/2} = h^2 at h=lambda^{2/7}", 1 - Fr(3, 2) * e_h == 2 * e_h, f"error exponent {2*e_h}")
report("Sec6 Y(0)=O(lambda^{8/7}) = (lambda^{4/7})^2", 2 * (2 * e_h) == Fr(8, 7))
lam = np.logspace(-3, -12, 10)
hgrid = np.logspace(-8, 0, 4001)
num_opt = [hgrid[np.argmin(l * hgrid ** -1.5 + hgrid ** 2)] for l in lam]
slope = np.polyfit(np.log(lam), np.log(num_opt), 1)[0]
report("Sec6 numeric optimal h exponent", abs(slope - 2 / 7) < 5e-3, f"fit={slope:.4f}")

# ---- folds Sec. 7 ----
# a >= c lambda^{2/5}, a^{1/16} <= M <= C a^{-1/2}, M^2|E1| >= a^{1/16}, t = a^{9/8}/(M lambda), S = lambda t
t_exp = Fr(2, 5) * (Fr(9, 8) + Fr(1, 2)) - 1  # t >= a^{13/8}/lambda with a = lambda^{2/5}
report("Sec7 t >= c lambda^{-7/20}", t_exp == Fr(-7, 20), f"exponent {t_exp}")
SE = Fr(9, 8) - Fr(1, 16) - Fr(1, 2)  # S=a^{9/8}/M, 1/|E1|<=M^2 a^{-1/16}, M<=a^{-1/2}
report("Sec7 S/|E1| <= C a^{9/16}", SE == Fr(9, 16))
terms = {"first (sqrt)": -Fr(1, 8) + SE / 2, "first (lin)": -Fr(1, 8) + SE, "second": Fr(1, 8) - Fr(1, 16)}
report("Sec7 first/second terms -> 0", all(v > 0 for v in terms.values()), str({k: str(v) for k, v in terms.items()}))
third = Fr(7, 40) - Fr(2, 5) * Fr(1, 16)  # t^{-1/2}/M <= lambda^{7/40} a^{-1/16} <= lambda^{7/40 - 1/40}
report("Sec7 third term t^{-1/2}/M -> 0", third > 0, f"lambda exponent {third}")
report("Sec7 smoothing a_min^3/lambda -> 0", 3 * Fr(2, 5) - 1 > 0, f"{3*Fr(2,5)-1}")
report("Sec7 S = o(1)", Fr(9, 8) - Fr(1, 16) > 0)


def worst_sec7(l, texp=Fr(9, 8), Mmax_exp=Fr(-1, 2), amax=1e-2):
    worst = 0.0
    for a in np.logspace(np.log10(l ** 0.4), np.log10(amax), 40):
        for M in np.logspace(np.log10(a ** (1 / 16)), np.log10(a ** float(Mmax_exp)), 25):
            if a ** (1 / 16) / M ** 2 > 1.0:  # M^2|E1| >= a^{1/16} impossible with |E1|<=|I|=1
                continue
            for E1 in np.logspace(np.log10(a ** (1 / 16) / M ** 2), 0, 6):
                t = a ** float(texp) / (M * l); S = l * t
                if S > 1 or t < 1:
                    continue
                f1 = (a / S) * ((np.sqrt(S) + l) * np.sqrt(E1) + S) / (M * E1)
                f2 = (S / a) / (M * E1)
                f3 = t ** -0.5 * E1 / (M * E1)
                worst = max(worst, f1, f2, f3)
    return worst


PAIRS = ((1e-8, 1e-3), (1e-16, 1e-6), (1e-32, 1e-12), (1e-64, 1e-24))  # a -> 0 along with lambda, as in the dyadic selection
w = [worst_sec7(l, amax=am) for l, am in PAIRS]
report("Sec7 numeric: worst normalized RHS decreases to 0", all(np.diff(w) < 0) and w[-1] < 0.1, f"{['%.2e' % x for x in w]}")
wc = [worst_sec7(l, texp=Fr(1), amax=am) for l, am in PAIRS]
report("Sec7 negative control t=a/(M lambda): ledger does NOT close", wc[-1] > 0.5, f"{['%.2e' % x for x in wc]}")
wc2 = [worst_sec7(l, Mmax_exp=Fr(-1), amax=am) for l, am in PAIRS]
report("Sec7 negative control M<=a^{-1}: ledger does NOT close", wc2[-1] > 0.5, f"{['%.2e' % x for x in wc2]}")

# ---- folds Sec. 11 ----
report("Sec11 one-sided slope + L2: H^3 <= C eps^2 => H <= C eps^{2/3}", Fr(2, 3) * 3 == 2)
report("Sec11 bracket O(h_T^2) = eps^{4/3}", 2 * Fr(2, 3) == Fr(4, 3))
report("Sec11 block confinement sqrt(excess/L) = eps^{11/12} <= sqrt(eps)", (Fr(4, 3) + Fr(1, 2)) / 2 >= Fr(1, 2), f"{(Fr(4,3)+Fr(1,2))/2}")
xs = np.logspace(-8, 0, 2000); eps = np.logspace(-6, -1, 50)
young = max(np.max(e * xs ** 1.5 - (0.5 * xs ** 2 + 2 * e ** 4)) for e in eps)
report("Sec11 Young: eps|x|^{3/2} <= x^2/2 + C eps^4", young <= 0, f"max residual {young:.2e}")
report("Sec11 costgap: eps^{4/3} = o(eps), eps^4 * (R/eps) = o(eps)", Fr(4, 3) > 1 and Fr(3) > 1)

# ---- Thm 14 / Cor 15 ----
alpha = 0.3
for gam, expect in ((alpha / 2, True), (alpha, False)):
    t = np.linspace(1, 200, 400)
    lower = np.exp(-2 * gam * t)  # Delta >= c a0^2 / ||grad g||^2 >= c' e^{-2 gamma t}
    holds = np.all(lower >= 0.999 * np.exp(-alpha * t))
    report(f"Cor15 with gamma={gam:.2f}: Delta >= c e^(-alpha t) {'(claimed choice)' if expect else '(negative control)'}", holds == expect)
T = np.logspace(0, 6, 50); a_sup = 0.2; C = 3.0
eta_min = a_sup / (C * (1 + T) * C)  # sup cost gap <= C(1+T) * C eta
report("Thm14 windbound eta >= c/(1+T) from |n|<=C(1+T), strip area<=C eta", np.allclose(eta_min * (1 + T), a_sup / C ** 2))

# ---- clocks Thm 1 ----
ok_c = True; ratios = []
for e in np.logspace(-4, -60, 15):
    L = 1 + np.log(1 / e)
    Tc = e ** (-1 / 3) / L
    ok_c &= np.isclose(e * Tc ** 3, L ** -3)
    Delta = e * Tc ** 2
    ok_c &= np.isclose(Delta, 1 / (Tc * L ** 3))
    ok_c &= e * (1 + Tc) ** 2 * np.sqrt(L) <= 2 / Tc
    ok_c &= e * Tc <= 1.0 / Tc ** 2  # period within c2 T^{-2} needs eps T^3 small
    c3, Cc = 0.1, 1.0
    H = (c3 - Cc * e * Tc) * Tc ** 0.5 / (Cc * e * np.log(2 + Tc) ** 2)
    ratios.append(H / (e ** (-7 / 6) * L ** (-5 / 2)))
ratios = np.array(ratios)
report("clocks ledger: eps T^3 = L^-3, Delta = C/(T L^3), nl <= C/T", ok_c)
report("clocks horizon H >= c eps^{-7/6} L^{-5/2} (ratio bounded below)", ratios.min() > 0.05 and ratios.max() / ratios.min() < 20,
       f"ratio range [{ratios.min():.3f},{ratios.max():.3f}]")
# negative control: T = eps^{-1/2} violates the nonlinear bound
e = 1e-30; L = 1 + np.log(1 / e); Tb = e ** -0.5
report("clocks negative control T=eps^{-1/2}: nl bound eps T^2 sqrt(L) <= C/T fails", not (e * Tb ** 2 * np.sqrt(L) <= 10 / Tb))

# ---- periods Thm 1 ----
def lagrange_log(P, delta, Cc=2.0, gam=0.5, c=1.0):
    Nn = max(1, int(c * P))
    return np.log(2 * Nn + 1) + 2 * Nn * np.log(Cc * P * Nn) - gam * np.log(1 / delta)


ok_p = True
for d in (1e-20, 1e-50, 1e-100, 1e-300):
    Ls = np.log(1 / d)
    Psmall = 0.02 * Ls / np.log(2 + Ls)  # P log P ~ c log(1/delta), small c
    ok_p &= lagrange_log(Psmall, d) < -5  # interpolation error tiny -> contradiction for such short P
    Pbig = 2.0 * Ls / np.log(2 + Ls)
    ok_p &= lagrange_log(Pbig, d) > 0  # bound useless for P log P >> log 1/delta
report("periods: Lagrange bound (2N+1)(CPN)^{2N} delta^gamma closes iff P log P << log(1/delta)", ok_p)
k = 3.0; g0 = 0.4
kap_paper = g0 / (2 * (k + 2)) * 0.999
report("periods: kappa < gamma0/(2(k+2)) implies delta^{gamma0} lambda^{-(k+1)} -> 0 (lambda=delta^kappa)",
       g0 - kap_paper * (k + 1) > 0, f"exponent {g0 - kap_paper*(k+1):.3f}")

print("RESULT t05:", "ALL PASS" if ok_all else "SOME FAIL")

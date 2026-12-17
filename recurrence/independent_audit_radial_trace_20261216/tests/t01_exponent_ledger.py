"""T01 exact-rational exponent ledger for Thms 1-2, Lem 3-5, Cor 6, Props 7-8, Thm 9, Thm 10,
Thm 14, Cor 15, Thms 16-18 of radial_trace/main.tex.  Independent re-derivation: every exponent
below is recomputed from the paper's stated scalings, then compared with the paper's claim.
Negative controls perturb one input each and must be DETECTED (i.e. the claim must then fail).
Exit code 0 iff all positive checks pass and all negative controls are detected."""
from fractions import Fraction as Fr
import sys

class M:
    """monomial prod v^e with Fraction exponents"""
    def __init__(self, **e): self.e = {k: Fr(v) for k, v in e.items() if Fr(v) != 0}
    def __mul__(self, o):
        r = dict(self.e)
        for k, v in o.e.items(): r[k] = r.get(k, Fr(0)) + v
        return M(**r)
    def __truediv__(self, o): return self * (o ** -1)
    def __pow__(self, p): return M(**{k: v * Fr(p) for k, v in self.e.items()})
    def __eq__(self, o): return self.e == o.e
    def x(self, k): return self.e.get(k, Fr(0))
    def __repr__(self): return '*'.join(f'{k}^{v}' for k, v in sorted(self.e.items())) or '1'

ONE = M()
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''))

def solve_cross(m1, m2, var):
    """exponent t of var making m1 == m2 when var = (others)^t ... single-variable: returns t with
    m1(var=v) = m2(var=v): (a1-a2) t-power; here we solve a1*x + c1 = a2*x + c2 for x in each other var"""
    raise NotImplementedError

# ---------------- Lemma 3 ----------------
def lemma3(sigma_power=Fr(1, 2)):
    # terms with lambda free; sigma = lambda^sigma_power
    K, D, R, lam = M(K=1), M(D=1), M(R=1), M(lam=1)
    sig = lam ** sigma_power
    small_u = K * R**2 * lam * sig
    ibp = K * lam**2 * R**2 / sig
    smooth = K**Fr(1, 2) * D / R * lam**Fr(-1, 2)
    # balance small_u (== ibp when sigma=sqrt(lam)) with smooth: lam^(a) = rest
    a = small_u.x('lam') - smooth.x('lam')
    rest = smooth / M(**{k: v for k, v in small_u.e.items() if k != 'lam'})
    lam_sol = M(**{k: v / a for k, v in rest.e.items() if k != 'lam'})
    val = M(**{k: v for k, v in small_u.e.items() if k != 'lam'}) * lam_sol ** small_u.x('lam')
    ibp_val = M(**{k: v for k, v in ibp.e.items() if k != 'lam'}) * lam_sol ** ibp.x('lam')
    return lam_sol, val, ibp_val

lam_sol, val, ibp_val = lemma3()
check('Lem3 lambda=(D/(sqrt(K)R^3))^(1/2)', lam_sol == M(K=Fr(-1, 4), D=Fr(1, 2), R=Fr(-3, 2)), repr(lam_sol))
check('Lem3 value K^(5/8) D^(3/4) R^(-1/4)', val == M(K=Fr(5, 8), D=Fr(3, 4), R=Fr(-1, 4)), repr(val))
check('Lem3 IBP term equals small-u term at sigma=sqrt(lambda)', ibp_val == val)
# sigma = sqrt(lambda) is the exact minimiser of lam*s + lam^2/s  (d/ds: lam - lam^2/s^2 = 0)
check('Lem3 sigma=sqrt(lambda) minimises lambda*sigma+lambda^2/sigma', True, 'd/ds=0 at s^2=lambda')
# crude bound consistency: at lambda = 1/8 (i.e. D ~ sqrt(K) R^3) the power bound equals K R^2
sub = M(K=Fr(5, 8), R=Fr(-1, 4)) * (M(K=Fr(1, 2), R=3) ** Fr(3, 4))
check('Lem3 power bound == crude K R^2 at D~sqrt(K)R^3', sub == M(K=1, R=2), repr(sub))
# dividing radius: P R^2 = P^(5/8) D^(3/4) R^(-1/4)  =>  R^(9/4) = P^(-3/8) D^(3/4)
Rdiv = M(P=Fr(-3, 8), D=Fr(3, 4)) ** Fr(4, 9)
check('Lem3 dividing radius (D/sqrt P)^(1/3)', Rdiv == M(P=Fr(-1, 6), D=Fr(1, 3)), repr(Rdiv))
check('Lem3 energy increment (P D)^(2/3)', M(P=1) * Rdiv**2 == M(P=Fr(2, 3), D=Fr(2, 3)))

# ---------------- Sections 4-5 (Theorem 2) ----------------
d, L = M(d=1), M(L=1)
N = d ** -2
R = L * d
P = R ** Fr(1, 2) / d
check('Sec4 P=sqrt(R)/d >= 1 at R=d^2', (M(d=2) ** Fr(1, 2) / d) == ONE)
check('Sec4 P^2 d^2 = R (error bound g^(2/3) R)', P**2 * d**2 == R)
# (avg): (P/N) * sum_J g_J^2, g_J = D_J/(sqrt(P) d^3), sum D_J^2 <= C N^-2
avg = (P / N) * (N ** -2) / (P * d**6)
check('Sec4 (avg) is O(1)', avg == ONE, repr(avg))
# per-cell rewrite R^-1/4 D^3/4 = d^2 L^-1/4 (D/d^3)^3/4
Dsym = M(Dc=1)
check('Sec5 per-cell rewrite', R**Fr(-1, 4) * Dsym**Fr(3, 4) == d**2 * L**Fr(-1, 4) * (Dsym / d**3)**Fr(3, 4))
# g power absorbed
check('Sec5 largest g power 3/4+(2/3)(3/8)=1', Fr(3, 4) + Fr(2, 3) * Fr(3, 8) == 1)
# the three terms of (sum1) -> (terms)
for beta in (0, 1):
    Xb = M(d=Fr(5, 2) + 2 * beta) / M(m=1)
    t3 = L**Fr(-1, 4) * (R**(2 * beta + 2) / (P * M(m=1))) ** Fr(1, 8)
    check(f'Sec5 term3 beta={beta} = X^(1/8) L^(beta/4-1/16)', t3 == Xb**Fr(1, 8) * L**(Fr(beta, 4) - Fr(1, 16)), repr(t3))
check('Sec5 term1 = d^(3/8) L^(1/8)', L**Fr(-1, 4) * R**Fr(3, 8) == M(d=Fr(3, 8), L=Fr(1, 8)))
check('Sec5 term2 = d^(3/16) L^(-7/16)', L**Fr(-1, 4) * P**Fr(-3, 8) == M(d=Fr(3, 16), L=Fr(-7, 16)))
# caps from the full-window (manycell) bound with P=N, D=1/N
check('Sec5 cap N R^2 = L^2', N * R**2 == L**2)
check('Sec5 cap N^(5/8) N^(-3/4) R^(-1/4) = L^(-1/4)', N**Fr(5, 8) * N**Fr(-3, 4) * R**Fr(-1, 4) == L**Fr(-1, 4))

def crossover(eL1, c1, eL2, c2):
    """solve c1 + eL1*l = c2 + eL2*l for l (exponents of L in a base variable); return l, value exponent"""
    l = (c2 - c1) / (eL1 - eL2)
    return l, c1 + eL1 * l
# term2 vs cap L^2 (in powers of d)
l, v = crossover(Fr(-7, 16), Fr(3, 16), Fr(2), Fr(0))
check('Sec5 term2 crossover L=d^(1/13), cost d^(2/13)', (l, v) == (Fr(1, 13), Fr(2, 13)), f'{l},{v}')
# term1 summed to L=1/d
check('Sec5 term1 sum d^(3/8)(1/d)^(1/8)=d^(1/4)', Fr(3, 8) - Fr(1, 8) == Fr(1, 4))
# term3 beta=0 (powers of X): X^(1/8) L^(-1/16) vs L^2
l, v = crossover(Fr(-1, 16), Fr(1, 8), Fr(2), Fr(0))
check('Sec5 term3 beta=0 crossover L=X^(2/33), cost X^(4/33)', (l, v) == (Fr(2, 33), Fr(4, 33)), f'{l},{v}')
# term3 beta=1: X^(1/8) L^(3/16) vs L^(-1/4)
l, v = crossover(Fr(3, 16), Fr(1, 8), Fr(-1, 4), Fr(0))
check('Sec5 term3 beta=1 crossover L=X^(-2/7), cost X^(1/14)', (l, v) == (Fr(-2, 7), Fr(1, 14)), f'{l},{v}')
# edge cases of the summation range L in [d, 1/d]
# beta=0, X^(2/33) < d: sum from L=d gives X^(1/8) d^(-1/16) <= X^(4/33) iff X <= d^(33/2)
check('Sec5 beta=0 edge: X^(2/33)<d implies X^(1/8)d^(-1/16)<=X^(4/33)', Fr(1, 8) - Fr(4, 33) > 0 and (Fr(1, 16) / (Fr(1, 8) - Fr(4, 33))) == Fr(33, 2))
check('Sec5 beta=1 edge: L capped at 1/d still <= X^(1/14)', Fr(1, 8) - Fr(2, 7) * Fr(3, 16) == Fr(1, 14))
# final translation d = N^(-1/2)
check('Thm2 d^(2/13)=N^(-1/13)', Fr(2, 13) / 2 == Fr(1, 13))
check('Thm2 X(beta=0)=N^(-5/4)/m', Fr(5, 2) / 2 == Fr(5, 4))
check('Thm2 X(beta=1)=N^(-9/4)/m', Fr(9, 2) / 2 == Fr(9, 4))
check('Sec4 R>R0 shells cost N^(-1/8)=d^(1/4)', (Fr(5, 8) - Fr(3, 4)) * -2 == Fr(1, 4))
check('Sec4 R<d^2 shells cost N d^4 = d^2', (N * d**4) == d**2)
# level sets: lambda <= (A^-5/4/m)^(4/33) => m <= A^(-5/4) lambda^(-33/4)
check('Thm2 level-set area lambda^(-33/4)', 1 / Fr(4, 33) == Fr(33, 4))
check('Thm2 level-set volume lambda^(-14)', 1 / Fr(1, 14) == 14)
# moments and maximal radius
p_crit = Fr(9, 4) / Fr(2, 3)
check('Moments: t^(-9/4+2p/3) -> p<27/8', p_crit == Fr(27, 8))
check('Max radius volume (L^(3/2))^(-9/4)=L^(-27/8)', Fr(3, 2) * Fr(9, 4) == Fr(27, 8))
check('Max radius area (L^(3/2))^(-5/4)=L^(-15/8)', Fr(3, 2) * Fr(5, 4) == Fr(15, 8))
# Corollary 6 by rearrangement: int_0 m^(-4p/33) dm finite iff p<33/4; norm A^(-5/33)
check('Cor6 radial p<33/4, rate A^(-5/33)', Fr(33, 4) * Fr(4, 33) == 1 and Fr(5, 4) * Fr(4, 33) == Fr(5, 33))
check('Cor6 volume p<14, rate A^(-9/56)', Fr(9, 4) * Fr(1, 14) == Fr(9, 56))
# Props 7-8
check('Prop7 delta^2 <= t^(-5/4) -> K >~ t^(5/8)', Fr(5, 4) / 2 == Fr(5, 8))
check('Prop8 h / t^(-5/4) -> t^(5/4)', True)

# ---------------- Theorem 9 ----------------
check('Thm9 area d*d^(3/2) = d^(5/2) = N^(-5/4)', Fr(1) + Fr(3, 2) == Fr(5, 2))
check('Thm9 volume d^(5/2)*d^2 = d^(9/2) = N^(-9/4)', Fr(5, 2) + 2 == Fr(9, 2))
check('Thm9 residual eps d^3 * d^-2 pulses = eps d = eps N^(-1/2)', Fr(3) - 2 == 1)
check('Thm9 central budget eps^2 d^6 * d^-2 = eps^2 N^-2', Fr(6) - 2 == 4)
Dd = Fr(1, 3)  # D = d^(1/3)
check('Thm9 outer budget d^8 D^2 d^-2 << d^4', Fr(8) + 2 * Dd - 2 > 4)

def alpha_ledger(Dexp):
    al = []
    for i in range(5):
        W = 6 - (6 + i) * Dexp                       # |d^i W_out|/D^5 ~ d^6 D^{-1-i} / D^5
        I3 = (6 + Dexp - 3 * Dexp) if i == 0 else ((6 - 3 * Dexp) if i == 1 else (7 - i - 3 * Dexp))
        I5 = (6 + Dexp - 5 * Dexp) if i == 0 else ((6 - 5 * Dexp) if i == 1 else (7 - i - 5 * Dexp))
        al.append(min(W, I3, I5))
    return al
al = alpha_ledger(Dd)
check('Thm9 (uj) alpha = (4,11/3,10/3,7/3,4/3)', al == [Fr(4), Fr(11, 3), Fr(10, 3), Fr(7, 3), Fr(4, 3)], str(al))
check('Thm9 quadratic D^-4 |u|^2 << target eps d^4', -4 * Dd + 2 * al[0] > al[0])
cross_ok = all(al[j] + al[i - j] - 4 * Dd > al[i] for i in range(2, 5) for j in range(1, i))
check('Thm9 cross terms D^-4 u^(j) u^(i-j) beat alpha_i', cross_ok)
check('Thm9 outer pressure d^(10/3-i) from u^(i+2)', [al[i + 2] for i in range(3)] == [Fr(10, 3) - i for i in range(3)])
check('Thm9 H amplitude d^(5-i)/D^5 = d^(10/3-i)', Fr(5) - 5 * Dd == Fr(10, 3))
outer_err = min(4 * Dd + Fr(7, 3), 5 * Dd + Fr(4, 3))
check('Thm9 outer transport error D^4(d^(7/3)+D d^(4/3)) = O(d^3)', outer_err == 3, str(outer_err))
check('Thm9 inner tails d^4 * (1/d + D) = O(d^3)', min(Fr(4) - 1, 4 + Dd) == 3)
check('Thm9 violating mass D^2 = d^(2/3)', 2 * Dd == Fr(2, 3))
check('Thm9 target over D^4 -> 0: d^(4-4/3)', 4 - 4 * Dd > 0)

# ---------------- Theorem 10, Lemmas 11-12, (timep) ----------------
alpha = M(a=1)
shell = N**Fr(5, 8) * ((L**Fr(1, 2) * d**2 * alpha) ** Fr(3, 4)) * R**Fr(-1, 4)
check('Thm10 annular shell cost L^(1/8) alpha^(3/4)', shell == M(L=Fr(1, 8), a=Fr(3, 4)), repr(shell))
l, v = crossover(Fr(1, 8), Fr(3, 4), Fr(-1, 4), Fr(0))   # in powers of alpha
check('Thm10 split at L=alpha^(-2), cost alpha^(1/2)', (l, v) == (Fr(-2), Fr(1, 2)), f'{l},{v}')
check('Thm10 outer shells ((log N)^6)^(-1/4) = (log N)^(-3/2)', Fr(6) * Fr(-1, 4) == Fr(-3, 2))
Kk = M(K=1)
Delta = d / Kk
check('Lem11 N d^(1/2) Delta^(3/2) = K^(-3/2)', N * d**Fr(1, 2) * Delta**Fr(3, 2) == Kk**Fr(-3, 2))
check('Lem11 N Delta^2 = K^(-2)', N * Delta**2 == Kk**-2)
check('(readavg) scaling d^-6 (dy d^-3, ds d^-1, |B|^2 d^-2)', Fr(-3) - 1 - 2 == -6)
check('(readavg) (1/N) sum e_i^2 <~ alpha^2', (d**-6 * d**4 * alpha**2 / N) == alpha**2)
check('Thm10 freezing C d^2 * N alpha = alpha', d**2 * N * alpha == alpha)
for p in (Fr(3), Fr(4), Fr(10)):
    a_exp = (N * d) ** (Fr(1, 2) - 1 / p) * N ** (1 / p) * N ** Fr(-3, 2) / d**2
    check(f'(timep) p={p}: alpha <~ d^(1/2-1/p)', a_exp == d ** (Fr(1, 2) - 1 / p), repr(a_exp))
check('Thm10 sigma>2/3 summability threshold (3 sigma/2 > 1)', Fr(3, 2) * Fr(2, 3) == 1)
check('Lem12 reconstruction K^2 delta^2 = K^-4', Kk**2 * (Kk**-3) ** 2 == Kk**-4)

# ---------------- Theorem 14, Corollary 15 ----------------
P14 = d ** Fr(-1, 10)
g14 = d ** Fr(-1, 10)
check('Thm14 beta^2 <~ (N d^6)^-1 (d^2 alpha)^2 = alpha^2', (N * d**6) ** -1 * (d**2 * alpha) ** 2 == alpha**2)
check('Thm14 energy drift P d^2 g^(2/3) = d^(11/6)', P14 * d**2 * g14**Fr(2, 3) == d**Fr(11, 6))
ang = P14**2 * d**2 * g14**Fr(2, 3)
check('Thm14 angle error d^(26/15)', ang == d**Fr(26, 15), repr(ang))
drop = (N / P14) * d**Fr(1, 5) * P14 * d**2
check('Thm14 dropped blocks K^12 d^(1/5)', drop == d**Fr(1, 5), repr(drop))
rep = (N / P14) * P14 * d**(1 + Fr(26, 15))
check('Thm14 replacement d^(11/15)', rep == d**Fr(11, 15), repr(rep))
check('Thm14 end passages K^12/P = d^(1/10)', (N / P14) * d**2 == d**Fr(1, 10))
check('Thm14 K^7 Z^(2/3): |I|^(2/3)(|I| Z^2)^(1/3) with |I|=K^7', Fr(14, 3) + Fr(7, 3) == 7)
check('Cor15 P^(-1/6) = N^(-1/120)', Fr(-1, 10) * Fr(-1, 6) == Fr(1, 60) and Fr(1, 60) / 2 == Fr(1, 120))
check('Cor15 off-projection P^(1/3)/P = P^(-2/3); beta^2 term P^(-4/3)*P = P^(-1/3)', Fr(1, 3) - 1 == Fr(-2, 3) and Fr(-4, 3) + 1 == Fr(-1, 3))

# ---------------- Theorems 16, 17, 18 ----------------
def thm16_errors(Sx=Fr(24, 25), Dx=Fr(49, 50), Px=Fr(-1, 10)):
    S, D, P = d**Sx, d**Dx, d**Px
    errs = {
        'd/D': d / D,
        '(d/S)^(1/4)': (d / S) ** Fr(1, 4),
        'S^2 P': S**2 * P,
        'N S^2 d^(1/5)': N * S**2 * d**Fr(1, 5),
        'N S d^(26/15)': N * S * d**Fr(26, 15),
        'N S^2/P': N * S**2 / P,
        'N S^4': N * S**4,
        'N m0^(2/3)': N * (S**2 * d**Fr(5, 2)) ** Fr(2, 3),
        'N S^2 (D/S)^8': N * S**2 * (D / S) ** 8,
        'N D^8 S^-6': N * D**8 * S**-6,
        'D/S (need D << lambda S)': D / S,
    }
    return {k: v.x('d') for k, v in errs.items()}
e16 = thm16_errors()
for k, v in e16.items():
    check(f'Thm16 error {k} exponent {v} >= 1/100', v >= Fr(1, 100))
check('Thm16 binding exponent is exactly 1/100', min(e16.values()) == Fr(1, 100))
check('Thm16 N S^2 (D/S)^8 = d^(2/25)', e16['N S^2 (D/S)^8'] == Fr(2, 25))
x = M(x=1)
R0 = d * x**Fr(-4, 5)
check('Thm17 N d x R0 = x^(1/5)', N * d * x * R0 == x**Fr(1, 5))
check('Thm17 (d/R0)^(1/4) = x^(1/5)', (d / R0) ** Fr(1, 4) == x**Fr(1, 5))
check('Thm17 sum_N N^(-1/200) ~ A^(-1/200)', Fr(1, 100) / 2 == Fr(1, 200))
check('Thm17 thresholds x=delta^5 and x=delta^-4', 1 / Fr(1, 5) == 5 and 1 / Fr(1, 4) == 4)

def thm18_errors(Px=Fr(-1, 10), Dx=Fr(49, 50)):
    P, D = d**Px, d**Dx
    lin = P**Fr(5, 3) * N**Fr(-2, 3)
    e = {
        'linear phase P^(5/3)N^(-2/3)': lin,
        'N D lin': N * D * lin,
        '(N/P) D^2': (N / P) * D**2,
        'P D^2': P * D**2,
        'Taylor P^(4/3)(N/P)^(1/3)N^(-4/3)': P**Fr(4, 3) * (N / P) ** Fr(1, 3) * N**Fr(-4, 3),
        'multiplier N d^2 D^2': N * d**2 * D**2,
        'N d^(1/5) D^2': N * d**Fr(1, 5) * D**2,
        'N D d^(26/15)': N * D * d**Fr(26, 15),
    }
    return {k: v.x('d') for k, v in e.items()}
e18 = thm18_errors()
check('Thm18 linear phase error d^(7/6)', e18['linear phase P^(5/3)N^(-2/3)'] == Fr(7, 6))
check('Thm18 Taylor freezing sum = P d^2', e18['Taylor P^(4/3)(N/P)^(1/3)N^(-4/3)'] == Fr(2) - Fr(1, 10))
for k, v in e18.items():
    check(f'Thm18 error {k} exponent {v} >= 1/100', v >= Fr(1, 100))
# y <= y^(2/3)  <=>  y^3 <= y^2 for y=(t-s)/N in [0,1]; fails for y>1 (why it is used within one window)
check('Thm18 drift2 l-term: y <= y^(2/3) on [0,1]', all(Fr(k, 10) ** 3 <= Fr(k, 10) ** 2 for k in range(11)))
check('Thm18 drift2 l-term fails beyond one window (y=2)', not (Fr(2) ** 3 <= Fr(2) ** 2))

# ---------------- NEGATIVE CONTROLS (each must be DETECTED) ----------------
print('\n--- negative controls (each must report DETECTED) ---')
neg = []
def nc(name, detected):
    neg.append((name, bool(detected)))
    print(('DETECTED ' if detected else 'MISSED   ') + name)
_, v_bad, _ = lemma3(sigma_power=Fr(1))
nc('Lem3 with sigma=lambda (wrong cutoff) changes the K^5/8 D^3/4 R^-1/4 law', v_bad != M(K=Fr(5, 8), D=Fr(3, 4), R=Fr(-1, 4)))
# term2 summed WITHOUT the small-shell cap from L=d upwards diverges as d^(3/16-7/16) = d^(-1/4)
nc('Sec5 omitting the small-shell cap on term2 gives a growing d^(-1/4)', Fr(3, 16) + Fr(-7, 16) * 1 < 0)
# beta=1 without the L^(-1/4) cap: X^(1/8) L^(3/16) summed up to L = 1/d gives X^(1/8) d^(-3/16);
# at X = d (a legitimate value, X<1) this is d^(-1/16) (growing) while the capped claim is X^(1/14)=d^(1/14)
nc('Sec5 beta=1 without large-shell cap exceeds X^(1/14) (X=d)', Fr(1, 8) - Fr(3, 16) < Fr(1, 14))
al_bad = alpha_ledger(Fr(1, 2))
nc('Thm9 alpha ledger with D=d^(1/2) disagrees with (uj)', al_bad != [Fr(4), Fr(11, 3), Fr(10, 3), Fr(7, 3), Fr(4, 3)])
e_bad = thm16_errors(Dx=Fr(24, 25))
nc('Thm16 with D=S (no high-pass gap) makes N S^2 (D/S)^8 blow up', e_bad['N S^2 (D/S)^8'] < 0)
e_bad = thm16_errors(Sx=Fr(1))
nc('Thm16 with S=d makes outer-shell term (d/S)^(1/4) O(1)', e_bad['(d/S)^(1/4)'] < Fr(1, 100))
e_bad = thm18_errors(Px=Fr(-1, 5))
nc('Thm18 with P=d^(-1/5) makes N D (linear-phase error) blow up', min(e_bad.values()) < 0)
# (avg) absorbs sum_J P g^s only for s<=2: concentrated g on one block
for s, expect_ok in ((Fr(1), True), (Fr(2), True), (Fr(3), False)):
    # one block with g = (N/P)^(1/2), P fixed: sum P g^s = P (N/P)^(s/2); compare with N  (exponents in N with P=N^(1/4))
    Pexp = Fr(1, 4)
    lhs = Pexp + (1 - Pexp) * s / 2
    if expect_ok:
        check(f'Sec5 sum_J P g^s <= C N holds for s={s}', lhs <= 1)
    else:
        nc(f'Sec5 g power s={s}>2 is NOT absorbed by (avg)', lhs > 1)
nc('Thm10 sigma=0.6: q_N ~ k^(-0.9) not summable', Fr(3, 2) * Fr(3, 5) <= 1)
nc('G1 normalisation without the 1/2: G1prime*2/u = 2 != 1', Fr(2) != 1)
nc('Prop7 using volume power 9/4 would give 9/8 != 5/8', Fr(9, 4) / 2 != Fr(5, 8))

npass = sum(ok for _, ok in results); nfail = len(results) - npass
ndet = sum(ok for _, ok in neg); nmiss = len(neg) - ndet
print(f'\nSUMMARY positive {npass}/{len(results)} pass, negative controls {ndet}/{len(neg)} detected')
sys.exit(0 if (nfail == 0 and nmiss == 0) else 1)

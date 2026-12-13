"""Independent checks T1 (Abel symbol / moving endpoint) and T3 (Prop 6 algebra).

Written from my own derivations, not from the shipped verify/ scripts.
T1: b(t) = sqrt(pi) Gamma(-t-1/2)/Gamma(-t) is the coefficient of u^{t+1/2} in
    I(u) = int_u^delta z^t (z-u)^{-1/2} dz.  Exact identity via the lower-end series:
    I(u) = sum_i b_i u^i delta^{t+1/2-i}/(t+1/2-i)  -  u^{t+1/2} sum_i b_i/(t+1/2-i),
    b_i = C(2i,i)/4^i, so b(t) must equal -sum_i b_i/(t+1/2-i).  Also direct quadrature.
    Negative control: Gamma ratio without sqrt(pi) and with Gamma(-t+1/2).
T3: series inversion (X), B_1, B_2, B_r, B_{r+1}, quadratic coefficient j(j+1)/2,
    r = 1 inequality, pole witnesses, and a scan for real roots of (exclude) in (7/2, 6).
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
out = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

def bsym(t):
    return mp.sqrt(mp.pi) * mp.gamma(-t - mp.mpf(1) / 2) / mp.gamma(-t)

# ---------------- T1 -----------------
log("== T1 Abel symbol")
for t in [mp.mpf('0.37'), mp.mpf(4) + mp.sqrt(2) / 3, 2 * (mp.mpf(4) + mp.sqrt(2) / 3),
          mp.mpf('4.2') + mp.mpf('2.5'), mp.mpf('1.3')]:
    # lower-end series (Richardson-free: sum to many terms with tail ~ i^{-3/2}; use mp.nsum)
    ser = -mp.nsum(lambda i: mp.binomial(2 * i, i) / 4**i / (t + mp.mpf(1) / 2 - i), [0, mp.inf])
    log(f"t={mp.nstr(t,12)}  b(t)={mp.nstr(bsym(t),18)}  -sum b_i/(t+1/2-i)={mp.nstr(ser,18)}  "
        f"rel.diff={mp.nstr(abs(ser/bsym(t)-1),3)}")
# direct quadrature: I(u) - b(t) u^{t+1/2} should be analytic: compare with exact Taylor part
t = mp.mpf('1.3'); delta = mp.mpf('0.5')
def I(u):
    return mp.quad(lambda w: (u + w * w)**t * 2, [0, mp.sqrt(delta - u) / 4, mp.sqrt(delta - u)])  # z=u+w^2
def taylor(u, n=200):
    return mp.fsum(mp.binomial(2 * i, i) / 4**i * u**i * delta**(t + mp.mpf(1) / 2 - i) / (t + mp.mpf(1) / 2 - i)
                   for i in range(n))
for u in [mp.mpf('1e-2'), mp.mpf('1e-4'), mp.mpf('1e-6')]:
    frac = (I(u) - taylor(u)) / u**(t + mp.mpf(1) / 2)
    wrong1 = mp.gamma(-t - mp.mpf(1) / 2) / mp.gamma(-t)
    wrong2 = mp.sqrt(mp.pi) * mp.gamma(-t + mp.mpf(1) / 2) / mp.gamma(-t)
    log(f"u={mp.nstr(u,3)} quad coeff={mp.nstr(frac,15)} b(t)={mp.nstr(bsym(t),15)} "
        f"| controls: no-sqrt(pi)={mp.nstr(wrong1,8)}  Gamma(-t+1/2)={mp.nstr(wrong2,8)}")

# ---------------- T3 -----------------
log("== T3 Prop 6 algebra")
z, lam, mu, al, jj, g = sp.symbols('z lambda mu alpha j gamma', positive=True)
e = sp.symbols('e')  # bookkeeping for z^alpha, Z = z^alpha
# series inversion of F(x) = x + lam x^{1+al} + mu x^{1+2al}, write x = z(1 + A e + B e^2), e = z^al
A, B = sp.symbols('A B')
V = 1 + A * e + B * e**2
# F(zV) = zV + lam (zV)^{1+al} + mu (zV)^{1+2al}; (zV)^{1+al} = z e V^{1+al}
expr = V + lam * e * V**(1 + al) + mu * e**2 * V**(1 + 2 * al) - 1
ser = sp.series(expr, e, 0, 3).removeO()
sol = sp.solve([sp.expand(ser).coeff(e, 1), sp.expand(ser).coeff(e, 2)], [A, B], dict=True)[0]
log("X = z(1 + A z^a + B z^2a): A =", sp.simplify(sol[A]), " B =", sp.factor(sol[B]))
assert sp.simplify(sol[A] + lam) == 0
assert sp.simplify(sol[B] - ((1 + al) * lam**2 - mu)) == 0

# X'(z) coefficients and B_k for f = a x^j + b x^{al+j} + d x^{2al+j}
a_, b_, d_ = sp.symbols('a b d')
Xs = z * (1 - lam * e + ((1 + al) * lam**2 - mu) * e**2)  # e = z^al
# d/dz with e = z^al: dX/dz = (1 - (1+al) lam e + (1+2al)((1+al)lam^2-mu) e^2)
Xp = 1 - (1 + al) * lam * e + (1 + 2 * al) * ((1 + al) * lam**2 - mu) * e**2
def powX(p):  # X^p / z^p as series in e
    return sp.series((1 - lam * e + ((1 + al) * lam**2 - mu) * e**2)**p, e, 0, 3).removeO()
fX = a_ * powX(jj) + b_ * e * powX(al + jj) + d_ * e**2 * powX(2 * al + jj)  # times z^j
prod = sp.expand(sp.series(Xp * fX, e, 0, 3).removeO())
B1 = sp.simplify(prod.coeff(e, 1)); B2 = sp.simplify(prod.coeff(e, 2))
B1_paper = b_ - (jj + al + 1) * lam * a_
B2_paper = d_ - (jj + 2 * al + 1) * lam * b_ + (jj + 2 * al + 1) * ((jj + 2 * al + 2) / 2 * lam**2 - mu) * a_
log("B1 - paper:", sp.simplify(B1 - B1_paper), " B2 - paper:", sp.simplify(B2 - B2_paper))
# first case: f = b x^gamma + d x^{gamma+al}
fX1 = b_ * powX(g) + d_ * e * powX(g + al)
prod1 = sp.expand(sp.series(Xp * fX1, e, 0, 2).removeO())
log("first case B_r - b:", sp.simplify(prod1.coeff(e, 0) - b_),
    " B_{r+1} - paper:", sp.simplify(prod1.coeff(e, 1) - (d_ - (g + al + 1) * lam * b_)))
# quadratic coefficient (without R factors)
Xq = (jj + 2 * al + 1) * (jj + 2 * al + 2) / 2 - (jj + al + 1) * (2 * al + 1)
log("quadratic coefficient difference:", sp.factor(sp.expand(Xq)))
assert sp.expand(Xq - jj * (jj + 1) / 2) == 0
# full quadratic in lambda: R2 B2 - R1 B1 (1+2al)/(1+al)(kappa - (1+al) lambda), mu = kappa lambda
R1, R2, kap = sp.symbols('R1 R2 kappa')
eq = sp.expand((R2 * B2_paper - R1 * B1_paper * (1 + 2 * al) / (1 + al) * (kap - (1 + al) * lam)).subs(mu, kap * lam))
log("lambda^2 coefficient / a:", sp.factor(sp.simplify(eq.coeff(lam, 2) / a_)))

# b(t+1)/b(t) and the r = 1 inequality numerically over a fine alpha grid
def R(i, j, alpha):
    return bsym(i * alpha + j) / bsym(i * alpha)
mx = mp.mpf(0)
for k in range(1, 200):
    alpha = mp.mpf('3.5') + k * mp.mpf('2.5') / 200 + mp.mpf('1e-7')
    for j in range(1, 8):
        r1 = (2 * alpha + j + 1) * R(2, j, alpha) - (1 + 2 * alpha) * R(1, j, alpha)
        assert r1 > 0
        prodf = mp.fprod((alpha + l) / (alpha + l + mp.mpf(1) / 2) for l in range(1, j + 1))
        mx = max(mx, abs(R(1, j, alpha) / prodf - 1))
log("r=1 inequality holds on grid; max |R_1 - product formula| rel =", mp.nstr(mx, 3))

# scan (exclude) for r >= 2, q = r-1+2j in alpha in (3.5, 6): sign changes => countably many roots
log("== (exclude) root scan, alpha in (3.5,6), r=2..6, j=0..3")
def excl(alpha, r, j):
    q = r - 1 + 2 * j; gam = r * alpha + mp.mpf(q) / 2
    return (gam + alpha + 1) * bsym(gam + alpha) - r * (1 + 2 * alpha) * bsym(2 * alpha) / bsym(alpha) * bsym(gam)
roots = []
for r in range(2, 7):
    for j in range(0, 4):
        xs = [mp.mpf('3.5') + k * mp.mpf('2.5') / 4000 + mp.mpf('1.234e-6') for k in range(1, 4000)]
        vals = [excl(x, r, j) for x in xs]
        for x0, x1, v0, v1 in zip(xs, xs[1:], vals, vals[1:]):
            if mp.sign(v0) != mp.sign(v1):
                # distinguish root from pole: |values| small near a root
                try:
                    rt = mp.findroot(lambda x: excl(x, r, j), (x0, x1), solver='anderson')
                    if abs(excl(rt, r, j)) < mp.mpf('1e-20'):
                        roots.append((r, j, rt))
                except Exception:
                    pass
log("number of genuine roots found:", len(roots))
for r, j, rt in roots[:25]:
    log(f"  r={r} j={j} alpha={mp.nstr(rt,15)}  (k = alpha - 5/2 = {mp.nstr(rt-mp.mpf(5)/2,12)})")

# pole witnesses
for r in range(2, 9):
    a0 = mp.mpf(1) / (2 * (r + 1)) if r % 2 else mp.mpf(1) / (r + 1)
    j = 0; q = r - 1 + 2 * j; gam = r * a0 + mp.mpf(q) / 2
    lhs_arg = gam + a0
    rhs = r * (1 + 2 * a0) * bsym(2 * a0) / bsym(a0) * bsym(gam)
    log(f"witness r={r}: alpha={mp.nstr(a0,6)}, gamma+alpha+1/2={mp.nstr(lhs_arg+mp.mpf(1)/2,10)} (integer => pole), RHS={mp.nstr(rhs,8)}")

open(__file__.replace('.py', '.log'), 'w').write("\n".join(out) + "\n")

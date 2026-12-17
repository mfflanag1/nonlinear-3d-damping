"""continuous_work Proposition 11: exact stationary C^1-small perturbation A(E)+l B(E)
with zero spatial density, non-Lipschitz radial trace, and optimized-test pass.

Independent rebuild with a generic smooth D(u)=u+0.7u^2 (D(0)=0, D'(0)>0),
b1=0.5, gamma=0.75, B=t^{gamma-2} chi(t), J=I_{5/2}B, P=DJ, A=-(8/(3pi)) I_{1/2}P''.
Checks:
 (1) velocity integral 4 pi sqrt2 (I_{3/2}A + (4/3) D I_{5/2}B) == 0  (controls: 8/3, 2/3)
 (2) direct 3-D velocity quadrature of A + l B reproduces (1) (control: drop the l term)
 (3) beta identity I_{3/2}I_{1/2} = (pi/2) I_2 on a smooth test
 (4) A'(u) ~ -c u^{gamma-1}: log-slope -> gamma-1, negative sign
 (5) frozen comparison: sup|A - A(max(t,tau))| <= C tau^gamma, Lip <= C tau^{gamma-1}
 (6) gamma<=1/2 -> J' (hence gradient) unbounded; gamma>=1 -> A' constant integral diverges
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math, warnings
import numpy as np
from scipy.integrate import quad, IntegrationWarning
from scipy.interpolate import CubicSpline
from auditlib import claim, control, finish

warnings.simplefilter("ignore", IntegrationWarning)
b1 = 0.5


def sstep(x):
    return np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)


def chi(t):
    a = sstep((0.4 - t) / 0.2); b = sstep((t - 0.2) / 0.2)
    return np.where(t <= 0.2, 1.0, np.where(t >= 0.4, 0.0, a / (a + b + 1e-300)))


D = lambda u: u + 0.7 * u**2
D1 = lambda u: 1 + 1.4 * u
D2 = lambda u: 1.4


def Ia(h, a, u, top=b1):
    """int_u^top (t-u)^{a-1} h(t) dt, robust near small u (dyadic splitting)."""
    if u >= top:
        return 0.0
    tot = 0.0
    hi = min(2 * u if u > 0 else top, top)
    tot += quad(lambda t: float(h(t)), u, hi, weight="alg", wvar=(a - 1, 0), limit=200)[0]
    lo = hi
    while lo < top:
        hi = min(2 * lo, top)
        tot += quad(lambda t: (t - u)**(a - 1) * float(h(t)), lo, hi, limit=200)[0]
        lo = hi
    return tot


def build(gam):
    Bf = lambda t: t**(gam - 2) * chi(np.array(t)).item()
    grid = np.unique(np.concatenate([np.geomspace(1e-9, 0.05, 260), np.linspace(0.05, b1, 260)]))
    J = np.array([Ia(Bf, 2.5, u) for u in grid])
    J1 = np.array([-1.5 * Ia(Bf, 1.5, u) for u in grid])
    J2 = np.array([0.75 * Ia(Bf, 0.5, u) for u in grid])
    Ppp = D2(grid) * J + 2 * D1(grid) * J1 + D(grid) * J2
    return grid, Bf, J, J1, J2, Ppp


gam = 0.75
grid, Bf, J, J1, J2, Ppp = build(gam)
Pspl = CubicSpline(np.concatenate([[0.0], grid]), np.concatenate([[Ppp[0]], Ppp]))
claim("P'' bounded near 0 (gamma=0.75)", np.all(np.isfinite(Ppp)) and np.max(np.abs(Ppp)) < 1e3, f"max|P''|={np.max(np.abs(Ppp)):.3f}")
claim("P, P' vanish at the upper endpoint (J=J'=0 for u>=0.4)", abs(J[-1]) < 1e-12 and abs(J1[-1]) < 1e-12)

Agrid = np.array([-(8 / (3 * math.pi)) * Ia(lambda t: Pspl(t), 0.5, u) for u in grid])
Aspl = CubicSpline(grid, Agrid)
test_u = np.array([1e-4, 1e-3, 0.01, 0.05, 0.1, 0.2, 0.3, 0.38])
res, scale, res_bad1, res_bad2 = [], [], [], []
for u in test_u:
    IA = Ia(lambda t: Aspl(t), 1.5, u)
    IB = Ia(Bf, 2.5, u)
    res.append(IA + (4 / 3) * D(u) * IB); scale.append(abs((4 / 3) * D(u) * IB) + 1e-300)
    res_bad1.append(IA * (math.pi) + (4 / 3) * D(u) * IB)        # coefficient 8/3 instead of 8/(3pi)
    res_bad2.append(IA + (2 / 3) * D(u) * IB)                    # l-average 2/3 instead of 4/3
smax = max(scale)          # normalise by the sup: at u=0.38 the l-term itself is ~1e-11 (edge of supp B)
rel = np.max(np.abs(res)) / smax
for u_, r_, s_ in zip(test_u, res, scale):
    print(f"  u={u_:.1e} residual={r_:.3e} l-term={s_:.3e}")
claim("P11 zero spatial density: I_{3/2}A + (4/3) D I_{5/2}B = 0", rel < 1e-6, f"max |residual|/sup l-term={rel:.2e}")
control("P11 with coefficient 8/3 in A", np.max(np.abs(res_bad1)) / smax < 1e-6)
control("P11 with l-average (2/3) r^2 (t-u)", np.max(np.abs(res_bad2)) / smax < 1e-6)

# (2) direct 3-D velocity quadrature at a few u: int dV [A(u+v^2/2) + D(u) v^2 (1-mu^2) B(u+v^2/2)]
def direct(u, with_l=True):
    vmax = math.sqrt(2 * (b1 - u))
    fA = lambda v: 4 * math.pi * v * v * float(Aspl(u + v * v / 2))
    fB = lambda v: 2 * math.pi * v * v * D(u) * v * v * (4 / 3) * Bf(u + v * v / 2)
    tot = quad(fA, 0, vmax, limit=400)[0]
    if with_l:
        tot += quad(fB, 0, vmax, limit=400, points=[math.sqrt(2 * max(0.2 - u, 0)), math.sqrt(2 * max(0.4 - u, 0))])[0]
    return tot


dres = [direct(u) for u in (0.05, 0.1, 0.2)]
dscale = [quad(lambda v: 2 * math.pi * v**4 * D(u) * (4 / 3) * Bf(u + v * v / 2), 0, math.sqrt(2 * (b1 - u)), limit=400)[0] for u in (0.05, 0.1, 0.2)]
claim("P11 direct velocity quadrature of A + l B gives zero density", max(abs(x) / s for x, s in zip(dres, dscale)) < 3e-3,
      f"rel={max(abs(x)/s for x,s in zip(dres,dscale)):.2e}")
control("P11 density without the l B(E) term vanishes", max(abs(direct(u, False)) / s for u, s in zip((0.05, 0.1, 0.2), dscale)) < 3e-3)

# (3) beta identity on a smooth test vanishing to 2nd order at b1
Ptest = lambda t: (b1 - t)**3 * (1 + t)**2
Ptest2 = lambda t: 6 * (b1 - t) * (1 + t)**2 - 12 * (b1 - t)**2 * (1 + t) + 2 * (b1 - t)**3
ok = True
for u in (0.0, 0.1, 0.3):
    inner = lambda s: Ia(Ptest2, 0.5, s)
    lhs = Ia(inner, 1.5, u)
    ok &= abs(lhs - (math.pi / 2) * Ptest(u)) < 1e-6
claim("beta identity I_{3/2} I_{1/2} P'' = (pi/2) P when P(b1)=P'(b1)=0", ok)

# (4) non-Lipschitz endpoint of A
us = np.geomspace(1e-7, 1e-3, 9)
Aval = np.array([-(8 / (3 * math.pi)) * Ia(lambda t: Pspl(t), 0.5, u) for u in us])
dA = np.diff(Aval) / np.diff(us); um = np.sqrt(us[1:] * us[:-1])
slope = np.polyfit(np.log(um), np.log(np.abs(dA)), 1)[0]
claim("P11 A'(u) ~ -c u^{gamma-1}: negative, log-slope ~ gamma-1 = -0.25", np.all(dA < 0) and abs(slope - (gam - 1)) < 0.06, f"slope={slope:.4f}")
claim("P11 A continuous at 0 (bounded values)", np.all(np.isfinite(Aval)) and np.ptp(Aval) < 1.0, f"A(1e-7..1e-3) range={np.ptp(Aval):.4e}")

# (5) frozen comparison (optimized test)
tts = np.geomspace(1e-9, 0.05, 50)
At = np.array([-(8 / (3 * math.pi)) * Ia(lambda t: Pspl(t), 0.5, u) for u in tts])
taus, errs = [], []
for j in range(40, 200, 8):          # tau = 2^{-j/8} in (1e-8, 0.04): inside the tabulated range
    tau = 2.0**(-j / 8)
    Atau = np.interp(tau, tts, At)
    taus.append(tau); errs.append(np.max(np.abs(At[tts < tau] - Atau)))
taus, errs = np.array(taus), np.array(errs)
rg_ = errs / taus**gam; rl_ = errs / taus
print("  err/tau^gamma:", np.array2string(rg_, precision=2, max_line_width=200))
fit = np.polyfit(np.log(taus), np.log(errs), 1)[0]
claim("P11 frozen comparison: sup_{t<tau}|A(t)-A(tau)| ~ tau^gamma (log-slope, ratio bounded)",
      abs(fit - gam) < 0.06 and rg_.max() / rg_.min() < 2.0, f"slope={fit:.4f}, err/tau^gamma in [{rg_.min():.2f},{rg_.max():.2f}]")
control("P11 frozen comparison is Lipschitz: err/tau bounded (max/min < 2)", rl_.max() / rl_.min() < 2.0,
        f"err/tau in [{rl_.min():.2f},{rl_.max():.3g}]")

# (6) gamma range controls
def J1_growth(g):
    Bg = lambda t: t**(g - 2) * chi(np.array(t)).item()
    return abs(Ia(Bg, 1.5, 1e-10)) / abs(Ia(Bg, 1.5, 1e-3))


claim("gamma=0.75: J'(u) bounded as u->0 (ratio u=1e-10 vs 1e-3 ~ 1)", J1_growth(0.75) < 1.5, f"{J1_growth(0.75):.3f}")
control("gamma=0.4: J'(u) bounded as u->0", J1_growth(0.4) < 1.5, f"{J1_growth(0.4):.3f}")
def kern(g, Y):   # int_2^Y (y-1)^{-1/2} y^{g-3/2} dy in log variable (tail of A' constant)
    f = lambda s: math.exp(s) * (math.exp(s) - 1)**-0.5 * math.exp(s * (g - 1.5))
    return quad(f, math.log(2), math.log(Y), limit=400)[0]


claim("gamma=0.75: A' constant int_1^inf (y-1)^{-1/2} y^{gamma-3/2} dy converges", kern(0.75, 1e12) - kern(0.75, 1e6) < 0.2 * kern(0.75, 1e6),
      f"{kern(0.75,1e6):.4f} -> {kern(0.75,1e12):.4f}")
control("gamma=1.1: same constant converges", kern(1.1, 1e12) - kern(1.1, 1e6) < 0.2 * kern(1.1, 1e6),
        f"{kern(1.1,1e6):.4f} -> {kern(1.1,1e12):.4f}")
finish("t06 Proposition 11 stationary example")

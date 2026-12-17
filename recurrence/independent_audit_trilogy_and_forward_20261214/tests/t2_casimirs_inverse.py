"""T2: casimirs Lemma 2 (inverse, l.198-237) + Lemma 3 (rank weights (rank), l.353-368) + excess sign (l.155-159, 625-635).
Independent self-consistent radial solver for f_{G,V} = G(sigma_V(v^2/2 + V)), sigma_V = vol_{V*}^{-1} o vol_V.
Checks: (i) exact equimeasurability (M = int G dmu for the *nonlinear* solution),
(ii) first variations dM, dH, dJ_p against the claimed weights 1, U*(0)+t, p G*^{p-1},
(iii) lambda* dJ_{p*} = e* dM - dH.  Controls: wrong energy weight; law WITHOUT sigma_V."""
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, gl, report, summary

k = 2.0; P = Poly(k); n = P.n; A = P.A; e0 = P.e0
Rb = 2.5 * P.R; d = 1 + 0.3 * abs(e0)
Nr = 3201; r = np.linspace(0, Rb, Nr); hr = r[1] - r[0]
Vstar = np.where(r <= P.R, 1 - P.y(r), 1 - e0 - P.M / np.maximum(r, 1e-9)); Vstar[0] = 0.0
Nt = 2401; tg = np.linspace(0, d, Nt)
cvol = 16 * np.pi**2 * 2**1.5 / 3
wr = np.full(Nr, hr); wr[0] = wr[-1] = hr / 2            # trapezoid in r
def vol(V):
    X = np.maximum(tg[:, None] - V[None, :], 0.0)**1.5
    return cvol * (X * (r**2 * wr)[None, :]).sum(1)
volstar = vol(Vstar); c3 = np.cbrt(volstar)
sx, sw = np.polynomial.legendre.leggauss(80)
def bump(t, a, b):
    x = (t - a) / (b - a); out = np.zeros_like(t); I = (x > 0) & (x < 1)
    out[I] = np.exp(-1.0 / (x[I] * (1 - x[I])) + 4.0); return out
def Gfun(theta):
    return lambda t: A * np.maximum(1 - t, 0.0)**k + theta * A * bump(np.asarray(t, float), 0.55, 0.9)
def cumtrap(f):
    return np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * hr)])
def solve(G, use_sigma=True, iters=400, tol=1e-13):
    V = Vstar.copy()
    for it in range(iters):
        if use_sigma:
            cv = np.cbrt(vol(V)); sig = np.interp(cv, c3, tg)
            law = lambda t: G(np.interp(t, tg, sig))
        else:
            law = G
        # v2 fix: integrate only up to the edge of the law's support (law = 0 where sigma >= 1), so the
        # integrand has no interior kink
        tedge = np.interp(1.0, sig, tg) if use_sigma else 1.0
        smax = np.sqrt(np.maximum(tedge - V, 0.0))
        s = 0.5 * smax[:, None] * (sx[None, :] + 1); w = 0.5 * smax[:, None] * sw[None, :]
        Gv = law(np.minimum(V[:, None] + s**2, d))
        S = 16 * np.pi**2 * np.sqrt(2) * (Gv * 2 * s**2 * w).sum(1)          # 4 pi rho
        Kd = 16 * np.pi**2 * np.sqrt(2) * (Gv * 2 * s**4 * w).sum(1)         # kinetic density / r^2 weight
        m = cumtrap(S * r**2)
        q = np.zeros(Nr); q[1:] = m[1:] / r[1:]**2
        Vn = cumtrap(q)
        err = np.abs(Vn - V).max(); V = Vn
        if err < tol: break
    M = m[-1]
    Kin = (Kd * r**2 * wr).sum()
    q2 = np.zeros(Nr); q2[1:] = m[1:]**2 / r[1:]**2
    Pot = -0.5 * ((q2 * wr).sum() + M**2 / Rb)
    return dict(V=V, M=M, H=Kin + Pot, it=it, err=err, S=S)

# stellar measure d mu = d vol_{V*}(t): use exact derivative vol' = (3/2) cvol int r^2 (t-V*)^{1/2}
dmu = 1.5 * cvol * (np.sqrt(np.maximum(tg[:, None] - Vstar[None, :], 0.0)) * (r**2 * wr)[None, :]).sum(1)
wt = np.full(Nt, tg[1] - tg[0]); wt[0] = wt[-1] = (tg[1] - tg[0]) / 2
def layer(fun): return (fun * dmu * wt).sum()

base = solve(Gfun(0.0))
report('solver reproduces the polytrope (V=V*, M)', np.abs(base['V'] - Vstar).max() < 5e-5 and abs(base['M'] - P.M) < 5e-5,
       f"max|V-V*|={np.abs(base['V']-Vstar).max():.1e} M={base['M']:.7f} LE M={P.M:.7f} iters={base['it']}")
report('4 pi rho = y^n with A=1/(16 pi^2 sqrt2 B(3/2,k+1))', np.abs(base['S'] - P.rho4pi(r)).max() < 5e-5, f"max diff={np.abs(base['S']-P.rho4pi(r)).max():.1e}")

th = 0.01   # v2 fix: v1 used 0.25, comparable to the law itself (law even went negative)
plus, minus = solve(Gfun(th)), solve(Gfun(-th))
g = A * bump(tg, 0.55, 0.9); Gs = A * np.maximum(1 - tg, 0)**k
# (i) exact equimeasurability on the nonlinear solution
Mlay = layer(Gs + th * g)
report('nonzero response (V moved)', np.abs(plus['V'] - base['V']).max() > 1e-4, f"max|V_theta - V_0|={np.abs(plus['V']-base['V']).max():.3e}")
report('mass of nonlinear solution = int G dmu (equimeasurable law)', abs((plus['M'] - base['M']) - th * layer(g)) < 1e-6, f"solver M(theta)-M(0)={plus['M']-base['M']:.9f} theta*int g dmu={th*layer(g):.9f}")
# (ii) first variations
dM = (plus['M'] - minus['M']) / (2 * th); dH = (plus['H'] - minus['H']) / (2 * th)
pM = layer(g); pH = layer((e0 - 1 + tg) * g)
report('dM = int g dmu', abs(dM - pM) < 1e-4 * abs(pM), f'FD={dM:.8f} pred={pM:.8f}')
report('dH = int (U*(0)+t) g dmu  [response term drops]', abs(dH - pH) < 2e-3 * abs(pH), f'FD={dH:.8f} pred={pH:.8f} rel={abs(dH-pH)/abs(pH):.1e}')
pHw = layer(tg * g)
report('control: energy weight t (without U*(0))', abs(dH - pHw) < 2e-3 * abs(pH), f'FD={dH:.6f} wrong={pHw:.6f}', control=True)
report('control: energy weight with flipped sign', abs(dH + pH) < 2e-3 * abs(pH), f'FD={dH:.6f} wrong={-pH:.6f}', control=True)
# (iii) excess identity: lambda* dJ_{p*} = e* dM - dH, lambda* = A^{-1/k}/p*
ps = 1 + 1 / k; lam = A**(-1 / k) / ps
dJ = layer(ps * Gs**(1 / k) * g)
report('lambda* dJ_p* = e* dM - dH', abs(lam * dJ - (e0 * dM - dH)) < 3e-3 * abs(lam * dJ), f'lhs={lam*dJ:.8f} rhs={e0*dM-dH:.8f}')
report('control: lambda* dJ_p* = e* dM + dH', abs(lam * dJ - (e0 * dM + dH)) < 3e-3 * abs(lam * dJ), f'lhs={lam*dJ:.6f} wrong rhs={e0*dM+dH:.6f}', control=True)
# sign of the excess in Theorem 1: primary mass change -m0<0 at dH=0 gives J-J* = |e*| m0/lambda* > 0
report('excess sign: dM=-m0, dH=0 => dJ = |e*| m0/lambda* > 0', (e0 * (-1.0)) / lam > 0, f'e*={e0:.4f} lambda*={lam:.4f}')
# CONTROL: same law WITHOUT sigma_V (fixed function of relative energy): mass is not int G dmu, weights fail
pl2, mi2 = solve(Gfun(th), use_sigma=False), solve(Gfun(-th), use_sigma=False)
dM2 = (pl2['M'] - mi2['M']) / (2 * th); dH2 = (pl2['H'] - mi2['H']) / (2 * th)
report('control: no-sigma law has dM = int g dmu', abs(dM2 - pM) < 1e-3 * abs(pM), f'FD={dM2:.6f} pred={pM:.6f}', control=True)
report('control: no-sigma law has dH = int E g dmu', abs(dH2 - pH) < 2e-3 * abs(pH), f'FD={dH2:.6f} pred={pH:.6f}', control=True)
# second-order smallness of the combination (used for (excess) with o(delta)):
comb = lambda s: lam * layer((Gs + s * g)**ps) - e0 * layer(Gs + s * g)
c0 = comb(0) + base['H']; cp = comb(th) + plus['H']; cm = comb(-th) + minus['H']
report('lambda*J - e*M + H is stationary at the star (first order vanishes)', abs(cp - cm) / (2 * th) < 3e-3 * abs(pH), f'd/dtheta={(cp-cm)/(2*th):.2e} second diff={(cp+cm-2*c0)/th**2:.3e}')
summary()

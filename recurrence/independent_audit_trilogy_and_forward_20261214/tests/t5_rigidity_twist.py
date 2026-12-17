"""T5: current_rigidity Section 2 (l.191-289) and identities used in Sections 7-10.
(a) Milne-variable inequalities (milne) l.215-217 along the whole Lane-Emden interior for several k;
(b) sign of (sB)'''' (l.246-250) by the paper's closed form AND by an independent finite difference;
(c) strict radial twist H_E > 0 by direct period quadrature, including plunging (j->0), near-circular and
    vacuum-reaching orbits;  control: harmonic potential (isochronous) must be rejected;
(d) action variation (vary) l.929-934: d_tau I = (V0(r) - mean V0)/Omega at a fixed phase point; control without the mean;
(e) edge scalings (edge) l.1075-1081 and W_r(r_+) ~ sqrt(I), D = sqrt(I)/lambda bounded (Lemma 11, l.1706-1712)."""
import numpy as np, sys
from scipy.optimize import brentq
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, gl, report, summary

def period_action(Ufun, E, j, rlo, rhi, N=400):
    """radial period T and action I = (1/pi) int sqrt(2(E-W)) dr between simple turns, via r = r- + (r+-r-) sin^2(th/2)."""
    Wf = lambda r: Ufun(r) + j * j / (2 * r * r)
    f = lambda r: E - Wf(r)
    # locate minimum of W then the two roots
    rr = np.geomspace(max(rlo, 1e-6), rhi, 20000); ww = Wf(rr); i0 = np.argmin(ww)   # v2: geometric grid (v1 linear grid missed small orbits)
    if ww[i0] >= E: return np.nan, np.nan, np.nan, np.nan
    rm_ = brentq(f, rlo, rr[i0], xtol=1e-14) if f(rlo) < 0 else rlo
    rp_ = brentq(f, rr[i0], rhi, xtol=1e-14)
    th, w = gl(0, np.pi, N)
    r = rm_ + (rp_ - rm_) * np.sin(th / 2)**2
    dr = 0.5 * (rp_ - rm_) * np.sin(th)
    v = np.sqrt(np.maximum(2 * f(r), 1e-300))
    return 2 * np.sum(w * dr / v), np.sum(w * dr * v) / np.pi, rm_, rp_

for k in (1.05, 1.5, 2.0, 3.0, 3.45):
    P = Poly(k); n = P.n; z = 1 / n
    # v2: start at 0.02 R; v1 started at r=1e-3 where the three quantities vanish to O(r^4) and my ODE output
    # has only ~1e-9 absolute accuracy (spurious -4e-9). The centre is checked separately by series below.
    r = np.linspace(0.02 * P.R, P.R * (1 - 1e-6), 4000)
    y = P.y(r); M = P.m(r)
    g = M / r; m = r**3 * y**n / M; t = n * g / np.maximum(y, 1e-300); w = (1 - z) * t
    I = y > 1e-9
    c1 = (t - 5 * (3 - m) / 3)[I]; c2 = (m * t)[I]; c3 = (m * t * (m + 6 - w) + 3 * (3 - m))[I]
    report(f'k={k}: (milne) t>5(3-m)/3, mt<5, mt(m+6-w)+3(3-m)>0', c1.min() > 0 and c2.max() < 5 and c3.min() > 0 and (m[I].min() > 0) and (m[I].max() < 3),
           f'min(t-5(3-m)/3)={c1.min():.2e}, max(mt)={c2.max():.4f}, min third={c3.min():.3e}, m in ({m[I].min():.3f},{m[I].max():.4f})')
    # centre by series: y=1-r^2/6+n r^4/120, M=r^3/3-n r^5/30+..., so X=t-5(3-m)/3 = c r^4 with c>0 iff n<5
    import sympy as sp
    rs, ns = sp.symbols('r n', positive=True)
    ys = 1 - rs**2/6 + ns*rs**4/120 - ns*(8*ns-5)*rs**6/15120
    Ms = -rs**2*sp.diff(ys, rs); ms = rs**3*sp.series(ys**ns, rs, 0, 6).removeO()/Ms; ts = ns*(Ms/rs)/ys
    Xs = sp.series(sp.simplify(ts - 5*(3-ms)/3), rs, 0, 5).removeO()
    c4 = sp.simplify(Xs.coeff(rs, 4)).subs(ns, n)
    report(f'k={k}: centre series: t-5(3-m)/3 = c r^4 with c>0', float(c4) > 0 and sp.simplify(Xs.coeff(rs, 2)) == 0, f'c={float(c4):.5f} (r^2 coefficient cancels exactly)')
    report(f'k={k}: control "mt<3" (too strong a bound)', c2.max() < 3, f'max(mt)={c2.max():.4f}', control=True)
    # (b) (sB)'''' <0 : closed form and independent FD of s*B(s), B = 2 s U(sqrt s)
    s = r**2
    closed = -g * (m * t * (m + 6 - w) + 3 * (3 - m)) / (8 * s**2)
    sg = np.linspace(0.3**2, (0.8 * P.R)**2, 60); h = 2e-2
    sB = lambda q: q * 2 * q * P.U(np.sqrt(q))
    fd4 = (sB(sg - 2 * h) - 4 * sB(sg - h) + 6 * sB(sg) - 4 * sB(sg + h) + sB(sg + 2 * h)) / h**4
    cl = np.interp(sg, s, closed)
    report(f'k={k}: (sB)\'\'\'\'<0 and closed form matches finite differences', closed[I].max() < 0 and np.abs(fd4 - cl).max() < 2e-3 * np.abs(cl).max(), f'max closed={closed[I].max():.3e}, FD rel dev={np.abs(fd4-cl).max()/np.abs(cl).max():.1e}')
    # (c) H_E > 0
    Uf = lambda q: P.U(np.maximum(q, 1e-12))
    worst = np.inf; cnt = 0
    for ra in np.array([0.15, 0.4, 0.8, 0.98, 1.3, 2.5]) * P.R:        # apocentres (inside and in vacuum)
        jc = np.sqrt(ra * float(P.m(ra)))                              # circular j at ra
        for fr in (1e-3, 0.05, 0.3, 0.7, 0.95, 0.999):                 # j from plunging to nearly circular
            j = fr * jc; E = float(Uf(ra)) + j * j / (2 * ra * ra)
            dE = 1e-4 * abs(E)
            Tp = period_action(Uf, E + dE, j, 1e-9, 60 * P.R)[0]; Tm = period_action(Uf, E - dE, j, 1e-9, 60 * P.R)[0]
            T0 = period_action(Uf, E, j, 1e-9, 60 * P.R)[0]
            if np.isnan(Tp + Tm): continue
            worst = min(worst, (Tp - Tm) / (2 * dE) * abs(E) / T0); cnt += 1
    report(f'k={k}: strict twist dT/dE > 0 on {cnt} orbits (plunging/circular/vacuum)', worst > 0, f'min E dlogT/dE = {worst:.4f}')
    if k == 2.0:
        # vacuum check: frequency (-2E)^{3/2}/M
        ra = 3 * P.R; j = 0.9 * np.sqrt(ra * P.M); E = -P.M / ra + j * j / (2 * ra * ra)
        rperi = brentq(lambda q: E + P.M / q - j * j / (2 * q * q), 1e-3, ra * 0.999)
        if rperi > P.R:
            T0 = period_action(Uf, E, j, 1e-9, 60 * P.R)[0]
            report('vacuum orbit: Omega = (-2E)^{3/2}/M', abs(2 * np.pi / T0 - (-2 * E)**1.5 / P.M) < 1e-8, f'{2*np.pi/T0:.10f} vs {(-2*E)**1.5/P.M:.10f}')
        # control: isochronous harmonic potential must NOT show strict twist
        Uh = lambda q: 0.5 * np.asarray(q, float)**2
        E, j = 1.3, 0.4
        Tp = period_action(Uh, E * 1.01, j, 1e-9, 10)[0]; Tm = period_action(Uh, E * 0.99, j, 1e-9, 10)[0]
        report('control: harmonic potential has strict twist', abs(Tp - Tm) > 1e-8, f'T(E+)-T(E-)={Tp-Tm:.1e}', control=True)
        # (d) action variation at a fixed phase point
        V0 = lambda q: 0.03 * np.exp(-((np.asarray(q, float) - 0.5 * P.R) / (0.3 * P.R))**2)
        r0, w0, j = 0.55 * P.R, 0.21, 0.35
        def act(tau):
            Ut = lambda q: Uf(q) + tau * V0(q)
            E = 0.5 * w0**2 + float(Ut(r0)) + j * j / (2 * r0 * r0)
            return period_action(Ut, E, j, 1e-9, 60 * P.R)
        h = 1e-4; dI = (act(h)[1] - act(-h)[1]) / (2 * h)
        T0, I0, rm_, rp_ = act(0.0)
        th, wq = gl(0, np.pi, 400); rr = rm_ + (rp_ - rm_) * np.sin(th / 2)**2; drr = 0.5 * (rp_ - rm_) * np.sin(th)
        E0 = 0.5 * w0**2 + float(Uf(r0)) + j * j / (2 * r0 * r0)
        vv = np.sqrt(2 * (E0 - Uf(rr) - j * j / (2 * rr * rr)))
        mean = 2 * np.sum(wq * drr / vv * V0(rr)) / T0
        pred = (float(V0(r0)) - mean) * T0 / (2 * np.pi)
        report('(vary): d_tau I = (V0(r) - orbit mean)/Omega', abs(dI - pred) < 1e-5 * abs(pred) + 1e-9, f'FD={dI:.9f} pred={pred:.9f}')
        report('control: (vary) without subtracting the mean', abs(dI - float(V0(r0)) * T0 / (2 * np.pi)) < 1e-3 * abs(pred), f'FD={dI:.6f} wrong={float(V0(r0))*T0/(2*np.pi):.6f}', control=True)
        # (e) edge scalings near circles: I ~ (r+^2-rc^2)^2/r+^2, W_r(r+) ~ sqrt(I)
        rat1, rat2 = [], []
        for rc in (0.05, 0.3, 1.0, 2.0):
            jc = np.sqrt(rc * float(P.m(rc)))
            for eps in (0.02, 0.1, 0.4):
                rp = rc * (1 + eps); E = float(Uf(rp)) + jc * jc / (2 * rp * rp)
                T0, I0, a_, b_ = period_action(Uf, E, jc, 1e-9, 60 * P.R)
                Wr = float(P.dU(rp)) - jc * jc / rp**3
                rat1.append(I0 / ((rp**2 - rc**2)**2 / rp**2)); rat2.append(Wr / np.sqrt(I0))
        report('(edge): I comparable to (r+^2-rc^2)^2/r+^2 over 2 decades of radius and amplitude', max(rat1) / min(rat1) < 30, f'ratio range [{min(rat1):.3f},{max(rat1):.3f}]')
        report('Lemma 11: W_r(r+) comparable to sqrt(I)', max(rat2) / min(rat2) < 30, f'ratio range [{min(rat2):.3f},{max(rat2):.3f}]')
summary()

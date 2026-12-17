"""T3: stability/paper/main.tex. (a) spectrum of the compact response K (l.102-116): eigenvalue 1 on translations,
kappa = ||K restricted to T-perp|| in (0,1); (b) Lemma 1 expansion L(U*+h) = H* + <h,(I-K)h>/(8 pi) (l.161-167);
(c) the sharp coefficient algebra (l.253-261, 338-349).
Decomposition used (auditor's own): for degree l>=1 harmonics Pi h = 0, so K_l = (-Delta_l)^{-1} n y^{n-1};
for l=0, <h,Kg> = 4pi int p*(h-Pi h)(g-Pi g) with Pi = energy-shell average."""
import numpy as np, sys, sympy as sp
from scipy.linalg import eigh
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, report, summary

def forms(P, N=1400):
    """FEM (piecewise linear) on [0,R]; exterior harmonic tail folded into a boundary term (l+1) R h(R)^2."""
    R = P.R; x = np.linspace(0, R, N + 1); h = R / N
    xm = 0.5 * (x[1:] + x[:-1])
    def stiff(l):
        S = np.zeros((N + 1, N + 1))
        for i in range(N):
            # 2-point Gauss on each cell
            for gx, gw in ((-1 / np.sqrt(3), 1.0), (1 / np.sqrt(3), 1.0)):
                rr = xm[i] + 0.5 * h * gx; w = 0.5 * h * gw
                p0, p1 = (x[i + 1] - rr) / h, (rr - x[i]) / h
                d0, d1 = -1 / h, 1 / h
                B = np.array([[d0 * d0, d0 * d1], [d1 * d0, d1 * d1]]) * rr**2 + l * (l + 1) * np.array([[p0 * p0, p0 * p1], [p1 * p0, p1 * p1]])
                S[i:i + 2, i:i + 2] += w * B
        S[N, N] += (l + 1) * R
        return S
    def mass(wfun):
        Mm = np.zeros((N + 1, N + 1))
        for i in range(N):
            for gx in (-np.sqrt(0.6), 0.0, np.sqrt(0.6)):
                gw = 5 / 9 if gx != 0 else 8 / 9
                rr = xm[i] + 0.5 * h * gx; w = 0.5 * h * gw
                p0, p1 = (x[i + 1] - rr) / h, (rr - x[i]) / h
                Mm[i:i + 2, i:i + 2] += w * wfun(rr) * rr**2 * np.array([[p0 * p0, p0 * p1], [p1 * p0, p1 * p1]])
        return Mm
    return x, stiff, mass

for k in (1.5, 2.0, 3.0):
    P = Poly(k); n = P.n; A = P.A
    x, stiff, mass = forms(P)
    chi = lambda rr: n * float(P.y(rr))**(n - 1)                    # 4 pi * int p* dv
    Mchi = mass(chi)
    top = {}
    for l in (1, 2, 3):
        S = stiff(l); idx = slice(1, None)                           # h(0)=0 for l>=1
        ev = eigh(Mchi[idx, idx], S[idx, idx], eigvals_only=True)
        top[l] = ev[::-1][:3]
    report(f'k={k}: l=1 top eigenvalue = 1 (translations dU*)', abs(top[1][0] - 1) < 2e-4, f'mu1={top[1][0]:.6f}')
    # radial sector with the energy-shell projector
    NE = 900; yy = P.y(x)                                           # E - U = y - s, s = e0 - E in (0,1)
    sE = (np.arange(NE) + 0.5) / NE                                 # s = e0 - E
    hx = x[1] - x[0]; wx = np.full(len(x), hx); wx[0] = wx[-1] = hx / 2
    W = 4 * np.pi * np.sqrt(2) * np.sqrt(np.maximum(yy[None, :] - sE[:, None], 0.0))   # velocity coarea density
    a = W * (x**2 * wx)[None, :]                                    # a_E[i]
    Nn = a.sum(1)
    pst = k * A * sE**(k - 1)
    Proj = 4 * np.pi * (a.T * (pst / Nn / NE)) @ a
    # consistency of the nodal projector with chi: sum_E p* a_E = chi r^2 w /(4pi)*... check
    chk = 4 * np.pi * (a * (pst / NE)[:, None]).sum(0)
    ref = np.array([chi(r) for r in x]) * x**2 * wx
    report(f'k={k}: 4pi int p* dv = n y^(n-1) (quadrature consistency)', np.abs(chk - ref).max() < 3e-3 * ref.max(), f'max rel dev={np.abs(chk-ref).max()/ref.max():.1e}')
    S0 = stiff(0)
    Krad = Mchi - Proj
    ev0 = eigh(Krad, S0, eigvals_only=True)[::-1]
    ev0_noPi = eigh(Mchi, S0, eigvals_only=True)[::-1]
    kap = max(ev0[0], top[1][1], top[2][0], top[3][0])
    report(f'k={k}: 0 < kappa < 1', 0 < kap < 1, f'radial top={ev0[0]:.5f}, l=1 second={top[1][1]:.5f}, l=2 top={top[2][0]:.5f}, l=3 top={top[3][0]:.5f} => kappa={kap:.5f}')
    report(f'k={k}: radial form >= 0', ev0[-1] > -1e-6, f'min radial eig={ev0[-1]:.2e}')
    report(f'k={k}: control: kappa<1 WITHOUT the energy projector (radial)', ev0_noPi[0] < 1, f'radial top without Pi={ev0_noPi[0]:.5f}', control=True)
    report(f'k={k}: control: l=1 top eigenvalue != 1', abs(top[1][0] - 1) > 1e-2, f'mu1={top[1][0]:.6f}', control=True)

    if k == 2.0:
        # (b) Lemma 1 for a radial test h (compact, smooth): second difference of L(U*+lam h)
        R = P.R; e0 = P.e0
        NR = 6000; rg = np.linspace(0, 1.6 * R, NR + 1); hr = rg[1] - rg[0]; wr = np.full(NR + 1, hr); wr[0] = wr[-1] = hr / 2
        Us = P.U(np.maximum(rg, 1e-9)); Us[0] = e0 - 1
        hfun = np.exp(-((rg - 0.45 * R) / (0.22 * R))**2) * (rg < 1.5 * R)
        dh = np.gradient(hfun, hr)
        cA = (4 * np.pi / 3) * 2**1.5 * 4 * np.pi
        NEg = 3000
        def Lfun(lam):
            Wp = Us + lam * hfun
            Eg = np.linspace(Wp.min(), e0 + 0.06, NEg)
            AW = cA * (np.maximum(Eg[:, None] - Wp[None, :], 0.0)**1.5 * (rg**2 * wr)[None, :]).sum(1)
            Est = np.linspace(Us.min(), e0 + 0.08, NEg)
            As = cA * (np.maximum(Est[:, None] - Us[None, :], 0.0)**1.5 * (rg**2 * wr)[None, :]).sum(1)
            estar = np.interp(np.cbrt(AW), np.cbrt(As), Est)        # q_{U*}(A_W(E))
            fsh = A * np.maximum(e0 - estar, 0.0)**k                # f*^#(s) at s = A_W(E)
            # int q_W(s) f#(s) ds = int E fsh dA_W = -int (int_0^E ... ) by parts: use dA_W via gradient in cbrt variable
            dA = np.gradient(AW, Eg)
            part = np.trapz(Eg * fsh * dA, Eg)
            m_ = np.cumsum(P.rho4pi(np.maximum(rg, 1e-9)) * rg**2 * wr)
            gradU = np.zeros_like(rg); gradU[1:] = P.dU(rg[1:])
            field = np.trapz((gradU + lam * dh)**2 * rg**2, rg) * 4 * np.pi + 4 * np.pi * P.M**2 / rg[-1]
            return part + field / (8 * np.pi)
        lam = 0.03
        L0, Lp, Lm = Lfun(0), Lfun(lam), Lfun(-lam)
        second = (Lp + Lm - 2 * L0) / lam**2
        # predicted: (1/(4 pi)) <h,(I-K)h>, <h,h> = 4pi int h'^2 r^2, <h,Kh> = 4pi * (radial form)
        hh = np.interp(x, rg, hfun)
        Dhh = 4 * np.pi * np.trapz(dh**2 * rg**2, rg)
        Khh = 4 * np.pi * hh @ (Krad @ hh); Khh_noPi = 4 * np.pi * hh @ (Mchi @ hh)
        pred = (Dhh - Khh) / (4 * np.pi); predno = (Dhh - Khh_noPi) / (4 * np.pi)
        first = (Lp - Lm) / (2 * lam)
        report('Lemma 1: first variation of L vanishes', abs(first) < 2e-3 * abs(Dhh / (4 * np.pi)), f'dL/dlam={first:.2e}')
        report('Lemma 1: second variation = <h,(I-K)h>/(4 pi)', abs(second - pred) < 0.02 * abs(pred), f'FD={second:.5f} pred={pred:.5f} (<h,h>/4pi={Dhh/(4*np.pi):.5f}, <h,Kh>/4pi={Khh/(4*np.pi):.5f})')
        report('control: second variation with K lacking the projector', abs(second - predno) < 0.02 * abs(pred), f'FD={second:.5f} wrong={predno:.5f}', control=True)
        report('control: second variation without K at all', abs(second - Dhh / (4 * np.pi)) < 0.02 * abs(pred), f'FD={second:.5f} wrong={Dhh/(4*np.pi):.5f}', control=True)

# (c) algebra of the sharp coefficient
al, ka = sp.symbols('alpha kappa', positive=True)
expr = al**2 * (1 - ka) - (al - 1)**2
best = sp.solve(sp.diff(expr, al), al)[0]
report('optimal amplification alpha = 1/kappa, value 1/kappa - 1', sp.simplify(best - 1 / ka) == 0 and sp.simplify(expr.subs(al, best) - (1 / ka - 1)) == 0, f'alpha*={best}, value={sp.simplify(expr.subs(al, best))}')
report('paper numerator (1-kappa)kappa^-2 - (kappa^-1 - 1)^2 = kappa^-1 - 1', sp.simplify((1 - ka) / ka**2 - (1 / ka - 1)**2 - (1 / ka - 1)) == 0, 'symbolic identity')
# eigenvector endpoint: ratio ||Kh||^2/(<h,Kh>-||Kh||^2) = kappa/(1-kappa) and joint inequality is saturated
ratio = ka**2 / (ka - ka**2)
report('force endpoint saturates (1/kappa - 1) d^2/(8 pi) = omega a z^2 B', sp.simplify((1 / ka - 1) * ratio - 1) == 0, f'ratio={sp.simplify(ratio)}')
report('control: un-amplified test W=U_f (alpha=1) gives the sharp coefficient', sp.simplify(expr.subs(al, 1) - (1 / ka - 1)) == 0, f'alpha=1 value={sp.simplify(expr.subs(al,1))}', control=True)
summary()

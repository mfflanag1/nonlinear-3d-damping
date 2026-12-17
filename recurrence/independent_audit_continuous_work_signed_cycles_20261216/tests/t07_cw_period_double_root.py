"""continuous_work Theorems 15-16: radial period regularity at the double root and
frequency monotonicity, on the k=2 polytrope, in turning-point coordinates
a = r_-^2, b = r_+^2, B(a) = 2 a U(sqrt a):
   2E = B[a,b],  l = a B[a,b] - B(a),  T(a,b) = int_0^pi dtheta / sqrt(B[a,s(theta),b]),
   s = a(1+cos)/2 + b(1-cos)/2,  d(E,l)/d(a,b) = (1/2) B[a,a,b] B[a,b,b] (a-b).
Second divided differences by Hermite-Genocchi from the smooth B'' (no differencing noise).
Claims: formula == direct radial quadrature; circular limit; Jacobian; T_E, T_l bounded at
a=b (while d r_+/dE ~ 1/(b-a) blows up: control); d_(1,1) x <= -c < 0 on the confined
triangle 0<=a<=b<=R*^2 (control: harmonic core, B'''=0, gives 0).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import numpy as np
from scipy.integrate import quad
from auditlib import claim, control, finish
from polytrope import Polytrope

P = Polytrope(k=2.0, ngrid=20001)
R2 = P.Rs**2
print(f"polytrope M={P.M:.6f} R*={P.Rs:.6f} R*^2={R2:.4f}")

gx, gw = np.polynomial.legendre.leggauss(20)
gx = 0.5 * (gx + 1); gw = 0.5 * gw
U_, V_ = np.meshgrid(gx, gx, indexing="ij"); W_ = np.outer(gw, gw)
uu = U_.ravel(); vv = (1 - U_).ravel() * V_.ravel(); ww = ((1 - U_) * W_).ravel()   # collapsed triangle rule
tx, tw = np.polynomial.legendre.leggauss(64)
th = 0.5 * math.pi * (tx + 1); thw = 0.5 * math.pi * tw
cth = np.cos(th)


def dd2(B2f, x0, x1, x2):
    """B[x0,x1,x2] = int_simplex B''; x1 may be an array."""
    x1 = np.atleast_1d(x1)
    pts = (1 - uu - vv)[None, :] * x0 + uu[None, :] * x1[:, None] + vv[None, :] * x2
    return (B2f(pts.ravel()).reshape(pts.shape) * ww[None, :]).sum(1)


def T_and_grad(B2f, B3f, a, b):
    s = a * (1 + cth) / 2 + b * (1 - cth) / 2
    pts = (1 - uu - vv)[None, :] * a + uu[None, :] * s[:, None] + vv[None, :] * b
    Bv = (B2f(pts.ravel()).reshape(pts.shape) * ww).sum(1)
    B3v = B3f(pts.ravel()).reshape(pts.shape)
    dpa = (1 - uu - vv)[None, :] + uu[None, :] * ((1 + cth) / 2)[:, None]
    dpb = uu[None, :] * ((1 - cth) / 2)[:, None] + vv[None, :]
    Ba = (B3v * dpa * ww).sum(1); Bb = (B3v * dpb * ww).sum(1)
    T = np.sum(thw / np.sqrt(Bv))
    Ta = np.sum(thw * (-0.5) * Bv**-1.5 * Ba); Tb = np.sum(thw * (-0.5) * Bv**-1.5 * Bb)
    return T, Ta, Tb


def EL(a, b):
    Bab = (P.B(b)[0] - P.B(a)[0]) / (b - a)
    return 0.5 * Bab, a * Bab - P.B(a)[0]


# 1. formula vs direct radial quadrature --------------------------------------
Uf = lambda r: P.B(r * r)[0] / (2 * r * r)
ok = True; worst = 0.0
for a, b in ((0.0, 20.0), (1.0, 30.0), (5.0, 60.0), (10.0, 80.0), (2.0, 3.0)):
    E, ell = EL(a, b)
    rm, rp = math.sqrt(a), math.sqrt(b)
    g = lambda ph: 2 * (rp - rm) * math.sin(ph) * math.cos(ph) / math.sqrt(max(2 * (E - Uf(rm + (rp - rm) * math.sin(ph)**2)) - ell / (rm + (rp - rm) * math.sin(ph)**2)**2, 1e-300))
    Td = 2 * quad(g, 0, math.pi / 2, limit=400, epsabs=1e-13, epsrel=1e-12)[0]
    Tf = T_and_grad(P.B2, P.B3, a, b)[0]
    worst = max(worst, abs(Td - Tf) / Td)
    ok &= abs(E - (Uf(rp) + ell / (2 * b))) < 1e-9 and (a == 0 or abs(E - (Uf(rm) + ell / (2 * a))) < 1e-9)
claim("T(a,b) = int dtheta/sqrt(B[a,s,b]) equals direct 2 int dr/|w|", worst < 1e-6, f"max rel diff={worst:.2e}")
claim("secant parametrisation: V_l(r_+-) = E with 2E=B[a,b], l=aB[a,b]-B(a)", ok)

# 2. circular limit -------------------------------------------------------------
ok = True
for a in (0.5, 5.0, 40.0, 85.0):
    Tc = T_and_grad(P.B2, P.B3, a, a)[0]
    ok &= abs(Tc - math.pi * math.sqrt(2) / math.sqrt(P.B2(a)[0])) < 1e-10 * Tc
claim("circular limit T(a,a) = 2 pi/kappa = pi sqrt2/sqrt(B''(a))", ok)

# 3. Jacobian -------------------------------------------------------------------
ok = True
for a, b in ((1.0, 4.0), (10.0, 50.0), (30.0, 31.0)):
    h = 1e-5
    Ea1, la1 = EL(a + h, b); Ea0, la0 = EL(a - h, b)
    Eb1, lb1 = EL(a, b + h); Eb0, lb0 = EL(a, b - h)
    det = ((Ea1 - Ea0) * (lb1 - lb0) - (Eb1 - Eb0) * (la1 - la0)) / (4 * h * h)
    form = 0.5 * dd2(P.B2, a, a, b)[0] * dd2(P.B2, a, b, b)[0] * (a - b)
    ok &= abs(det - form) < 1e-5 * abs(form)
claim("d(E,l)/d(a,b) = (1/2) B[a,a,b] B[a,b,b] (a-b)", ok)

# 4. regularity at the double root ---------------------------------------------
for a0 in (2.0, 30.0, 80.0):
    TE, TL, rpE = [], [], []
    deltas = a0 * np.geomspace(1e-1, 1e-7, 13)
    for d in deltas:
        a, b = a0, a0 + d
        T, Ta, Tb = T_and_grad(P.B2, P.B3, a, b)
        Baab, Babb = dd2(P.B2, a, a, b)[0], dd2(P.B2, a, b, b)[0]
        J = np.array([[0.5 * Baab, 0.5 * Babb], [b * Baab, a * Babb]])   # rows E, l ; cols a, b
        TEl = np.linalg.solve(J.T, np.array([Ta, Tb]))
        Jinv = np.linalg.inv(J)                                             # d(a,b)/d(E,l)
        TE.append(TEl[0]); TL.append(TEl[1]); rpE.append(abs(Jinv[1, 0]))
    TE, TL, rpE = map(np.array, (TE, TL, rpE))
    print(f"a0={a0}: T_E {TE[0]:.5f}->{TE[-1]:.5f}, T_l {TL[0]:.6f}->{TL[-1]:.6f}, |db/dE| {rpE[0]:.3g}->{rpE[-1]:.3g}")
    # O(b-a) convergence: successive differences contract (~10^{-1/2} per half-decade step)
    contr = lambda X: np.all(np.abs(np.diff(X)[4:]) <= 0.5 * np.abs(np.diff(X)[3:-1]) + 1e-12 * np.abs(X[-1]))
    claim(f"T_E, T_l bounded and Cauchy-convergent (O(b-a)) as b-a -> 0 (a={a0})",
          contr(TE) and contr(TL) and np.max(np.abs(TE)) <= 1.2 * abs(TE[-1]) and np.all(np.isfinite(TE)),
          f"|T_E(1e-7)-T_E(3e-7)|={abs(TE[-1]-TE[-2]):.2e}")
    control(f"individual turning point derivative db/dE bounded as b-a -> 0 (a={a0})", rpE[-1] / rpE[0] < 10, f"growth={rpE[-1]/rpE[0]:.3g}")


# 5. frequency monotonicity on the confined triangle -----------------------------
def dx11(B2f, B3f, a, b):
    T, Ta, Tb = T_and_grad(B2f, B3f, a, b)
    return -2 * math.pi * (Ta + Tb) / T**2


grid = np.linspace(0, R2, 25)
vals = [dx11(P.B2, P.B3, a, b) for i, a in enumerate(grid) for b in grid[i:]]
claim("d_(1,1) x <= -c < 0 on 0<=a<=b<=R*^2 (B'''<0)", max(vals) < 0, f"max d_(1,1)x={max(vals):.4e}, min={min(vals):.4e}")
gext = np.linspace(R2, 30 * R2, 8)
vext = [dx11(P.B2, P.B3, a, b) for a in (0.0, R2 / 2, R2) for b in gext]
claim("d_(1,1) x < 0 also for orbits reaching the Kepler exterior", max(vext) < 0, f"max={max(vext):.3e}")
omega2 = 1.0                                        # harmonic core: U = Uc + omega^2 r^2/2, B = 2a Uc + omega^2 a^2
B2h = lambda a: np.full_like(np.asarray(a, float), 2 * omega2)
B3h = lambda a: np.zeros_like(np.asarray(a, float))
vh = [dx11(B2h, B3h, a, b) for i, a in enumerate(grid) for b in grid[i:]]
control("same strict bound -c<0 for a harmonic core (B'''=0)", max(vh) < -1e-6, f"max={max(vh):.2e}")
finish("t07 period regularity at the double root and frequency monotonicity")

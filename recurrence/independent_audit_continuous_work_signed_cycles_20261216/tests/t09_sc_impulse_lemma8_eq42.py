"""signed_cycles Lemma 8 (straight-line impulse) and (42) (positive derivative), in physical space.

Psi = -exp(-|Y|^2/2) (radial, Hessian = I at 0), Phi = |D| Psi, B(tau,X) = int h(u) grad Phi(X - tau u) du.
G(X,V) = int_R V.B(tau, X + tau V) dtau = int du h(u) int dtau V.grad Phi(X + tau (V-u)).
Line integral (closed form, checked below against tau-quadrature with Phi' from Dawson's function):
   int_R V.grad Phi(X + tau w) dtau = (3 pi/2) (V.X_perp) 1F1(5/2; 2; -rho^2/2) / |w|,
   X_perp = X - (X.w^)w^, rho = |X_perp|.
Lemma 8: |V| < u_- => G(X,V) = c0 V.grad Psi(X), c0 = 4 pi^2 int h0(r) r dr   (control |V| inside the annulus)
(42):     probe faster than the signed annulus h1 (int h1 u^2 = 0):
          d/dbeta G(beta V, V)|_0 = 4 pi^2 v^{-1} int h1 u^4 du > 0
          (controls: isotropic Lemma 8 constant c0 v^2; reversed h1 sign)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import numpy as np
from scipy.special import dawsn, hyp1f1
from auditlib import claim, control, finish

SQ = math.sqrt(2 / math.pi)      # Phi(r) = -SQ * I2(r)/r for Psi = -exp(-r^2/2)


def dPhi(r):
    r = np.asarray(r, float)
    x = r / math.sqrt(2)
    F = dawsn(x)
    I2 = (2 * x - (4 * x * x - 2) * F) / math.sqrt(2)
    I2p = 0.5 * (2 - 8 * x * F - (4 * x * x - 2) * (1 - 2 * x * F))
    near = -SQ * (I2p / r - I2 / r**2)
    # r > 20: the closed form cancels catastrophically; use the asymptotic series from
    # F(x) ~ sum (2k-1)!!/(2^{k+1} x^{2k+1}):  Phi = SQ (2 r^-4 + 12 r^-6 + 90 r^-8 + 840 r^-10 + ...)
    far = SQ * (-8 * r**-5.0 - 72 * r**-7.0 - 720 * r**-9.0 - 8400 * r**-11.0)
    return np.where(r > 20, far, near)


def line_closed(X, V, w):
    wn = np.linalg.norm(w, axis=-1, keepdims=True); wh = w / wn
    Xw = (X * wh).sum(-1); Vw = (V * wh).sum(-1)
    VXp = (V * X).sum(-1) - Xw * Vw
    rho2 = (X * X).sum(-1) - Xw**2
    return 1.5 * math.pi * VXp * hyp1f1(2.5, 2.0, -np.maximum(rho2, 0) / 2) / wn[..., 0]


def line_quad(X, V, w, n=2000):
    wn = np.linalg.norm(w); ts = -np.dot(X, w) / wn**2; lam = 1.5 / wn
    psi, pw = np.polynomial.legendre.leggauss(n)
    psi = psi * math.pi / 2; pw = pw * math.pi / 2
    tau = ts + lam * np.tan(psi); jac = lam / np.cos(psi)**2
    Y = X[None, :] + tau[:, None] * w[None, :]
    r = np.linalg.norm(Y, axis=1)
    g = dPhi(r) * (Y @ V) / r
    return np.sum(pw * jac * g)


# 0. sanity: Phi from Dawson integrates the Fourier definition; closed form vs tau-quadrature
rg = np.random.default_rng(8)
worst = 0.0
for _ in range(8):
    X = rg.normal(size=3); V = rg.normal(size=3); w = rg.normal(size=3) * 1.5
    if np.linalg.norm(X - np.dot(X, w) / np.dot(w, w) * w) < 0.2:
        continue
    a = line_quad(X, V, w); b = line_closed(X[None], V[None], w[None])[0]
    worst = max(worst, abs(a - b) / (abs(b) + 1e-12))
claim("closed-form line integral of V.grad Phi equals tau-quadrature (Dawson Phi')", worst < 1e-8, f"max rel diff={worst:.2e}")
# large-r tail of Phi: Phi ~ +C r^-4 (since |D| of a negative bump), i.e. integrable force along lines
claim("Phi' decays like r^-5", abs(dPhi(40.0) / dPhi(80.0) - 32) < 0.5, f"ratio={dPhi(40.0)/dPhi(80.0):.3f}")
rs_ = np.array([15.0, 18.0, 20.0])
x_ = rs_ / math.sqrt(2); F_ = dawsn(x_)
nearv = -SQ * (0.5 * (2 - 8 * x_ * F_ - (4 * x_**2 - 2) * (1 - 2 * x_ * F_)) / rs_ - ((2 * x_ - (4 * x_**2 - 2) * F_) / math.sqrt(2)) / rs_**2)
farv = SQ * (-8 * rs_**-5.0 - 72 * rs_**-7.0 - 720 * rs_**-9.0 - 8400 * rs_**-11.0)
claim("Dawson closed form and asymptotic series for Phi' agree at the switch (r=15..20)", np.max(np.abs(nearv / farv - 1)) < 1e-5,
      f"max rel diff={np.max(np.abs(nearv/farv-1)):.2e}")


def bump(x, a, b):
    t = (x - a) / (b - a)
    out = np.zeros_like(x)
    m = (t > 0) & (t < 1)
    out[m] = np.exp(-1 / (t[m] * (1 - t[m])))
    return out


def make_quad(nr, a, b, nt=48, nphi=48, splits=()):
    gx, gw = np.polynomial.legendre.leggauss(nr)
    edges = [a, *splits, b]
    r = np.concatenate([lo + (hi - lo) * (gx + 1) / 2 for lo, hi in zip(edges[:-1], edges[1:])])
    rw = np.concatenate([gw * (hi - lo) / 2 for lo, hi in zip(edges[:-1], edges[1:])])
    ct, cw = np.polynomial.legendre.leggauss(nt)
    ph = 2 * math.pi * np.arange(nphi) / nphi; pw = np.full(nphi, 2 * math.pi / nphi)
    R, C, P = np.meshgrid(r, ct, ph, indexing="ij")
    W = rw[:, None, None] * cw[None, :, None] * pw[None, None, :] * R**2
    S = np.sqrt(1 - C**2)
    U = np.stack([R * S * np.cos(P), R * S * np.sin(P), R * C], -1).reshape(-1, 3)
    return U, W.ravel(), R.ravel()


def G(X, V, U, W, hvals):
    w = V[None, :] - U
    return np.sum(W * hvals * line_closed(X[None, :], V[None, :], w))


# 1. Lemma 8 ---------------------------------------------------------------------
um, up = 1.2, 2.0
U0, W0, R0 = make_quad(40, um, up)
h0 = bump(R0, um, up)
rr = np.linspace(um, up, 200001)
c0 = 4 * math.pi**2 * np.trapezoid(bump(rr, um, up) * rr, rr)
worst = 0.0
for vmag in (0.3, 0.8, 1.1):
    for _ in range(3):
        V = rg.normal(size=3); V *= vmag / np.linalg.norm(V)
        X = rg.normal(size=3) * 0.8
        lhs = G(X, V, U0, W0, h0)
        rhs = c0 * np.dot(V, X) * math.exp(-np.dot(X, X) / 2)       # V.grad Psi, Psi=-e^{-r^2/2}
        worst = max(worst, abs(lhs - rhs) / (abs(rhs) + 1e-3 * c0))
claim("Lemma 8: int V.B0(tau,X+tau V) dtau = c0 V.grad Psi(X), |V|<u_-", worst < 1e-5, f"max rel err={worst:.2e}, c0={c0:.5f}")
bad = 0.0
for _ in range(3):
    V = rg.normal(size=3); V *= 1.6 / np.linalg.norm(V)
    X = rg.normal(size=3) * 0.8
    lhs = G(X, V, U0, W0, h0); rhs = c0 * np.dot(V, X) * math.exp(-np.dot(X, X) / 2)
    bad = max(bad, abs(lhs - rhs) / (abs(rhs) + 1e-3 * c0))
control("Lemma 8 identity for |V|=1.6 inside the speed annulus", bad < 1e-5, f"max rel err={bad:.3f}")

# 2. (42) --------------------------------------------------------------------------
a1, m1, b1 = 0.6, 0.8, 1.0
gq, gqw = np.polynomial.legendre.leggauss(200)       # 1-D radial moments by split Gauss (bumps meet at m1)
rr = np.concatenate([lo + (hi - lo) * (gq + 1) / 2 for lo, hi in ((a1, m1), (m1, b1))])
rw = np.concatenate([gqw * (hi - lo) / 2 for lo, hi in ((a1, m1), (m1, b1))])
bp, bm = bump(rr, m1, b1), bump(rr, a1, m1)
kap = np.sum(rw * bp * rr**2) / np.sum(rw * bm * rr**2)
h1 = lambda x: bump(x, m1, b1) - kap * bump(x, a1, m1)
H2 = np.sum(rw * h1(rr) * rr**2); H4 = np.sum(rw * h1(rr) * rr**4); H1 = np.sum(rw * h1(rr) * rr)
claim("h1: int h1 u^2 = 0 (zero density) and int h1 u^4 > 0", abs(H2) < 1e-14 and H4 > 0, f"H2={H2:.1e}, H4={H4:.4e}")
quads = {res: make_quad(res, a1, b1, nt=res + 8, nphi=res + 8, splits=(m1,)) for res in (32, 48)}
for v in (1.1, 1.3, 1.6):
    V = np.array([0.3, -0.5, 0.8]); V *= v / np.linalg.norm(V)
    beta = 1e-4
    dn = {}
    for res, (U1, W1, R1) in quads.items():
        S = lambda b: G(b * V, V, U1, W1, h1(R1))
        dn[res] = (S(beta) - S(-beta)) / (2 * beta)
    d_num = dn[48]
    pred = 4 * math.pi**2 * H4 / v
    claim(f"(42) d/dbeta (I+ + I-)|0 = 4 pi^2 v^-1 int h1 u^4 > 0 (v={v})", abs(d_num - pred) < 1e-6 * abs(pred) and d_num > 0,
          f"numeric(32)={dn[32]:.10e}, numeric(48)={d_num:.10e}, predicted={pred:.10e}")
    U1, W1, R1 = quads[48]; h1v = h1(R1)
    S = lambda b: G(b * V, V, U1, W1, h1v)
    claim(f"(42) I+ + I- vanishes at beta=0 (v={v})", abs(S(0.0)) < 1e-14)
    control(f"(42) derivative equals the isotropic Lemma 8 value c0 v^2 with h1 (v={v})", abs(d_num - 4 * math.pi**2 * H1 * v * v) < 1e-3 * abs(pred),
            f"c0 v^2={4*math.pi**2*H1*v*v:.4e}")
    Srev = lambda b: G(b * V, V, U1, W1, -h1v)
    control(f"(42) positive derivative with h1 reversed (negative at the higher speeds) (v={v})", (Srev(beta) - Srev(-beta)) / (2 * beta) > 0)
finish("t09 signed_cycles Lemma 8 impulse and (42) derivative")

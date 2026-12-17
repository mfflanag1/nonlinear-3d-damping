"""Periodic solutions with a static force (example for the condition at the centre).
Part 1 (exact algebra): Gamma_tau = |grad_x x grad_w|^2 [ (1-s)^6 Re(e^{2 i m tau} (z.z)^m) ], s = |x|^2+|w|^2 < 1, z = x+iw.
  (i) d/dtau Gamma + w.grad_x Gamma - x.grad_w Gamma = 0,  (ii) Gamma is invariant under rotations,  (iii) int Gamma dw = 0 for every x,  (iv) not constant in tau.
Part 2 (numerics): f = phi(E)+e^2 theta(L^2/e^2) chi(E) with theta(s) = s has constant density where U = U(0)+om^2 r^2/2; chi from the Abel equation."""
import numpy as np
from sympy import QQ
from sympy.polys.rings import ring
from math import factorial
from scipy.special import beta, gamma as Gam
R_, x1, x2, x3, w1, w2, w3, c, s = ring('x1,x2,x3,w1,w2,w3,c,s', QQ)              # c = cos tau, s = sin tau
X, W = (x1, x2, x3), (w1, w2, w3)
def red(p):                                                                          # s^2 -> 1-c^2
    out = R_.zero
    for mon, co in p.terms():
        j = mon[7]; out += R_.from_dict({mon[:7]+(j % 2,): co})*(1-c**2)**(j//2)
    return out
def curl2(h):
    tot = R_.zero
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3; C = lambda g: g.diff(X[j]).diff(W[k])-g.diff(X[k]).diff(W[j]); tot += C(C(h))
    return tot
def ball(p):                                                                         # int over |w|^2 < 1-x1^2 at x = (x1,0,0); result: {(power of x1, power of rho, c, s): coefficient}/(4 pi)
    df = lambda n: 1 if n <= 0 else n*df(n-2); out = {}
    for (a1, a2, a3, b1, b2, b3, cc, ss), co in p.terms():
        if a2 or a3 or b1 % 2 or b2 % 2 or b3 % 2: continue
        d = b1+b2+b3; v = co*QQ(df(b1-1)*df(b2-1)*df(b3-1), df(d+1))/(d+3); out[(a1, d+3, cc, ss)] = out.get((a1, d+3, cc, ss), 0)+v
    # rho^2 = 1-x1^2; all powers of rho are odd: factor rho^3 out
    res = {}
    from math import comb
    for (a, r, cc, ss), v in out.items():
        n = (r-3)//2
        for i in range(n+1): key = (a+2*i, cc, ss); res[key] = res.get(key, 0)+v*comb(n, i)*(-1)**i
    return {k: v for k, v in res.items() if v}
for m in (1, 2):
    re, im = x1**2+x2**2+x3**2-w1**2-w2**2-w3**2, 2*(x1*w1+x2*w2+x3*w3); e = (R_.one, R_.zero)
    for _ in range(m):                                                              # ((c+is)^2 (re+i im))^m
        u, v = (c**2-s**2)*re-2*c*s*im, (c**2-s**2)*im+2*c*s*re; e = (e[0]*u-e[1]*v, e[0]*v+e[1]*u)
    eta = (1-sum((y**2 for y in X+W), R_.zero))**6; G = red(curl2(eta*red(e[0])))
    dt = red(G.diff(c)*(-s)+G.diff(s)*c); tr = red(dt+sum((W[i]*G.diff(X[i])-X[i]*G.diff(W[i]) for i in range(3)), R_.zero))
    rot = X[0]*G.diff(X[1])-X[1]*G.diff(X[0])+W[0]*G.diff(W[1])-W[1]*G.diff(W[0])
    print(f"m={m}: Gamma has {len(G)} terms; transport residual {'0' if not tr else 'NOT 0'}; rotation residual {'0' if not rot else 'NOT 0'}; density {'0' if not ball(G) else 'NOT 0'};",
          f"d/dtau Gamma {'0' if not dt else 'not 0'}; control: density of eta Re(..) itself {'0' if not ball(red(eta*red(e[0]))) else 'not 0'}")
for k in (1.1, 1.5, 2.5, 3.2):
    n = k+1.5; cn = 4*np.pi*np.sqrt(2)*beta(1.5, k+1); om2 = 4*np.pi*cn/3; Us = -.5                        # E_c = 0, U(0) = -1
    h = lambda U: om2*cn*(1-(-U)**n)/(2*(U+1)); U = -1+.1*(1-np.cos(np.linspace(1e-3, np.pi, 200)))/2; p = np.arange(2, 16)
    sc = Us+1; V = ((Us-U)/sc)[:, None]**(p+2.5); co = np.linalg.lstsq(V, h(U), rcond=1e-15)[0]                 # h = sum co ((U*-U)/sc)^(p+5/2) near the centre
    d = co*Gam(p+3.5)/Gam(p+1)/Gam(2.5)/(8*np.pi/3*2**1.5*sc**2.5)                                          # chi = sum d ((U*-E)/sc)_+^p
    chi = lambda E: sum(dd*np.maximum((Us-E)/sc, 0)**q for dd, q in zip(d, p))
    r = np.linspace(.01, np.sqrt(.2/om2), 9); Ur = -1+om2*r**2/2; xg, wg = np.polynomial.legendre.leggauss(200); rho = []
    for rr, u in zip(r, Ur):
        v0 = np.sqrt(-2*u); v = .5*v0*(xg+1); a = (.5*v0*wg*4*np.pi*v**2*(-u-v*v/2)**k).sum()
        v1 = np.sqrt(2*(Us-u)); v = .5*v1*(xg+1); rho.append(a+rr**2*(.5*v1*wg*8*np.pi/3*v**4*chi(u+v*v/2)).sum())
    print(f"k={k}: density in the core / rho0(0) - 1: max {abs(np.array(rho)/cn-1).max():.1e} (without the correction {abs((-Ur)**n-1).max():.1e})")

#!/usr/bin/env python3
"""Door 1 screen. Radial (l=0) Birman-Schwinger number c(lambda) of Lane-Emden polytropes.

Units: U=-theta, E0=0, Laplacian U = theta^n = 4 pi rho, n=k+3/2, f0=a(-E)_+^k.
c(lambda) = top eigenvalue of
   A_ij = 8 pi^2 int dE int L dL |f0'| T sum_{m!=0} m^2W^2/(m^2W^2-lambda) psi_im psi_jm
relative to  B_ij = int psi_i' psi_j' r^2 dr.
An isolated mode 0<lambda<Sigma=min W^2 exists iff c(lambda)=1 for some lambda<Sigma.
Exact check: psi=U+rU'/2 has orbit mean E (virial), so its lambda=0 form is a plain radial integral.
"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.special import beta
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss, legval, legder

def lane_emden(n, N=6000):
    x0 = 1e-2
    th = 1-x0**2/6+n*x0**4/120-n*(8*n-5)*x0**6/15120
    dt = -x0/3+n*x0**3/30-n*(8*n-5)*x0**5/2520
    f = lambda x, y: [y[1], -np.maximum(y[0], 0)**n-2*y[1]/x]
    ev = lambda x, y: y[0]; ev.terminal = True; ev.direction = -1
    s = solve_ivp(f, [x0, 1e5], [th, dt], method='DOP853', rtol=3e-14, atol=1e-16, events=ev)
    R = s.t_events[0][0]
    g = np.linspace(0, 1, N+1); c = np.arcsinh(R)
    x = np.sinh(c*g); x[-1] = R
    m = x > x0
    s = solve_ivp(f, [x0, R], [th, dt], method='DOP853', rtol=3e-14, atol=1e-16, t_eval=x[m], max_step=R/400)
    T = np.empty_like(x); D = np.empty_like(x); lo = ~m; z = x[lo]
    T[lo] = 1-z**2/6+n*z**4/120-n*(8*n-5)*z**6/15120
    D[lo] = -z/3+n*z**3/30-n*(8*n-5)*z**5/2520
    T[m] = s.y[0]; D[m] = s.y[1]; T[-1] = 0.0
    S = np.empty_like(x); S[1:] = -np.maximum(T[1:], 0)**n-2*D[1:]/x[1:]; S[0] = -1/3
    p = BPoly.from_derivatives(x, np.stack([T, D, S], 1))
    return R, p, p.derivative()

class Star:
    def __init__(self, k):
        self.k = k; self.n = k+1.5
        self.R, self.th, self.dth = lane_emden(self.n)
        self.a = 1/(16*np.pi**2*np.sqrt(2)*beta(k+1, 1.5))
    def P(self, s, e):  # 2 s (E+theta), e=-E
        return 2*s*(self.th(np.sqrt(s))-e)
    def orbits(self, e, k2, Nu=192):
        """e=-E, k2=L^2/Lc^2 (flat arrays). Squared radius s=s-+(s+-s-)(1-cos u)/2."""
        R = self.R; th = self.th; dth = self.dth
        lo = np.zeros_like(e); hi = np.full_like(e, R)
        for _ in range(64):
            m = (lo+hi)/2; b = th(m) > e; lo = np.where(b, m, lo); hi = np.where(b, hi, m)
        rm = np.where(e <= 0, R, (lo+hi)/2)
        lo = np.zeros_like(e); hi = rm.copy()
        for _ in range(64):
            m = (lo+hi)/2; b = 2*(th(m)-e)+m*dth(m) > 0; lo = np.where(b, m, lo); hi = np.where(b, hi, m)
        sc = ((lo+hi)/2)**2; Lc2 = self.P(sc, e); l = k2*Lc2
        def root(a, b):  # P<l at a, P>l at b
            for _ in range(70):
                m = (a+b)/2; c = self.P(m, e) < l; a = np.where(c, m, a); b = np.where(c, b, m)
            return (a+b)/2
        s1 = np.where(k2 == 0, 0.0, root(np.zeros_like(e), sc)); s2 = np.where(k2 == 0, rm**2, root(rm**2, sc))
        u = (np.arange(Nu)+.5)*np.pi/Nu
        s = s1[:, None]+(s2-s1)[:, None]*(1-np.cos(u))/2
        G = (self.P(s, e[:, None])-l[:, None])/((s-s1[:, None])*(s2[:, None]-s))
        q = .5/np.sqrt(G)                       # dt/du
        j = np.arange(1, Nu)
        a0 = q.mean(1); aj = 2/Nu*q@np.cos(np.outer(u, j))
        t = a0[:, None]*u+(aj/j)@np.sin(np.outer(j, u))
        return dict(l=l, Lc2=Lc2, T=2*np.pi*a0, W=1/a0, s=s, w=q/q.sum(1)[:, None], ang=t/a0[:, None])

class Basis:
    """psi = Legendre P_j(2q-1), q rational in r^2 so every orbit trace is smooth."""
    def __init__(self, star, J, a2=None):
        self.J = J; self.S = star.R**2; self.a2 = a2 or min(12.0, self.S/2); self.c = (self.S+self.a2)/self.S
    def q(self, s): return self.c*s/(s+self.a2)
    def val(self, s):
        x = 2*self.q(s)-1; return np.stack([legval(x, np.eye(self.J+1)[j]) for j in range(1, self.J+1)])
    def der(self, r):
        s = r*r; x = 2*self.q(s)-1; d = 2*self.c*self.a2/(s+self.a2)**2*2*r
        return np.stack([legval(x, legder(np.eye(self.J+1)[j]))*d for j in range(1, self.J+1)])
    def gram(self, R, N=400):
        z, w = leggauss(N); c = np.arcsinh(R); y = c*(z+1)/2; r = np.sinh(y); W = w*c/2*np.cosh(y)
        D = self.der(r); return (D*W*r*r)@D.T

def setup(star, J=24, Ne=40, Nk=28, Nu=192, pe=4, pk=3, Nm=48):
    z, w = leggauss(Ne); t = (z+1)/2; e = t**pe; we = w/2*pe*t**(pe-1)
    z, w = leggauss(Nk); t = (z+1)/2; k2 = t**pk; wk = w/2*pk*t**(pk-1)
    E, K = [x.ravel() for x in np.meshgrid(e, k2, indexing='ij')]; WT = np.outer(we, wk).ravel()
    o = star.orbits(E, K, Nu); b = Basis(star, J)
    V = b.val(o['s'])                                   # J, orb, u
    mean = np.einsum('jou,ou->jo', V, o['w']); V0 = V-mean[:, :, None]
    base = 8*np.pi**2*WT*o['Lc2']/2*star.a*star.k*E**(star.k-1)*o['T']
    A0 = np.einsum('iou,jou,ou,o->ij', V0, V0, o['w'], base, optimize=True)
    H = np.stack([np.einsum('jou,ou->jo', V0, o['w']*np.cos(m*o['ang'])) for m in range(1, Nm+1)])  # m,J,orb
    return dict(star=star, b=b, B=b.gram(star.R), A0=A0, H=H, base=base, W=o['W'], E=E, K=K, o=o)

def cnum(d, lam):
    A = d['A0'].copy()
    for m in range(1, d['H'].shape[0]+1):
        h = d['H'][m-1]; A += (h*(d['base']*2*lam/(m*m*d['W']**2-lam)))@h.T
    return eigh(A, d['B'], eigvals_only=True)[-1]

def virial_check(star, o, base):
    r = np.sqrt(o['s']); psi = -star.th(r)-r*star.dth(r)/2
    mean = (psi*o['w']).sum(1); return mean, ((psi**2*o['w']).sum(1)-mean**2)@base

def virial_exact(star, N=600):
    """int |f0'| (psi^2-E^2) dx dv by direct radial x energy quadrature."""
    z, w = leggauss(N); r = star.R*(z+1)/2; wr = w*star.R/2; th = star.th(r); psi = -th-r*star.dth(r)/2
    k = star.k; C = star.a*k*4*np.pi*np.sqrt(2)
    i0 = C*beta(k, 1.5)*th**(k+.5); i2 = C*beta(k+2, 1.5)*th**(k+2.5)
    return (4*np.pi*r*r*wr*(psi**2*i0-i2)).sum()

if __name__ == '__main__':
    ks = [float(x) for x in sys.argv[1:]] or [1.5]
    for k in ks:
        st = Star(k); top = st.orbits(np.array([0.0]), np.array([0.0]), 384); Sig = top['W'][0]**2
        d = setup(st); mean, v = virial_check(st, d['o'], d['base']); ex = virial_exact(st)
        wrong = ((lambda m, b: ((( -st.th(np.sqrt(d['o']['s'])))**2*d['o']['w']).sum(1)-m**2)@b)(mean, d['base']))
        print(f"k={k:.4f} R={st.R:.6f} Sigma={Sig:.9f} minW2/Sigma-1={(d['W'].min()**2/Sig-1):+.2e} "
              f"virial mean err={np.abs(mean+d['E']).max():.1e} form relerr={v/ex-1:+.1e} [wrong-psi control {wrong/ex-1:+.1e}]")
        for J, Ne, Nk, Nu in [(16, 28, 20, 128), (24, 40, 28, 192), (30, 56, 40, 256)]:
            dd = setup(st, J, Ne, Nk, Nu)
            print(f"   J={J} grid={Ne}x{Nk}x{Nu}: c(0)={cnum(dd,0):.9f} c(S/2)={cnum(dd,Sig/2):.9f} "
                  f"c(.99S)={cnum(dd,.99*Sig):.9f} c(S)={cnum(dd,Sig*(1-1e-12)):.9f}", flush=True)

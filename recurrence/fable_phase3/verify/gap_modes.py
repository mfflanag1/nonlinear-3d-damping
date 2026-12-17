"""Oscillating modes of isotropic polytropes below the smallest orbital frequency Om_min (no resonances there).
A mode with frequency lam < Om_min is a Y with  A_lam(Y) = B(Y),  B = int |grad Y|^2 dx,
 A_lam = 4 pi int int |phi'| sum_{m>0} 2 (m Om)^2/((m Om)^2-lam^2) |y_m|^2 dv dx,  y_m = Fourier coefficient of Y(r) along the orbit.
max A_lam/B increases with lam; it is < 1 for lam = 0 (lemma on static modes), and a mode exists iff it exceeds 1 before lam = Om_min."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
src = open('star_coordinates.py').read(); exec(src[:src.index("for k in (1.1, 1.5, 2.5, 3.2):")])
def setup(k, na, nb, nq, nr, M=10):
    R, Ms, r, W, P2, P3, cn = star(k); Wf = CubicSpline(r, W); P2f = CubicSpline(r, P2); bmax = .5*R*R
    Pf = lambda q: -2*q*Wf(np.sqrt(2*q)); Pdd = lambda q: P2f(np.sqrt(2*q))
    qg = np.linspace(1e-9, bmax, 200001); am = qg[np.argmin(Pf(qg))]                                  # circular orbit with E = 0
    xa, wa = gl(na); s = .5*(xa+1); a = am*s**2; Wa = .5*wa*2*s*am
    b0 = np.array([brentq(lambda b: Pf(b)-Pf(t), am, bmax*(1+1e-9)) for t in a])                       # E(a,b0) = 0
    xb, wb = gl(nb); t = .5*(xb+1); a, t = np.meshgrid(a, t, indexing='ij'); b0 = b0[:, None]
    b = b0-(b0-a)*t**2; We = Wa[:, None]*.5*wb*2*t*(b0-a)
    th = (np.arange(nq)+.5)*np.pi/nq; sn, cs = np.sin(th/2)**2, np.cos(th/2)**2
    def second(a, b, q):
        z = 0
        for s1, v1 in zip(x8, w8):
            for tt, v2 in zip(x8, w8): s2 = (1-s1)*tt; z = z+v1*v2*(1-s1)*Pdd((1-s1-s2)*a+s1*b+s2*q)
        return z
    q = a[..., None]*cs+b[..., None]*sn; dt = 1/np.sqrt(2*second(a[..., None], b[..., None], q))         # dt/dtheta
    j = np.arange(1, nq); C = 2/nq*dt@np.cos(np.outer(th, j)); c0 = dt.mean(-1); T = 2*np.pi*c0; Om = 2*np.pi/T
    psi = Om[..., None]*(c0[..., None]*th+(C/j)@np.sin(np.outer(j, th)))                                 # spectral integration
    E = .5*(Pf(b)-Pf(a))/(b-a); w = .5*(b-a)*second(a, b, a)*second(a, b, b)
    vol = We*16*np.pi**3*w/Om*k*np.maximum(-E, 0)**(k-1)
    mass = (We*16*np.pi**3*w/Om*np.maximum(-E, 0)**k).sum()/Ms-1
    rn = R*np.linspace(0, 1, nr+1); fine = np.linspace(0, R, 40*nr+1); hat = np.array([np.interp(fine, rn, np.eye(nr+1)[i]) for i in range(1, nr)])
    Yf = np.concatenate([np.zeros((nr-1, 1)), np.cumsum(.5*(hat[:, 1:]+hat[:, :-1])*np.diff(fine), 1)], 1)
    rr = np.sqrt(2*q).reshape(-1); Y = np.array([np.interp(rr, fine, y) for y in Yf]).reshape(nr-1, na*nb, nq)
    wei = (dt*Om[..., None]/nq).reshape(na*nb, nq); ps = psi.reshape(na*nb, nq)
    y = np.array([np.einsum('jot,ot->jo', Y, wei*np.cos(m*ps), optimize=True) for m in range(1, M+1)])  # y_m
    g, gw = gl(4); rq = (.5*(rn[1:, None]+rn[:-1, None])+.5*(rn[1]-rn[0])*g).ravel(); gw = np.tile(.5*(rn[1]-rn[0])*gw, nr)
    H = np.array([np.interp(rq, rn, np.eye(nr+1)[i]) for i in range(1, nr)]); B = (H*(4*np.pi*rq**2*gw))@H.T
    return R, Om.reshape(-1), vol.reshape(-1), y, B, mass, Pf, am, bmax
def top(lam, S):
    R, Om, vol, y, B, *_ = S; A = 0
    for m in range(1, y.shape[0]+1):
        f = 4*np.pi*vol*2*(m*Om)**2/((m*Om)**2-lam**2); A = A+(y[m-1]*f)@y[m-1].T
    return eigh(A, B, eigvals_only=True)[-1]
print("  k    grid          mass err   Om_min   max A/B at lam=0   at lam=Om_min   frequency of the mode / Om_min")
for k in (1.02, 1.1, 1.2, 1.25, 1.3, 1.5, 2.0, 2.5, 3.0):
    for gr in ((40, 40, 64, 40), (64, 64, 96, 60)):
        S = setup(k, *gr); R, Om = S[0], S[1]
        # smallest frequency on the closed domain: the period increases in a and b, so it is attained on E = 0
        lmin = Om.min()
        lo, hi = top(0, S), top(lmin*(1-1e-9), S)
        mode = brentq(lambda l: top(l*lmin, S)-1, 0, 1-1e-9) if hi > 1 else None
        print(f"{k:5.2f} {str(gr):18s} {S[5]:+.0e} {lmin:9.5f} {lo:12.4f} {hi:17.4f}        "+(f"{mode:.4f}" if mode else "none"), flush=True)

"""Isotropic polytropes f0 = (E^0-E)_+^k in the turning point coordinates (a,b), q = r^2/2 (units: E^0 = 0, U(0) = -1).
(1) -P''' > 0 and P'' > 0 on [0,q1], q1 = R^2 (twice the value of q at the surface).
(2) volume element: mass = 16 pi^3 int int (w/Omega) f0(E(a,b)) da db.
(3) field formula: int_{|x|<r} int gamma = 8 pi^2 int int (w/Omega) int gamma 1_{Q<q} dpsi da db, gamma = f0 h(q,u,l), against direct integration.
(4) |e_m(q)-e_m(q')| <= C (1+|m|)^(-1+2 al) (|q-q'|/(b-a))^al, worst case over all pairs and m <= 60, with orbits near the centre, nearly radial and nearly circular ones."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import beta
gl = lambda n: np.polynomial.legendre.leggauss(n)
def star(k):
    n = k+1.5; cn = 4*np.pi*np.sqrt(2)*beta(1.5, k+1)                       # rho = cn W^n, W = E^0-U
    f = lambda r, y: [-y[1]/r**2, 4*np.pi*r**2*cn*max(y[0], 0)**n]
    ev = lambda r, y: y[0]; ev.terminal = True; r0 = 1e-4
    s = solve_ivp(f, (r0, 1e3), [1-4*np.pi*cn*r0**2/6, 4*np.pi*cn*r0**3/3], events=ev, rtol=1e-12, atol=1e-15, dense_output=True, method='DOP853')
    R, M = s.t[-1], s.y[1, -1]; r = np.sqrt(2)*R*np.linspace(0, 1, 60001)**2; i = r < R
    W, mu = M/np.maximum(r, r0)-M/R, np.full(r.size, M); Y = s.sol(np.clip(r[i], r0, R)); W[i], mu[i] = Y
    c = r < r0; W[c] = 1-4*np.pi*cn*r[c]**2/6; mu[c] = 4*np.pi*cn*r[c]**3/3
    rho = cn*np.maximum(W, 0)**n; av = np.where(c, 4*np.pi*cn/3, mu/np.maximum(r, r0)**3)                # av = mu/r^3
    drho = -cn*n*np.maximum(W, 0)**(n-1)*av                                                              # rho'/r
    gap = np.where(r < 1e-2, -drho[0]/5, (3*av/(4*np.pi)-rho)/np.maximum(r, 1e-2)**2)                    # (rho_av-rho)/r^2
    return R, M, r, W, av+4*np.pi*rho, -4*np.pi*gap+4*np.pi*drho, cn
nth = 80; x, wx = gl(nth); th = .5*np.pi*(x+1); wt = .5*np.pi*wx; x8, w8 = gl(10); x8 = .5*(x8+1); w8 = .5*w8
for k in (1.1, 1.5, 2.5, 3.2):
    R, M, r, W, P2, P3, cn = star(k); bmax = .5*R*R; Wf = CubicSpline(r, W); P2f = CubicSpline(r, P2)
    Pf = lambda q: -2*q*Wf(np.sqrt(2*q)); Pdd = lambda q: P2f(np.sqrt(2*q))
    def second(a, b, q):                       # P[a,b,q] by the Hermite-Genocchi formula, with P'' tabulated
        s = 0
        for s1, v1 in zip(x8, w8):
            for t, v2 in zip(x8, w8): s2 = (1-s1)*t; s = s+v1*v2*(1-s1)*Pdd((1-s1-s2)*a+s1*b+s2*q)
        return s
    def G(a, b, q):                            # stable for narrow and for tiny orbits; plain differences otherwise
        a, b, q = np.broadcast_arrays(a, b, q); nar = (b-a < .02*b) | (b < 1e-2*bmax); g = np.empty(a.shape)
        if nar.any(): g[nar] = second(a[nar], b[nar], q[nar])
        a, b, q = a[~nar], b[~nar], q[~nar]; pa, pb = Pf(a), Pf(b)
        g[~nar] = ((pb-pa)/(b-a)*(q-a)+pa-Pf(q))/np.maximum((q-a)*(b-q), 1e-300); return g
    def orbit(a, b):
        sn, cs = np.sin(th/2)**2, np.cos(th/2)**2; A, B = a[..., None], b[..., None]; q = A*cs+B*sn; g = G(A, B, q); dt = 1/np.sqrt(2*g)
        T = 2*(wt*dt).sum(-1); e = 1e-9; E = .5*((Pf(b)-Pf(a))/(b-a)); l = a*2*E-Pf(a)
        w = .5*(b-a)*second(a, b, a)*second(a, b, b); return q, dt, T, E, l, w
    na = 140; xa, wa = gl(na); s = .5*(xa+1); a = bmax*s**4; Wa = .5*wa*4*s**3*bmax
    a, sb = np.meshgrid(a, s, indexing='ij'); b = a+(bmax-a)*sb**3; We = Wa[:, None]*.5*wa*3*s**2*(bmax-a)
    h = lambda q, u, l: 1+.7*u/(1+q)+.3*np.sin(3*q/bmax)+u*u
    q, dt, T, E, l, w = orbit(a, b); f0 = np.maximum(-E, 0)**k; mass = (We*8*np.pi**2*w*T*f0).sum()
    rt = np.array([.2, .5, .8])*R; fld = []
    for qq in .5*rt**2:
        tc = np.arccos(np.clip((a+b-2*qq)/(b-a), -1, 1))[..., None]; y = .5*tc*(x+1); A, B = a[..., None], b[..., None]; q = A*np.cos(y/2)**2+B*np.sin(y/2)**2
        g = np.where(tc > 0, G(A, B, q), 1.); u = .5*(B-A)*np.sin(y)*np.sqrt(2*g)
        fld.append((We*8*np.pi**2*w*f0*(.5*tc*wx*(h(q, u, l[..., None])+h(q, -u, l[..., None]))/np.sqrt(2*g)).sum(-1)).sum())
    xr, wr = gl(200); xv, wv = gl(60); xc, wc = gl(24); di = []
    for R_ in rt:
        rr = .5*R_*(xr+1); ve = np.sqrt(2*Wf(rr)); v = .5*ve[:, None, None]*(xv[None, :, None]+1); c = xc[None, None, :]; rr_ = rr[:, None, None]
        F = np.maximum(Wf(rr_)-v*v/2, 0)**k*v*v*h(rr_**2/2, rr_*v*c, rr_**2*v*v*(1-c*c)/2)
        di.append(np.einsum('i,i,i,j,l,ijl->', .5*R_*wr, 4*np.pi*rr**2, .5*ve, wv, wc, 2*np.pi*F))
    rng = np.random.default_rng(0); n = 400; b = bmax*10**rng.uniform(-6, 0, n); m = np.arange(0, 61); rat = []
    a = np.where(rng.random(n) < .5, b*(1-10**rng.uniform(-5, 0, n)), b*10**rng.uniform(-6, -1, n)); q, dt, T, *_ = orbit(a, b)
    X = np.r_[0, 10.**np.arange(-6, -1, .5), np.linspace(.05, .95, 19), 1-10.**np.arange(-1.5, -6.5, -.5), 1]; dX = abs(X[:, None]-X)+np.eye(X.size)   # X = (q-a)/(b-a)
    for al in (.0625, .125, .5):                  # all pairs (q,q'), all m <= 60
        best = 0
        for i in range(n):
            cs = np.r_[0, np.cumsum(wt*dt[i]), T[i]/2]; tn = np.r_[0, np.cumsum(wt), np.pi]; ps = 2*np.pi/T[i]*np.interp(np.arccos(1-2*X), tn, cs)
            e = np.where(m[:, None] == 0, ps/np.pi, np.sin(m[:, None]*ps)/(np.pi*np.maximum(m, 1)[:, None]))
            best = max(best, (abs(e[:, :, None]-e[:, None, :])/((1.+m[:, None, None])**(-1+2*al)*dX**al)).max())
        rat.append(best)
    print(f"k={k}: R={R:6.3f} M={M:.4f}  -P''' in [{(-P3).min():.1e},{(-P3).max():.1e}]  P'' in [{P2.min():.1e},{P2.max():.1e}]  (2) mass error {mass/M-1:+.0e}  (3) field errors",
          " ".join(f"{e:+.0e}" for e in np.array(fld)/np.array(di)-1), " (4) max ratio for al = 1/16, 1/8, 1/2: "+" ".join(f"{x:.3f}" for x in rat))

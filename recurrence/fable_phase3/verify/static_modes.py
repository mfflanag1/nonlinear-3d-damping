"""Antonov inequality behind the lemma on static modes: for spherical Y, with < > = mean over an orbit of the polytrope,
 A = 4 pi int int |phi'(E)| (Y-<Y>)^2 dv dx   <   B = int |grad Y|^2 dx.
Also the two steps of the proof: with h = int (Y-<Y>) dt,  A1 = 4 pi int int |phi'| P''(q) h^2 <= A, and the identity int |phi'| rdot^2 dv = rho."""
import numpy as np
src = open('star_coordinates.py').read(); exec(src[:src.index("for k in (1.1, 1.5, 2.5, 3.2):")])       # star, quadrature nodes
for k in (1.1, 1.5, 2.5, 3.2):
    R, M, r, W, P2, P3, cn = star(k); bmax = .5*R*R; Wf = CubicSpline(r, W); P2f = CubicSpline(r, P2)
    Pf = lambda q: -2*q*Wf(np.sqrt(2*q)); Pdd = lambda q: P2f(np.sqrt(2*q))
    def second(a, b, q):
        s = 0
        for s1, v1 in zip(x8, w8):
            for t, v2 in zip(x8, w8): s2 = (1-s1)*t; s = s+v1*v2*(1-s1)*Pdd((1-s1-s2)*a+s1*b+s2*q)
        return s
    def G(a, b, q):
        a, b, q = np.broadcast_arrays(a, b, q); nar = (b-a < .02*b) | (b < 1e-2*bmax); g = np.empty(a.shape)
        if nar.any(): g[nar] = second(a[nar], b[nar], q[nar])
        a, b, q = a[~nar], b[~nar], q[~nar]; pa, pb = Pf(a), Pf(b)
        g[~nar] = ((pb-pa)/(b-a)*(q-a)+pa-Pf(q))/np.maximum((q-a)*(b-q), 1e-300); return g
    na = 120; xa, wa = gl(na); s = .5*(xa+1); a = bmax*s**4; Wa = .5*wa*4*s**3*bmax
    a, sb = np.meshgrid(a, s, indexing='ij'); b = a+(bmax-a)*sb**3; We = Wa[:, None]*.5*wa*3*s**2*(bmax-a)
    A_, B_ = a[..., None], b[..., None]; q = A_*np.cos(th/2)**2+B_*np.sin(th/2)**2; dt = wt/np.sqrt(2*G(A_, B_, q)); T = 2*dt.sum(-1)
    E = .5*(Pf(b)-Pf(a))/(b-a); w = .5*(b-a)*second(a, b, a)*second(a, b, b); dphi = np.where(E < 0, k*np.maximum(-E, 1e-300)**(k-1), 0)
    vol = We*8*np.pi**2*w*dphi                                                     # times int dt over a period
    rr = np.sqrt(2*q); rf = R*np.linspace(0, 1, 20001); out = []
    tests = {'r^2': lambda r: r**2, 'cos(pi r/R)': lambda r: np.cos(np.pi*r/R), 'exp(-(5r/R)^2)': lambda r: np.exp(-(5*r/R)**2), 'U0': lambda r: -Wf(r),
             'rho^(1/2)': lambda r: np.maximum(Wf(r), 0)**((k+1.5)/2), 'r^2 U0': lambda r: -r**2*Wf(r)}
    best = 0
    for name, Y in tests.items():
        y = Y(rr); m = 2*(dt*y).sum(-1)/T; A = 4*np.pi*(vol*2*(dt*(y-m[..., None])**2).sum(-1)).sum()
        h = np.cumsum(dt*(y-m[..., None]), -1)-.5*dt*(y-m[..., None]); A1 = 4*np.pi*(vol*2*(dt*Pdd(q)*h**2).sum(-1)).sum()
        Yr = np.gradient(Y(rf), rf); B = np.trapezoid(4*np.pi*Yr**2*rf**2, rf)       # gradient inside the star only: lower bound for B
        out.append(f"{name}: A/B={A/B:.3f} A1/A={A1/A:.3f}"); best = max(best, A/B)
    # int |phi'| rdot^2 dv = rho at three radii
    ch = []
    xv, wv = gl(200)
    for r0 in (.1*R, .4*R, .7*R):
        ve = np.sqrt(2*Wf(r0)); v = .5*ve*(xv+1); ch.append((.5*ve*wv*4*np.pi*v**2*k*np.maximum(Wf(r0)-v*v/2, 0)**(k-1)*v**2/3).sum()/(cn*Wf(r0)**(k+1.5))-1)
    print(f"k={k}: "+"; ".join(out)+"; identity errors "+" ".join(f"{c:+.0e}" for c in ch))

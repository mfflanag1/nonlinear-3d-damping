"""Linear falsifier.  Light shell around a unit point mass, law S0'(E) = kappa q(Omega(E)-omega), times a bump in L.
Find the smallest |kappa| for which the linearised problem has a purely oscillating mode with frequency omega, and
record (i) the Lipschitz size kappa and (ii) the Dini size D = kappa (sup q + int_0^1 modulus(s) ds/s).
The theorem needs D bounded below for every family; kappa itself may tend to 0.
Control: the same law on the wrong side of the resonance."""
import numpy as np
om = 1.0
def kepler_nodes(Om, L, nps):
    a = Om**(-2/3); e = np.sqrt(np.maximum(1-L*L/a, 0))
    psi = (np.arange(nps)+.5)*np.pi/nps                   # half period, r increasing
    u = psi+e*np.sin(psi)
    for _ in range(60): u -= (u-e*np.sin(u)-psi)/(1-e*np.cos(u))
    return psi, a*(1-e*np.cos(u))
def form(x, wx, Ls, wL, rg, M, nps=1200):
    """sum over quadrature nodes x = Omega-omega of wx * [2 m^2 Omega/(m Omega - omega) pairs] as a matrix on z(r)."""
    nr = len(rg)-1; dr = np.diff(rg); K = np.zeros((nr, nr)); rm = .5*(rg[1:]+rg[:-1])
    m = np.arange(1, M+1)
    for L, wl in zip(Ls, wL):
        for xx, w in zip(x, wx):
            Om = om+xx
            psi, r = kepler_nodes(Om, L, nps)
            # e_m(r_i) = sin(m psi(r_i))/(pi m): modes of the indicator of {Q < r_i}
            pr = np.interp(rm, r, psi, left=0, right=np.pi)
            em = np.sin(np.outer(m, pr))/(np.pi*m[:, None])
            # (p z)_m = i Omega m Z_m and Z_m = -int z(r) e_m(r) dr, so g_m + g_-m is even in psi
            dE = Om**(-1/3)                                # |dE/dOmega| for Kepler, M = 1
            c = 2*(m*Om)**2/((m*Om)**2-om**2)              # m and -m together
            K += wl*L*w*dE/Om*(em.T*c)@(em*dr)
    return K/rm[:, None]**2                                # common positive factor dropped (same for all rows)
def crit(q, xs, wx, sgn=1.):
    L0, dL = .88, .03
    t, w = np.polynomial.legendre.leggauss(3); Ls = L0+dL*t; wL = dL*w*(1-t*t)**2
    rg = np.linspace(.3, 1.75, 121)
    ev = np.linalg.eigvals(form(xs, wx*q(xs), Ls, wL, rg, 24))
    ev = ev[abs(ev.imag) < 1e-9*abs(ev).max()].real
    return ev.max(), ev.min()
D = .12
def loggrid(lo, hi, n):
    t, w = np.polynomial.legendre.leggauss(n); a, b = np.log(lo), np.log(hi)
    s = np.exp(.5*(b-a)*t+.5*(a+b)); return s, .5*(b-a)*w*s
cut = lambda x: np.clip(2-2*abs(x)/D, 0, 1)
s, ws = loggrid(1e-13, D, 90)
norm = None
def dini(h):
    """1 + int_0^1 modulus_h(s) ds/s for h >= 0, concave increasing, then decreasing to 0 at D (support [0,D])."""
    x = np.linspace(0, D, 4001); hx = h(x); top = x[hx.argmax()]
    sg, wg = loggrid(1e-300, 1., 4000); up = np.where(sg < top, h(np.minimum(sg, top)), hx.max())     # steepest at x = 0
    dn = np.array([np.max(hx-np.interp(x+t, x, hx, right=0)) for t in sg])                           # the cut-off side
    return 1+np.sum(wg/sg*np.maximum(up, dn))
print("family A: q = min(x/w,1) (a ramp of width w next to the resonance)")
print("     w     kappa_*      Dini size    control: largest eigenvalue on the wrong side / right side")
for w in (3e-2, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8, 1e-10):
    q = lambda x: np.minimum(abs(x)/w, 1)*cut(x)
    hi, lo = crit(q, s, ws); hw, lw = crit(q, -s, ws)
    norm = norm or 1/hi                                    # units: kappa_* = 1 for the first line
    k = 1/hi/norm
    mod = dini(q)
    print(f"{w:8.0e} {k:10.5f} {k*mod:12.4f} {hw/hi:20.4f}")
print("family B: q = x^a (Hoelder exponent a)")
print("     a     kappa_*      Dini size")
for a in (1., .5, .25, .1, .05):
    q = lambda x: (abs(x)/D)**a*cut(x)
    # below the grid the integrand is x^(a-1): add the missing tail analytically through an extra node
    s2 = np.r_[1e-13, s]; w2 = np.r_[1e-13/a, ws]
    hi, lo = crit(q, s2, w2); k = 1/hi/norm
    print(f"{a:8.2f} {k:10.5f} {k*dini(q):12.4f}")

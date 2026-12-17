"""Check T(a,b) = sqrt2 int_0^pi P[a,b,q(th)]^(-1/2) dth against direct integration of the orbit, the volume element, and monotonicity.
Control: a star with a density that increases outwards violates monotonicity."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
x, wx = np.polynomial.legendre.leggauss(200); th = .5*np.pi*(x+1); wt = .5*np.pi*wx
def model(kind):
    if kind == 'plummer': U = lambda r: -(1+r*r)**-.5; dU = lambda r: r*(1+r*r)**-1.5
    if kind == 'kepler':  U = lambda r: -1/r;          dU = lambda r: 1/r**2
    if kind == 'hollow':                               # rho = r^2 (increasing), radius 1: M = 4 pi r^5/5
        U = lambda r: 4*np.pi/5*r**4/4;                dU = lambda r: 4*np.pi/5*r**3
    return U, dU
def formula(a, b, U):
    P = lambda q: 2*q*U(np.sqrt(2*q)); q = .5*(a+b)-.5*(b-a)*np.cos(th)
    dd = (P(b)-P(a))/(b-a); G = dd*(q-a)+P(a)-P(q)     # = (q-a)(b-q) P[a,b,q]
    return np.sqrt(2)*np.sum(wt*np.sqrt((q-a)*(b-q)/G)), .5*dd, a*dd-P(a)
def direct(a, b, U, dU):
    T, E, l = formula(a, b, U); L2 = 2*l; r0 = np.sqrt(2*a)
    f = lambda t, y: [y[1], L2/y[0]**3-dU(y[0])]
    ev = lambda t, y: y[1]; ev.direction = -1; ev.terminal = True
    s = solve_ivp(f, (0, 100), [r0, 1e-13], rtol=1e-12, atol=1e-13, events=ev, method='DOP853')
    return 2*s.t[-1], s.y[0, -1]**2/2
rng = np.random.default_rng(1)
for kind in ('plummer', 'kepler'):
    U, dU = model(kind); e1 = e2 = 0; mono = 9; jac = 0
    for _ in range(40):
        a, b = np.sort(rng.uniform(.05, 3, 2))
        if b-a < .05: continue
        T, E, l = formula(a, b, U); Td, bd = direct(a, b, U, dU); e1 = max(e1, abs(Td/T-1)); e2 = max(e2, abs(bd/b-1))
        d = 1e-5
        mono = min(mono, (formula(a, b+d, U)[0]-formula(a, b-d, U)[0])/(2*d*T), (formula(a+d, b, U)[0]-formula(a-d, b, U)[0])/(2*d*T))
        Ea, Eb = [(formula(a+d, b, U)[i]-formula(a-d, b, U)[i])/(2*d) for i in (1, 2)], [(formula(a, b+d, U)[i]-formula(a, b-d, U)[i])/(2*d) for i in (1, 2)]
        J = abs(Ea[0]*Eb[1]-Ea[1]*Eb[0]); P = lambda q: 2*q*U(np.sqrt(2*q)); dP = lambda q: 2*U(np.sqrt(2*q))+np.sqrt(2*q)*dU(np.sqrt(2*q))
        dd = (P(b)-P(a))/(b-a); w = .5*(b-a)*((dd-dP(a))/(b-a))*((dP(b)-dd)/(b-a)); jac = max(jac, abs(J/w-1))
    print(f"{kind:8s} period formula error {e1:.1e}, outer turning point {e2:.1e}, volume weight error {jac:.1e}, min dlnT/da, dlnT/db = {mono:.4f}")
U, dU = model('hollow')
print("hollow   dlnT/db =", [round((formula(.05, b+1e-5, U)[0]-formula(.05, b-1e-5, U)[0])/(2e-5*formula(.05, b, U)[0]), 3) for b in (.1, .2, .4)], "(control: negative)")

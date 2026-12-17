"""Radial period T(h,L) for V = L^2/2r^2 - 1/r + eps*phi(r), phi in W^{3,inf} only (phi''' is a square wave).
h = energy above the circular orbit.  Claim: d_L T at fixed h is O(eps)-close to Kepler, uniformly as h -> 0.
Control: d_h T at fixed L differs from Kepler by about eps/sqrt(h), so it is NOT uniform."""
import numpy as np
from scipy.optimize import brentq

k0 = 40.0                       # spatial frequency of the square wave
R0 = 1.0                        # a jump of phi''' sits at r = R0
PER = 2*np.pi/k0
def sq3(r):                     # third derivative: square wave with values +-1, jump at R0
    s = np.mod(r-R0, PER)/PER
    return np.where(s < .5, 1.0, -1.0)
# exact periodic antiderivatives of the square wave (zero mean at every step)
def prim(r):
    s = np.mod(r-R0, PER)/PER; a = np.minimum(s, .5); b = np.maximum(s-.5, 0)
    f2 = PER*((a-b)-.25)                                              # phi''
    f1 = PER**2*((a**2/2-.25*a) + (b/2-b**2/2-.25*b))                 # phi'
    G1 = lambda a: a**3/6-.125*a**2
    f0 = PER**3*(G1(a) + (.25*b**2/2 - b**3/6))                       # phi (periodic because phi' has zero mean)
    return f0, f1, f2
def check_prim():
    r = np.linspace(.7, 1.6, 4001); d = 1e-6
    e1 = np.max(abs((prim(r+d)[0]-prim(r-d)[0])/(2*d)-prim(r)[1]))
    e2 = np.max(abs((prim(r+d)[1]-prim(r-d)[1])/(2*d)-prim(r)[2]))
    return e1, e2

x, wx = np.polynomial.legendre.leggauss(400)
th = np.pi/2*x; wth = np.pi/2*wx
def T(h, L, eps):
    V  = lambda r: L*L/(2*r*r)-1/r+eps*prim(r)[0]
    dV = lambda r: -L*L/r**3+1/r**2+eps*prim(r)[1]
    rc = brentq(dV, .5*L*L, 1.7*L*L, xtol=1e-15, rtol=1e-15)
    Vm = V(rc)
    # r(theta): V(r)-Vm = h sin^2(theta); period = sqrt(2) * int u_x dtheta, u_x = 2 x / V'(r)
    X = np.sqrt(h)*np.sin(th)
    lo = np.where(X > 0, rc, .2*rc); hi = np.where(X > 0, 12*rc, rc)
    for _ in range(200):
        mid = .5*(lo+hi); s = np.sign(mid-rc)*np.sqrt(np.maximum(V(mid)-Vm, 0))
        lo = np.where(s < X, mid, lo); hi = np.where(s < X, hi, mid)
    r = .5*(lo+hi)
    return np.sqrt(2)*np.sum(wth*2*X/dV(r))
TK = lambda h, L: 2*np.pi*(1/L**2-2*h)**-1.5
print("primitives check:", check_prim())
print("Kepler check   :", abs(T(.05, 1.1, 0)/TK(.05, 1.1)-1))
print("   h        eps    sup|dL(T-TK)|/eps   sup|dh(T-TK)|/eps   same*sqrt(h)   min dL T / dL TK")
for h in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    for eps in (1e-2,):
        Ls = np.linspace(.98, 1.05, 29); d = 2e-4
        dL = np.array([(T(h, L+d, eps)-T(h, L-d, eps)-TK(h, L+d)+TK(h, L-d))/(2*d) for L in Ls])
        dLK = np.array([(TK(h, L+d)-TK(h, L-d))/(2*d) for L in Ls])
        dh = h*1e-2
        dH = np.array([(T(h+dh, L, eps)-T(h-dh, L, eps)-TK(h+dh, L)+TK(h-dh, L))/(2*dh) for L in Ls])
        print(f"{h:8.0e} {eps:8.0e} {np.max(abs(dL))/eps:14.3f} {np.max(abs(dH))/eps:18.3f} {np.max(abs(dH))/eps*np.sqrt(h):15.3f} {np.min((dL+dLK)/dLK):17.4f}")

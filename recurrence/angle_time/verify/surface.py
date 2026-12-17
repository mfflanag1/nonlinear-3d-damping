"""Top-energy period. Differentiate the shooting event and compare with
independent quadrature of the turning-radius integral on the original ODE."""
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from osc import Model

z,w=leggauss(72)
q=np.sin(np.pi*(z+1)/4)**2
allerr=[]
wrong=[]
print("k fraction_J2  p_at_cutoff   dp_dJ2   FD_GL    dp_dE    half-leg_control")
for k in (1.47,1.50,1.53):
    sp=Model(k,dx=.009)
    sky=sp.star
    E=sky.e0
    top=sky.R**2
    a0=brentq(lambda x:2*E-sp.P(x),0.,top)
    limit=2*E*a0-sp.B(a0)
    def turns(ell):
        if not ell: return 0.,top
        def f(s):
            return 2*E*s-sp.B(s)-ell
        return brentq(f,0.,a0,xtol=1e-14),brentq(f,a0,top,xtol=1e-14)
    def direct(ell):
        def f(s):
            if np.isscalar(s) and s==0.: return -ell
            return 2*(E-sky.values(np.sqrt(s))[0])*s-ell
        a,b=(0.,top) if not ell else (
            brentq(f,0.,a0,xtol=1e-14),brentq(f,a0,top,xtol=1e-14))
        s=a+q*(b-a)
        Q=f(s)/((s-a)*(b-s))
        return np.pi/2*np.dot(w,Q**(-.5))
    for frac in (0.,.03,.35,.7,.96):
        L=frac*limit
        a,c=turns(L)
        p,g=sp.period(a,c,True)
        slopes=2*E-sp.P([a,c])
        pl=g@(1/slopes)
        pe=g@(-2*np.array([a,c])/slopes)
        h=.002*limit
        if frac==0.:
            fd=np.dot([-25,48,-36,16,-3],[direct(j*h) for j in range(5)])/(12*h)
        else:
            fd=np.dot([1,-8,8,-1],[direct(L+j*h) for j in (-2,-1,1,2)])/(12*h)
        err=abs(fd/pl-1)
        allerr.append(err)
        wrong.append(abs(.5*fd/pl-1))
        print(f"{k:.2f} {frac:.2f} {p:.7f} {pl:.7f} {fd:.7f} {pe:.5f} {.5*fd:.6f}")
        assert pl<0<pe and abs(p-direct(L))<2e-6
print(f"maximum relative difference {max(allerr):.3g}, minimum half-leg error {min(wrong):.4f}")
assert max(allerr)<.001 and min(wrong)>.49
print("PASS boundary periods and derivatives on 15 sampled orbits, including diameters")

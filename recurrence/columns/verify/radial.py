"""At fixed energy compare a differentiated radial period, an Abel integral,
and a finite difference with newly solved turning points. No spectral tests."""
from star import Star
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import numpy as np

def test(k):
    h=Star(k)
    x0=h.e0-1
    z,w=leggauss(154)
    t=np.pi*(z+1)/4
    y=np.sin(t)**2
    for e in (.43,1.):
        E=x0+e
        R=h.R if e==1. else brentq(lambda r:h.values(r)[0]-E,1e-4,h.R)
        # Differentiate the integral at fixed normalized position on the chord in r^2.
        r=R*np.sin(t)
        U,M,rho=h.values(r)
        da=.5/e
        db=-R/h.values(R)[1]
        ds=da+(db-da)*y
        Q=2*(E-U)/(R**2-r*r)
        dlog=((2*E-2*U-M/r)*ds-1)/(2*(E-U)*r*r)-2*(db-da)/R**2
        exact=-np.pi/4*np.dot(w,dlog/np.sqrt(Q))
        # Independently integrate curvature of sqrt(x)/r, x=U-Uc.
        x=U-x0
        v=M/(r*x)
        mu=r**3*rho/M
        G=v+v*v/4-mu
        # The difference defining G vanishes through order r^2.
        # Use the series from enthalpy 1-r^2/6+n*r^4/120-n*(8*n-5)*r^6/15120.
        small=r<.04
        G[small]=h.n*(40-h.n)/5040*r[small]**4
        assert np.min(G)>0
        base=M/r**2*R*np.cos(t)/np.sqrt(e-x)
        weight=G/(r*v*v)*base
        abel=-np.pi/4*np.dot(w,weight)/(np.sqrt(2)*e**2)
        wrong=-np.pi/4*np.dot(w,weight*(x/e))/(np.sqrt(2)*e**2)
        def direct(L):
            def turn(r):
                return 2*r*r*(E-h.values(r)[0])-L
            m=R*.35
            a=brentq(turn,1.e-12,m,xtol=3.e-14)**2
            b=brentq(turn,m,R,xtol=3.e-14)**2
            s=a+(b-a)*y
            return (np.pi/2)*(b-a)*np.dot(w,np.sqrt(y*(1-y)/turn(np.sqrt(s))))
        L=1.e-3
        fd=(direct(2*L)-direct(L))/L
        err=abs(abel/exact-1)
        print(f"k={k:.2f} e={e:.2f} chord={exact:.7f} Abel={abel:.7f} secant={fd:.7f} wrong/Abel={wrong/abel:.4f}")
        assert exact<0 and err<2.e-6 and abs(fd/exact-1)<.001 and abs(wrong/abel-1)>.025
for k in (1.02,1.5,2.,2.7,3.1,3.35):
    test(k)
print("PASS radial-edge period derivative on two energy levels, Abel and turning-point tests, altered-weight control")

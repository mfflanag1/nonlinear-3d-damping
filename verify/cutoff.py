"""Cutoff translation across vacuum, also testing both spectral integration directions."""
import numpy as np
from scipy.integrate import quad

shifts=2.**(-np.arange(6,35,4))
for k in [1.01,1.2,1.5,1.99,2.,3.49]:
    theta=min(1.,k-1)
    alpha=.5*theta
    data=[]
    for d in shifts:
        y=np.linspace(-2,2,129)
        x=d*y
        # Compose with a small displacement of nonconstant derivative
        P=x+d*(1+.25*x)
        G=lambda z: k*np.maximum(z,0)**(k-1)
        jump=G(P)*(1+.25*d)-G(x)
        power=lambda y:np.maximum(y,0)**k
        hh=1.e-5*d
        # finite slope of translated power at a point now across vacuum
        slope=(power(-d/2+d+hh)-power(-d/2+d-hh))/(2*hh)
        assert abs(slope/G(d/2)-1)<2.e-8
        N=d*jump
        H=max(np.max(np.abs(N[l:]-N[:-l]))/(x[l]-x[0])**alpha for l in range(1,len(y)))
        data.append([np.max(abs(jump)),H])
    data=np.array(data)
    slopes=np.log2(data[-2]/data[-1])/4
    print("k %.2f edge slope %.5f Holder slope %.5f bounded-Hessian ratio %.3g"%
          (k,*slopes,data[-1,0]/shifts[-1]))
    if k<2:
        assert max(abs(slopes-[theta,1+alpha]))<1.e-5
    assert np.all(data[:,0] < 50*shifts**theta)
    assert np.all(data[:,1] < 50*shifts**(1+alpha))
    if k<1.6:
        assert data[-1,0]/shifts[-1]>1.e4
# Forward and backward finite integrals vs closed gap formula, wrong exponent grows
for gap in [.002,.1,.9]:
    L=10/gap
    for d in [-1,1]:
        ans=quad(lambda x:np.exp(-d*gap*x),0,d*L)[0]
        bad=quad(lambda x:np.exp(d*gap*x),0,d*L)[0]
        assert abs(d*ans*gap-(1-np.exp(-10)))<1.e-10 and abs(bad/ans)>1.e4
print("PASS cutoff and interpolation, reversed gap signs rejected")

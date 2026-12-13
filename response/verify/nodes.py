"""Compute actual transform zeros and the future moment by separate quadratures."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

def mesh(lo,hi,panels,order):
    t,w=roots_legendre(order)
    left=np.linspace(lo,hi,panels+1)[:-1]
    half=(hi-lo)/(2*panels)
    return (left[:,None]+half*(1+t)).ravel(), np.tile(half*w,panels)

def check(p,n):
    theta=np.pi/(2*(p-1))
    a,b=np.cos(theta),np.sin(theta)
    cp=2*np.sqrt(2*np.pi/(p*(p-1)))
    A=(p-1)*b
    def integral(phase,full=False):
        lam=(phase+(p-6)*theta/2)/((p-1)*a)
        # x>=0 on a shifted horizontal line. Negative half by conjugation.
        # lam=R^p. W, the leading power of R, and the Gaussian width cancel.
        y,weight=mesh(max(-a*np.sqrt(lam),-12.),12.,96,18)
        z=a+y/np.sqrt(lam)-1j*b
        base=2*weight*np.exp(-lam*(z**p+1j*p*z-A))/cp
        h=(base@ (z*z)).real
        if not full:
            return h
        g=base.real.sum()
        # Second integration, v=R(t) u with R fixed at original t.
        # Do not use the antiderivative identity in computing the future moment.
        v,w=mesh(0,44/b,int(np.ceil(22/b)),16)
        future=(np.exp(-1j*np.outer(v,z))@(base*z*z)).real
        moment=np.dot(v*w,future)
        return h,g,moment
    target=(2*n+.5)*np.pi
    phase=brentq(integral,target-.18,target+.18,xtol=1.e-13)
    h,g,moment=integral(phase,True)
    assert abs(h)<2.e-9 and abs(moment+g)<1.e-9
    assert abs(moment-g)>.65 and abs(g-np.cos(phase+2*theta))>.65
    print("p=%d n=%4d  |h|=%.2e   g=%+.9f   moment=%+.9f   error=%.2e"%
          (p,n,abs(h),g,moment,abs(g-np.sin(2*theta))))
    return abs(g-np.sin(2*theta))

for p in (4,6,8):
    errors=[check(p,n) for n in (40,160,640)]
    assert errors[-1]<5.e-4 and errors[-1]<errors[0]/8
print("PASS scaled free zeros, signed phase, numerical future moment and controls.")


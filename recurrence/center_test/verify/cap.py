"""Uniform comparison against shifted centers by a one-sided cap.
Compute the divergence by Cartesian differencing, then integrate in volume.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
r,wr=leggauss(75)
r=.5+r/6
wr=wr/6
u,wu=leggauss(120)
u=-.75+u/4
wu=wu/4
zeta=lambda c: 3840*np.maximum(-c-.5,0)**4*np.maximum(c+1,0)
norm=wu@zeta(u)/2
def phi(r):
    return np.maximum(1-36*(r-.5)**2,0)**4
def cap(x,a,wrong):
    r=np.linalg.norm(x,axis=-1)
    u=x[...,2]/r
    amp=phi(r)*zeta(u)/norm
    if not wrong:
        amp*=r/(r-a*u)
    return (x-np.array([0.,0.,a]))*amp[...,None]
x=np.stack((r[:,None]*np.sqrt(1-u*u),np.zeros((len(r),len(u))),r[:,None]*u),axis=-1)
vol=2*np.pi*wr[:,None]*wu*r[:,None]**2
pred=8*np.pi*(wr@(r**4*phi(r)))
for a in (0.,.06,1.45,1.e4):
    def calc(wrong):
        h=2.e-6
        obs=-sum((cap(x+h*e,a,wrong)-cap(x-h*e,a,wrong))[...,i]
                for i,e in enumerate(np.eye(3)))/(2*h)
        sig=np.sum(obs*vol*r[:,None]**2)
        dec=np.exp(-np.linalg.norm(x-np.array([0.,0.,a]),axis=-1)/(1+a))
        return sig/pred,np.sum(obs*vol*dec),np.max(abs(obs))
    ans,signed,peak=calc(False)
    raw,_,badpeak=calc(True)
    print('center %8.2f  ratio %.8f decreasing %+.5e  omitted denominator %.6g  peaks %.4g %.4g'%(
      a,ans,signed,raw,peak,badpeak))
    assert abs(ans-1.)<1.e-6 and signed<0 and peak<1.e3
    if a>=1: assert abs(raw-1.)>1
print('PASS uniform cap flux, displaced decreasing sources and divergent unnormalized comparison')

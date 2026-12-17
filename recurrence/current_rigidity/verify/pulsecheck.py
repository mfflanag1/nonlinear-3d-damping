"""Sharpness of the *estimate* from endpoint observations.
Integrate signed densities, then reconstruct the radial correction by Gauss.
These are auxiliary prescribed pulses, not a self-consistent evolution.
"""
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
import numpy as np
def trial(P):
    d=1./P**2
    def density(r):
        v=(r/d)**2
        return (3-10*v+7*v*v) if r<=d else 0.
    def field(r):
        return quad(lambda x:x*x*density(x),0.,min(d,r),epsabs=1.e-13*min(d,r)**3,epsrel=1.e-11)[0]/r**2
    assert abs(field(2*d))<1.e-12*d
    peak=-minimize_scalar(lambda u:-field(d*u),bounds=(0.,1.),method="bounded").fun
    space=quad(lambda r:4*np.pi*r*r*field(r)**2,0,d,epsabs=1.e-45,epsrel=2.e-10)[0]
    def b(t):
        r=abs(t-round(t/P)*P)
        if r<=.5:return 1.
        if r>=1.:return 0.
        z=2*r-1
        return .5*(1+np.cos(np.pi*z))
    average=space*2*quad(lambda t:b(t)**2,0,1.,points=[.5])[0]/P
    costs=[]
    for a in [-.5,-.1,.5]:
        for end in [P-.5,P+.35,P+.5]:
            for moment in [lambda t:t-a,lambda t:end-t]:
                costs.append(peak*quad(lambda t:moment(t)*(1-b(t)),a,end,
                                      points=[.5,1.,P-1.,P-.5])[0])
    print('P %d moment %.6g mean %.6g scaled %.6g weaker %.6g'%(
        P,min(costs),average,P**11*average,P**10*average))
    assert min(costs)>.08
    return average
periods=np.array([12.,24.,48.,96.,192.])
values=np.array([trial(p) for p in periods])
slope=-np.polyfit(np.log(periods),np.log(values),1)[0]
assert abs(slope-11.)<1.e-8
assert (periods**10*values)[-1]<.1*(periods**10*values)[0]
print('PASS time moments with fixed thresholds and integrated mass cancellation, exponent ten fails')

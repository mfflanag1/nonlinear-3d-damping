"""Directly build the cancelling convolution at the quadrature level.
Check step and primitive against the three frozen transverse-velocity factors.
"""
import numpy as np
from scipy.special import roots_legendre
# smooth compact kernel. Obtain moments and coefficients by direct quadrature.
x,w=roots_legendre(122)
def bump(x):
    y=np.maximum(1.e-15,1.-x*x)
    return np.exp(-1./y)
norm=w@bump(x)
r=np.array([1.,.7,.4])
M=np.array([[(w@(bump(x)*(x*a)**k))/norm for a in r] for k in (0,2,4)])
co=np.linalg.solve(M,np.array([1.,0.,0.]))
def integrate(a):
    # Independent real-space double quadrature. K(s) on the positive half-line
    # is the upper tail of the filter. P(s) is minus the integrated upper tail.
    vals=np.zeros(3)
    for radius,weight in zip(r,a):
        s=radius*.5*(1+x)
        lo=s[:,None]/radius
        u=lo+(1-lo)*(1+x[None,:])/2
        weights=bump(u)*w[None,:]*(1-lo)/2/norm
        K=weights.sum(axis=1)
        P=-(weights*(radius*u-s[:,None])).sum(axis=1)
        vals+=weight*radius*np.array([w@(s*K),w@P,w@(s*s*P)])
    return vals
ok=integrate(co)
bad=integrate([1,0,0])
print('maximum surviving moment %.5g ordinary kernel minimum %.5g'%(max(abs(ok)),min(abs(bad))))
assert max(abs(ok))<1.e-10 and min(abs(bad))>.0001
print('PASS transverse terms killed by signed filter, ordinary mollification leaves the leading terms')

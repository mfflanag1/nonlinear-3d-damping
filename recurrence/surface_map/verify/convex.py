"""Stress the two convexity mechanisms with nonlinear degree-one sphere maps.
A conformal map is the control for the pointwise singular value step.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
u,w=leggauss(200)
a=1.56
c=a-1
def compute(A):
    lam=np.linalg.svd(A,compute_uv=False)
    J=lam.prod(axis=-1)
    det=np.prod(a*lam**2-c,axis=1)
    assert np.min(lam)>np.sqrt(c/a)
    exact=(w@(J/det**.5))/2
    conformal=.5*w@(J/(a*J-c))
    wrong=.5*w@(J/(a*J+c))*(a+c)
    return np.array([.5*w@J,exact,conformal,wrong])
for z in (.07,.24,.38):
    # Meridional conformal transformation u -> (u+z)/(1+zu).
    t=np.sqrt(1-z*z)/(1+z*u)
    mats=np.einsum('i,jk->ijk',t,np.eye(2))
    base=compute(mats)
    # Compose on the incoming side with longitude shear by 0.12 cos(theta).
    mats[:,1,0]=t*.12*(1-u*u)
    vals=compute(mats)
    print('z %.2f area %.8f ratio %.8f conformal %.8f  wrong sign %.8f'%(z,*vals))
    assert abs(base[1]-base[2])<1.e-10 and abs(vals[0]-1)<1.e-12
    assert vals[1]>vals[2]+1.e-4 and vals[2]>1 and vals[3]<1
# Angle Jensen from direct z quadrature. Constants chosen to make the shift strictly positive.
theta=2*np.pi*(np.arange(213)+.12)/213
m=1.+.38*np.sin(theta)
b=.27+.2*np.cos(theta-.51)
k=2.35
s=(1+u[:,None])/2
direct=.5*w@(np.sqrt(1-s)*np.maximum(m*s-b,0)**k)
base=.5*w@(np.sqrt(1-s)*s**k)
measured=direct*m/base.item()
pred=m**(-.5)*np.maximum(m-b,0)**(k+1.5)
unweighted=direct/base.item()
print('circle max error %.3e   mean %.6f Jensen %.6f  Jacobian error %.5f'%(
    max(abs(measured-pred)),measured.mean(),(1-b.mean())**(k+1.5),max(abs(unweighted-pred))))
assert max(abs(measured-pred))<2.e-6 and measured.mean()>(1-b.mean())**(k+1.5)+.1
assert max(abs(unweighted-pred))>.1
print('PASS sphere area and angular Jensen, sign and omitted Jacobian detected')

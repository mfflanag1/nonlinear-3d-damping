"""Integrate the two opposite lines in physical space and average their
orientation on the fixed-J plane. Detect the second circle average.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
# Integrate the direction of q and the extra orbital rotation.
c,w=leggauss(72)
phi=2*np.pi*np.arange(100)/100
z,t=np.meshgrid(c,phi,indexing='ij')
r=np.sqrt(1-z*z)
q=np.stack((r*np.cos(t),r*np.sin(t),z),axis=-1)
def Y(q):return q[...,0]**2-q[...,1]**2
def avg(f):return 2*np.pi*(w@f.mean(axis=1))
for i in range(3):
    a=np.eye(3)[i]
    j=np.cross(q,a)
    n=j/np.linalg.norm(j,axis=-1)[...,None]
    v=np.cross(n,q)
    P=sum(Y(np.cos(t)*q+np.sin(t)*v) for t in phi[:])/len(phi)
    val=avg(Y(q)-P)
    single=-avg(Y(n))/2
    print('axis %d  original %.7f  projected %.7f  difference %+.7f predicted %+.7f'%(
        i,avg(Y(q)),avg(P),val,-np.pi*Y(a)))
    assert abs(val+np.pi*Y(a))<.01
    if i!=2:
        assert abs(val-single)>5 and abs(2*val+np.pi*Y(a))>3
# Direct compact 3D Gaussian spatial integral vs straight path parameter.
# H(J,q) test factor 1+Y(q)/4. The change of variables gives s_E, not s_E^2.
for s in (.39,1.7):
    x,w=leggauss(96)
    t=8*x/s
    J=(1+x)*4*s
    time=(8/s)*(w@np.exp(-(s*t)**2))
    fiber=2*np.pi*(4*s)*(w@(J*np.exp(-(J/s)**2)))
    obs=time*fiber
    print('speed %.2f line integral %.8f direct %.8f  wrong Jacobian %.8f'%(
          s,obs,np.pi**1.5*s,np.pi**1.5*s*s))
    assert abs(obs-np.pi**1.5*s)<1.e-10 and abs(obs-np.pi**1.5*s*s)>1
print('PASS plane averaging quadrupole sign and line measure, missing circle and Jacobian detected')

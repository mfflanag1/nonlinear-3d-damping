"""Degree-two test of Cartesian precession through a diameter.
Resolve a quadratic harmonic by sampling actual rotations on the circle."""
import numpy as np
from scipy.spatial.transform import Rotation

S=np.diag([1.,-.35,-.65])
r=np.array([.7,-.8,.3])
v=np.outer(r,r)-np.eye(3)*(r@r)/3
def cross(a):
    x,y,z=a
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
def mat(a):
    c=cross(a)
    return -1j*(np.kron(c,np.eye(3))+np.kron(np.eye(3),c))
def angle(a,z):
    j=np.linalg.norm(a)
    n=a/j
    t=np.arange(32)*2*np.pi/32
    pos=Rotation.from_rotvec(t[:,None]*n).apply(r)
    signal=np.einsum('ni,ij,nj->n',pos,S,pos)
    coeff=np.fft.fft(signal)/32
    return sum(coeff[m]/(m*j-z) for m in range(-2,3))
def cart(a,z):
    R=np.linalg.inv(mat(a)-z*np.eye(9))
    return S.ravel()@R@v.ravel(),R
direction=np.array([.32,-.21,.64])
for j in [1.,.01,1e-6,1e-10,0.]:
    a=j*np.array([.14,.42,-.63])
    z=.008+.037j
    direct,R=cart(a,z)
    if j:
        assert abs(direct-angle(a,z))<2e-11
    derivative=-S.ravel()@R@mat(direction)@R@v.ravel()
    h=2e-7
    numerical=(angle(a+h*direction,z)-angle(a-h*direction,z))/(2*h)
    err=abs(derivative-numerical)/max(1.,abs(derivative))
    bad=abs(derivative+numerical)/max(1.,abs(derivative))
    print("j scale %.0e   normalized gradient error %.3g   sign control %.3g"%(j,err,bad))
    assert err<2e-7 and bad>.5
print("PASS Cartesian resolvent derivative agrees with independent rotation quadrature through j=0")

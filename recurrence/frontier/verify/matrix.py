"""Check the Cartesian derivative of an angular resolvent through L=0.
Uses the analytic spin matrices and Cartesian velocities. The coefficients
model the regular expansion allowed in the text. A frozen-axis derivative
misses a finite off-diagonal term even arbitrarily close to a diameter.
"""
import numpy as np
from numpy.linalg import inv,norm
def generators(l):
    m=np.arange(-l,l+1)
    raising=np.diag(np.sqrt(l*(l+1)-m[1:]*(m[1:]-1)),-1)
    return np.array([.5*(raising+raising.T),-.5j*(raising-raising.T),np.diag(m)])
def run(l,hj):
    n=5
    x=np.array([.75,-.35,.64])
    v=.28*x+hj*np.array([-.2,.54,-.35])
    dv=np.cross(x,np.array([-.2,.54,-.35]))+.04*x
    A=generators(l)
    Z=np.identity(2*l+1)
    zeta=3.11+.08j
    def spin(L):
        return np.einsum('i,ijk->jk',L,A)
    def data(v):
        E=.5*(v@v)-.63
        L=np.cross(x,v)
        radial=.58-.16*E+.1*(L@L)
        ratio=.31+.08*E-.12*(L@L)
        return L,ratio,(n*radial-zeta.conjugate())*Z+spin(ratio*L)
    L,q,M=data(v)
    dE=v@dv
    dL=np.cross(x,dv)
    dq=.08*dE-.24*L@dL
    dnu=-.16*dE+.2*L@dL
    R=inv(M)
    exact=-R@(n*dnu*Z+spin(q*dL+dq*L))@R
    h=2.e-7
    fd=(inv(data(v+h*dv)[2])-inv(data(v-h*dv)[2]))/(2*h)
    bad=-R@(n*dnu*Z+spin(q*(dL@L)/(L@L)*L+dq*L))@R
    return norm(fd-exact)/norm(fd),norm(fd-bad)/norm(fd),norm(exact,2)
for l in (2,7,16,33):
    for h in (.2,.00001,1.e-10):
        diff,bad,size=run(l,h)
        print('l=%2d  offset %.0e  full %.2e  frozen %.5f  norm %.7f'%(l,h,diff,bad,size))
        assert diff<5.e-7 and bad>.15
# Orthogonality after factoring non-invariant velocities, using finite Fourier packets.
t=2*np.pi*np.arange(257)/257
ns=np.array([-3,0,1,6])
amplitudes=np.array([.4-.2j,1.,.6+.2j,-.3j])
f=amplitudes[:,None]*np.exp(1j*np.outer(ns,t))
velocity=.8+.5*np.cos(t)
diag=np.sum(abs(amplitudes)**2)
truth=np.mean(abs(f.sum(axis=0))**2)
mixed=np.mean(abs(velocity*f.sum(axis=0))**2)
fake=np.mean(np.sum(abs(velocity*f)**2,axis=0))
assert abs(truth-diag)<1.e-13 and abs(mixed-fake)>.35
print('factored %.7f   mixed %.7f   false diagonal %.7f'%(truth,mixed,fake))
print('PASS regular matrix derivative and factored orthogonality, both shortcuts rejected')

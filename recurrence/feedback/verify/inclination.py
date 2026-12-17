"""Perturb Cartesian velocities on a Kepler ring by its own quadrupole field.
Recompute the new orbital planes and the actual time averages on those ellipses.
"""
import numpy as np
from scipy.special import roots_legendre
from numpy.linalg import norm
def unit(x):
    return x/norm(x,axis=-1,keepdims=True)
def dot(x,y):
    return np.sum(x*y,axis=-1)
def trial(ecc,N,t):
    ang=2*np.pi*(np.arange(N)+.5)/N
    x,y=np.cos(ang),np.sin(ang)
    j=np.sqrt(1+ecc)
    r=(1+ecc)/(1+ecc*x)
    clock=r*r/sum(r*r)
    n=np.stack([x,y,0*x],axis=1)
    X=n*r[:,None]
    V=np.stack([-y,x+ecc,0*x],axis=1)/j
    # Shell sum on a staggered grid avoids a force convention at equality.
    phi=2*np.pi*(np.arange(2*N)+.5)/(2*N)
    radius=(1+ecc)/(1+ecc*np.cos(phi))
    mat=np.minimum.outer(r,radius)**2/np.maximum.outer(r,radius)**3
    deriv=mat*np.where(r[:,None]<radius,2.,-3.)/r[:,None]
    src=-radius**2/sum(radius**2)*np.cos(2*phi)/5
    U,dU=mat@src,deriv@src
    v=.75*clock@(U*np.cos(2*ang))
    eps=.52
    A=clock@r**-3
    predicted=4/35*v*A/j*eps**2*np.cos(2*t)*np.sin(2*t)
    z,w=roots_legendre(7)
    a=2*np.pi*np.arange(12)/12
    z,w,a=np.repeat(z,len(a)),np.repeat(w/24,len(a)),np.tile(a,len(z))
    axis=np.stack([np.sqrt(1-z*z)*np.cos(a+t),np.sqrt(1-z*z)*np.sin(a+t),z],axis=1)
    law=(1+eps*(1-z*z)*np.cos(2*a))*w
    u=axis@n.T
    gravity=(-dU[None,:,None]*(1.5*u*u-.5)[:,:,None]*n-
        (3*u*U/r)[:,:,None]*(axis[:,None,:]-u[:,:,None]*n))*(eps*np.cos(2*t))
    def post(kick,tilt):
        vel=V+kick*gravity
        L=np.cross(X,vel)
        p=np.cross(vel,L)-n
        b=unit(p)
        other=np.cross(unit(L),b)
        if not tilt:
            b=np.broadcast_to([1.,0,0],p.shape)
            other=np.broadcast_to([0.,1,0],p.shape)
        X1=dot(axis[:,None,:],b)
        X2=dot(axis[:,None,:],other)
        e=norm(p,axis=2)
        g=dot(L,L)
        num,den=0.,0.
        for ph in 2*np.pi*np.arange(48)/48:
            h=1.5*(X1*np.cos(ph)+X2*np.sin(ph))**2-.5
            dr=g/(1+e*np.cos(ph))
            num+=h/dr
            den+=dr*dr
        return num/den
    step=1.e-4
    def observed(tilt):
        return law@((post(step,tilt)-post(-step,tilt))@clock)/(2*step)
    live=observed(True)
    held=observed(False)
    print('e %.2f time %.3f direct %.9e predicted %.9e fixed plane ratio %.5f'%(
        ecc,t,live,predicted,held/predicted))
    assert abs(held/predicted-1)>.9
    return abs(live/predicted-1)
for e in (.15,.37,.58):
    for t in [.24,1.18]:
        coarse=trial(e,160,t)
        fine=trial(e,320,t)
        assert fine<.00007 and 3.8<coarse/fine<4.2
print('PASS direct perturbed Kepler ellipses, fixed plane control fails')

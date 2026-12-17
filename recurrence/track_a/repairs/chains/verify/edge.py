"""Test the actual composition H0 Psi^-1 Halpha Psi in the lab frame.
Integrate one prescribed two-wave potential on several low-j spheres.
There is a nontrivial exact control. A co-rotating single wave plus
the matching dipole preserves the launch even at small j.
"""
import numpy as np
from scipy.special import roots_legendre
from numpy import cos,sin,pi,sqrt

def check(eta,m,y,steps,extra=0.):
    # integrate in j dj and normalized area. lambda+ = x = b = 1.
    lm=-.021
    T=m*pi/(2*(1-lm))
    j,wj=roots_legendre(5)
    j=eta*(1+.08*j)
    wj=.08*eta*j*wj
    z,w=roots_legendre(14)
    theta=2*pi*np.arange(32)/32
    j,z,theta=np.broadcast_arrays(j[:,None,None],z[None,:,None],theta[None,None,:])
    weight=wj[:,None,None]*w[None,:,None]/64
    n=np.stack([sqrt(1-z*z)*cos(theta),sqrt(1-z*z)*sin(theta),z])
    def q(a):
        return j*a[2]+eta*(1+y)*(a[0]*a[0]-a[1]*a[1])
    def rhs(t,r):
        C=cos(2*t)+lm*y*cos(2*lm*t)
        S=sin(2*t)+lm*y*sin(2*lm*t)
        X,Y,Z=r
        da=-2*eta*(C*X+S*Y)/j
        db=-2*eta*(S*X-C*Y)/j
        return np.stack([db*Z,-da*Z,da*Y-db*X])
    def flow(a,t0,dt):
        for i in range(steps):
            t=t0+i*dt
            k=rhs(t,a)
            k2=rhs(t+dt/2,a+dt*k/2)
            k3=rhs(t+dt/2,a+dt*k2/2)
            k4=rhs(t+dt,a+dt*k3)
            a=a+(dt/6)*(k+2*k2+2*k3+k4)
        return a
    def reflect(a,alpha):
        C,S=cos(2*alpha),sin(2*alpha)
        x,y,z=a
        return np.stack([C*x+S*y,S*x-C*y,z])
    r=reflect(flow(reflect(flow(n,0.,T/steps),T+extra),T,-T/steps),0.)
    assert np.max(abs(np.sum(r*r,axis=0)-1))<5.e-8
    return sqrt(np.sum(weight*(q(n)-q(r))**2))/eta**2

if __name__=="__main__":
    for m in [1,2,3]:
        control=check(.006,m,0.,210*m)
        first=check(.006,m,.29,170*m)
        second=check(.003,m,.29,300*m,pi/2)
        assert control<1.e-6 and first>.01 and abs(second/first-1)<1.e-5
        print(f"m={m} normalized errors {first:.6f} {second:.6f} co-rotating control <1e-6 {control<1.e-6}")
    print("PASS lab frame, halved eta, pi/2 shift, refined step and single-wave control")

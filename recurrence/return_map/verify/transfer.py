"""Test the enclosed-mass identity with the original derivative on the coefficient."""
import numpy as np
from osc import Model
from numpy.polynomial.legendre import leggauss

def run(k):
    h=Model(k)
    x,wt=leggauss(72)
    r=1.06
    W=.41
    w=.08+W*x
    b=(1-x*x)**4*(1+.32*x)
    db=((1-x*x)**4*.32-8*x*(1-x*x)**3*(1+.32*x))/W
    L=.17
    E=(w**2+(h.B(r*r)+L)/(r*r))/2
    assert np.max(E)<h.e0
    init=np.array([r*r+0*w,r*w,0*w,r+0*w,0*w,r+0*w])
    def flow(z):
        s,p,a,d,e,l=z
        D=h.D(s)
        return np.array([2*p,2*E-h.P(s),2*d,2*w-D*a,2*l,-D*e])
    def step(z,dt):
        k1=flow(z)
        k2=flow(z+dt*k1/2)
        k3=flow(z+dt*k2/2)
        k4=flow(z+dt*k3)
        return z+dt*(k1+2*k2+2*k3+k4)/6
    z=init.copy()
    dt=.005
    for i in range(1,1401):
        z=step(z,dt)
        if i in (260,770,1400):
            y=np.sqrt(z[0])
            D=z[2]/(2*y)
            wrong=z[4]/(2*y)
            # h(y)=y*exp(-0.5*y^2) has a known primitive to infinity
            test=np.exp(-.5*z[0])
            orig=W*wt@(db*test)
            trans=W*wt@(b*test*y*D)
            bad=W*wt@(b*test*y*wrong)
            print(f"k={k:.2f} lag={dt*i:.2f} pair={orig:+.7f} difference={abs(trans-orig):.2g} wrong variation={abs(bad-orig):.3g}")
            assert abs(trans-orig)<1.e-7 and abs(bad-orig)>.0001
            assert abs(orig+trans)>.001
    # Symplectic reverse in physical (r,w) at positive angular momentum
    w0=.27
    E0=(w0*w0+(h.B(r*r)+L)/(r*r))/2
    t=13.6
    _,(s0,p0),A=h.shoot(r*r,r*w0,E0,t,False,True)
    y=np.sqrt(s0)
    _,(s1,p1),B=h.shoot(s0,-p0,E0,t,False,True)
    d1=(A[0,1]*r+A[0,2]*w0)/(2*y)
    d2=(B[0,1]*y-B[0,2]*p0/y)/(2*r)
    print(f"reverse residual={abs(d1-d2):.2g} sign control={abs(d1+d2):.4f}")
    assert max(abs(s1-r*r),abs(p1+r*w0),abs(d1-d2))<2.e-7 and abs(d1+d2)>.05
for k in [1.01,1.5,2.5,3.45]:
    run(k)

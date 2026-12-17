"""Test the off-centre quadratic budget by direct angle/time cubature.
No nonlinear equations are solved here. The scattering phase is prescribed.
"""
import numpy as np
from orb import Model,torus

p=np.array([1.,1.,1.,-1.])/2
T,L,D=34.,12.,1.4
offsets=np.array([-1.2,-.3,0.,.55,1.9,2.8,8.4])
def test(k):
    m=4
    E,o,oe,x,r,wb,V=torus(Model(k,.008),.00011,1.22,8192)
    a=2*np.mean(wb*np.sin(m*x))
    v=2*np.mean(V*np.cos(m*x))
    c=-oe*a*a/(2*o)
    theta=(2*np.pi/144)*np.arange(144)
    # Use independently measured potential for the test and wb for the input.
    factors=[]
    for u in offsets:
        t=2*T+L+u
        def read(s,phase):
            A=a*np.sin(m*(theta-o*(s+L)))
            B=sum(ch*2*m*o*c*np.sin(2*m*(theta-o*(s-T-h*D))+phase) for h,ch in enumerate(p))
            w=-m*v*oe*np.sin(m*(theta-o*(s-t)))
            return np.mean((A+B)**2*w)
        # Integrate on each leg before subtracting the initial endpoint.
        tau=(np.arange(19)+.5)/19
        pre=np.mean([read(T*s,0.) for s in tau])
        post=np.mean([read(T+(t-T)*s,.61) for s in tau])
        base=.5*(pre+post*(t-T)/T)
        full=base-.5*t/T*read(0.,0.)
        def kernel(v):
            return m*o*c*c*(np.sin(.61-m*o*v)+np.sin(m*o*v))
        pred=(t-T)/T*sum(ch*kernel(u-2*h*D) for h,ch in enumerate(p))
        half=(t-T)/T*sum(ch*kernel(u-h*D) for h,ch in enumerate(p))
        factors.append([full,pred,base,half,pred*T/(t-T)])
    left,right,omit,shift,no_length=np.array(factors).T
    def err(z):
        return np.linalg.norm(z-left)/np.linalg.norm(left)
    print(f"k={k:.2f} residual={err(right):.3e} no_initial={err(omit):.3f} wrong_shift={err(shift):.3f} no_length={err(no_length):.3f}")
    assert err(right)<1.e-6 and min(map(err,[omit,shift,no_length]))>.1
for k in (1.15,1.5,2.8,3.4):
    test(k)
print("PASS off-centre height budget on stellar orbits, initial endpoint, spacing and duration controls")

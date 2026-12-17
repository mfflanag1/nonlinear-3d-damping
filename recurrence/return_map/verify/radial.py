"""Sharp critical passages with zero angular momentum."""
from retime import Lift
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import numpy as np
x,w=leggauss(120)
def test(k):
    l=Lift(k)
    h=l.h
    a,b=.73,2.7
    T,d=h.period(0,b*b,True)
    E,DE=h.Eder(0,b*b)
    TE=d[1]/DE[1]
    def J(z,p):
        # tangent variable makes H asymptotically linear
        t=.5*(1+x)*z
        s=b*b*t*t/(1+t*t)
        return z/2*w@(b/(1+t*t)**1.5/(2*E-h.B(s)/s)**(p/2))
    za=a/np.sqrt(b*b-a*a)
    pi=np.sqrt(2*E*a*a-h.B(a*a))
    ratios=[]
    for n in [1,8,32]:
        z=brentq(lambda z:J(z,3)-J(za,3)-n*TE,za,2000.)
        y=b*z/np.hypot(1.,z)
        t=n*T+J(z,1)-J(za,1)
        _,q,A=h.shoot(a*a,pi,E,t,False,True)
        # varying physical initial w changes p and E
        crit=a*A[0,1]+pi/a*A[0,2]
        bad=a*A[0,1]
        assert abs(crit)<.002 and abs(bad)>.01
        assert abs(q[0]-y*y)<1e-7 and q[1]>0.
        _,qback,B=h.shoot(y*y,-q[1],E,t,False,True)
        reverse=y*B[0,1]-q[1]/y*B[0,2]
        assert abs(reverse)<.002
        # z derivative at fixed E along j=0, with criticality
        def rate(r,p):
            return 2*p/(l.q(r*r)*np.sqrt(l.F(r*r)))
        gain=rate(a,pi)/rate(y,q[1])
        ratios.append(gain/n)
        print(f"k={k:.2f} m={n:2d} gain={gain:.6f} residual={abs(crit):.2g} reversed={abs(reverse):.2g} fixed-E control={abs(bad):.4g}")
    assert abs(ratios[-1]/ratios[-2]-1)<.12
for k in [1.01,1.5,2.5,3.45]:
    test(k)

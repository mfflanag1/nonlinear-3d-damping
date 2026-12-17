"""Critical opposite turns only at fixed cutoff energy and a circular check."""
from scipy.optimize import brentq
from retime import Lift
import numpy as np
for k in (1.01,1.5):
    l=Lift(k)
    h=l.h
    for frac in (.0001,.21,.89):
        u=frac*l.c
        v=brentq(lambda v:l.F(v)-l.F(u),l.c,h.star.R**2+1.e-6)
        T=h.period(u,v,True)[0]
        _,R,A=h.shoot(u,0,l.e0,T/2,False,True)
        # Free initial p is the tangent coordinate on the velocity disk.
        # The independent E normal is critical for the full disk only if zero.
        zrow=A[0,0]*l.q(u)/l.q(v)
        err=max(abs(zrow+1),abs(R[0]-v),abs(A[0,1]))
        assert err<1e-5 and abs(A[0,2])>.1 and abs(A[0,0]+1)>.005
        print(f"k={k:.2f} fraction={frac:.4f} cutoff error={err:.2g} raw slope={A[0,0]:+.5f} energy normal={A[0,2]:.4f}")
    s=.4*l.c
    E=h.P(s)/2
    T=2*np.pi/np.sqrt(2*h.D(s))
    _,_,A=h.shoot(s,0,E,T,False,True)
    _,_,B=h.shoot(s,0,E,T/2,False,True)
    print(f"circle residual={max(abs(A[0]-[1,0,0])):.2g} half-turn control={abs(B[0,2]):.4f}")
    assert max(abs(A[0]-[1,0,0]))<1.e-7 and abs(B[0,2])>1

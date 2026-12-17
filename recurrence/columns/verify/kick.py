"""Compare an angle-averaged, imposed small kick to a freely transported source.
This tests the sign and coefficient of the large delay term, not self-consistency."""
from orb import Model,torus
import numpy as np
from scipy.optimize import brentq

def test(k):
    model=Model(k,.008)
    a,c=.00032,1.24
    E,om,oe,t,r,A,V=torus(model,a,c,4096)
    ell=2*a*E-model.B(a)
    def freq(e):
        def zero(s):
            return 2*s*e-model.B(s)-ell
        return 2*np.pi/model.period(brentq(zero,0.,.15),brentq(zero,.15,2.),True)[0]
    # Vary energy at fixed angular momentum using fresh turning points.
    dh=3.e-5
    df=(freq(E+dh)-freq(E-dh))/(2*dh)
    assert abs(df/oe-1)<3.e-6
    p=q=np.ones(1)
    for j in range(4):
        p,q=np.r_[np.sqrt(.75)*p,.5*q],np.r_[.5*p,-np.sqrt(.75)*q]
    m=5
    P=k*(model.e0-E)**(k-1)
    amp=2*np.mean(A*np.sin(m*t))
    prim=2*np.mean(V*np.cos(m*t))
    lag=2.371
    # Input at T-lag, uniformly dephased common part and output at T+lag.
    phase=np.arange(37)*2*np.pi/37
    incoming=prim*np.cos(m*(t[:,None]-phase-om*lag))
    def measured(strength):
        phi=t[:,None]+phase-om*lag+strength*df*A[:,None]
        terminal=sum(v*amp*np.sin(m*(phi+2*h*om)) for h,v in enumerate(p))
        return P*np.mean(incoming*terminal)
    step=1.e-4
    observed=(measured(step)-measured(-step))/(2*step)
    def field(sign):
        g=-P*m*oe*amp**2*sum(v*np.sin(2*m*(t-om*(lag-sign*h))) for h,v in enumerate(p))
        return np.mean(g*V)
    exact=field(1)
    bad=field(-1)
    err=abs(observed/exact-1)
    assert abs(exact)>1.e-10 and err<1.e-5 and abs(bad/exact-1)>.01
    print(f"k={k:.1f} centered slope={observed:.6e} dual field={exact:.6e} rel.diff={err:.1e} reflected/field={bad/exact:.3f}")
for k in (1.5,2.6,3.,3.3):
    test(k)
print("PASS impulse slope vs independent field pairing, fixed-angular-momentum variation and reversed-displacement control")

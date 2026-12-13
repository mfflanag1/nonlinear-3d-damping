"""Winding check of the annular-sector argument. Two FE potentials from
the actual static and edge forms, with a constant continuum slope on a
frequency interval. Unlike roots.py this test uses the logarithmic model,
and evaluates only the boundary, with no root solver. A reversed physical
jump is tested by reversing its whole response, preserving holomorphy."""
import numpy as np
from forms import grid
a,M=grid(1.5,26)
def count(m,s,p,ctrl=False):
    D=.2*m*a*np.array([-1,1])
    d=max(D)
    r,R=.47*d,1.6*d
    t=np.linspace(0.,1.,p+1)
    # High resolution across a narrow real-axis transition.
    xx=np.geomspace(1e-6*d**3,.6*d,p*8)
    z=np.r_[np.unique(np.clip(np.r_[r+(R-r)*t,d-xx,d,d+xx],r,R)),
            R*np.exp(.25j*np.pi*t), (R+(r-R)*t)*np.exp(.25j*np.pi),
            r*np.exp(.25j*np.pi*(1-t))]
    q=z*z
    # Upper boundary sign, log(-z^2) = 2 log(z) - i*pi.
    log=2*np.log(z)-1j*np.pi-np.log(.25-q)
    I=np.eye(2)
    F=I[None]-np.diag(D)[None]/z[:,None,None]
    F-=1j*(1-s)*q[:,None,None]*I[None]
    F+=(-1 if ctrl else 1)*s*(q*log)[:,None,None]*M[None]
    det=np.linalg.det(F)
    changes=np.angle(det[1:]/det[:-1])
    return changes.sum()/(2*np.pi),max(abs(changes))
for m in (1,-1):
    for s in (0.,.3,.7,1.):
        for n in (512,1024):
            w,step=count(m,s,n)
            assert abs(w-1)<1.e-8 and step<1.4
        print("sign %+d interpolation %.1f winding %.6f maximum step %.5f"%(m,s,w,step))
    wrong,step=count(m,1.,1024,True)
    assert abs(wrong)<1e-8 and step<1.4
    print("wrong response winding %.6f"%abs(wrong))
print("PASS two annular counts persist under deformation. Reversing the continuum term loses both.")

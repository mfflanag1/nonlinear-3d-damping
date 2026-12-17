"""Shift a thin vacuum collar on stellar actions at fixed turn ratio.
Test continuity through the edge using separately integrated orbits."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"fast"/"verify"))
from turns import Star
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

def sample(s,a,e):
    R=brentq(lambda R:s.turns(a,R)[1]-e,.2,7.99)
    j,E=s.turns(a,R)
    def rhs(t,Y):
        r,w,phi,avg=Y
        return [w,(j*j/r-s.mass(r))/r**2,j/r**2,r*r]
    def outer(t,Y):return Y[1]
    outer.terminal=True
    outer.direction=-1
    sol=solve_ivp(rhs,(0,150),[a*R,0.,0.,0.],method="DOP853",
                  events=outer,atol=1.e-13,rtol=2.e-12)
    assert sol.status==1
    return np.array([np.pi/sol.t[-1],sol.y[3,-1]/sol.t[-1]])
for k in [1.05,1.5]:
    s=Star(k)
    for a in [.05,.47,.92]:
        small=[]
        wrong=[]
        for d in [1.e-4,1.e-5,1.e-6]:
            left=sample(s,a,.5*d)
            shifted=sample(s,a,-2.5*d)
            small.append(abs(left-shifted)/d)
            wrong.append(abs(left[0]-sample(s,a,-np.sqrt(d))[0])/d)
        ratio=np.array(small)/small[-1]
        print("k %.2f  a %.2f  frequency slope %.4g, mean slope %.4g, wrong-width growth %.3f"%
              (k,a,*small[-1],wrong[-1]/wrong[0]))
        assert np.all((ratio>.91)&(ratio<1.09)) and wrong[-1]>7*wrong[0]
print("PASS collar translation at six action edges, larger shift loses frequency comparison")

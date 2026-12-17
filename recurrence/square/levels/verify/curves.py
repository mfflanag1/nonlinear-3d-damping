"""Keep the radial period fixed by shooting at the outer turn.
Measure independent and proportional characters from time integration."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"fast"/"verify"))
from turns import Star
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

for k in [1.07,1.5,2.5,3.35]:
    s=Star(k)
    def pair(a,R):
        j,E=s.turns(a,R)
        def rhs(t,Z):
            r,p,phi=Z
            return [p,(j*j/r-s.mass(r))/r**2,j/r**2]
        def turn(t,Z):return Z[1]
        turn.terminal=True
        turn.direction=-1
        sol=solve_ivp(rhs,[0,300],[a*R,0.,0.],events=turn,method="DOP853",
                      rtol=2.e-11,atol=1.e-13)
        assert sol.status==1
        return np.array([np.pi,2*sol.y[2,-1]-np.pi])/(2*sol.t[-1])
    base=pair(.45,1.8)[0]
    rows=[]
    for a in [.08,.19,.31,.45,.62,.77,.90]:
        R=brentq(lambda r:pair(a,r)[0]-base,.6,3.2,xtol=2e-10)
        assert s.turns(a,R)[1]<0
        rows.append(pair(a,R))
    B=np.array(rows)
    # (2,0) is the target, (1,1) independent, (4,0) proportional.
    indep=B[:,0]+B[:,1]
    parallel=4*B[:,0]
    print("k %.2f radial span %.2e independent span %.5f parallel span %.2e"%
          (k,np.ptp(2*B[:,0]),np.ptp(indep),np.ptp(parallel)))
    assert np.ptp(parallel)<2e-8 and np.ptp(indep)>.002
print("PASS four constant-period curves with proportional-character control")

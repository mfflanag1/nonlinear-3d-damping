"""Diagnostic radial shooting on a normalized k=1.5 Lane-Emden core.
Use convenient cutoff powers (not the Gevrey switches of the proof).
Integrate the full combined density including the crossing component
in the actual potential, then check two overlaps and an energy barrier.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq

def stop(r,Y):return Y[0]
stop.terminal=True
s=1.e-6
tr=solve_ivp(lambda r,V:[V[1],-2*V[1]/r-max(V[0],0)**3],
             (s,15),[1-s*s/6,-s/3],events=stop,rtol=2.e-13,atol=2e-15,
             method="DOP853")
R=tr.t_events[0][0]
M=-tr.y_events[0][0,1]*R*R
coreK=R**2*(M/R)**2
central=-1-R/M
c=1.05
outer=1.071
def solve(b,n):
    nodes,w=roots_legendre(n)
    def arr(a,z):
        l=(a+z)/2+(z-a)*nodes/2
        return l,w*(z-a)/2*(1-nodes**2)**4*(4*np.pi**2*np.sqrt(2)*beta(.5,3.5))
    l,W=arr(1.045,1.055)
    l2,W2=arr(.01,1.062)
    cutoff=-.5/l+.00005
    cutoff2=-1/outer+l2/(2*outer**2)
    def parts(r,U):
        main=r*r*coreK*max(-1-U,0)**3
        shell=3.e6*(W@np.maximum(cutoff-U-l/(2*r*r),0)**3)
        br=b*(W2@np.maximum(cutoff2-U-l2/(2*r*r),0)**3)
        return np.array([main,shell,br])
    def deriv(r,v):
        return [sum(v[1:])/r**2,*parts(r,v[0])]
    c0=coreK*(-1-central)**3
    out=solve_ivp(deriv,(s,1.15),[central+s*s*c0/6,s**3*c0/3,0.,0.],
                  method='DOP853',rtol=1.e-11,atol=1.e-14,max_step=.002,
                  dense_output=True)
    assert out.success
    def Wmin(j):
        r=brentq(lambda r:r*sum(out.sol(r)[1:])-j,.001,1.149)
        return out.sol(r)[0]+j/(2*r*r)
    overlap_core=min(-1,-1/outer+.05/(2*outer**2))-Wmin(.05)
    overlap_layer=min(-.5/c+.00005,-1/outer+c/(2*outer**2))-Wmin(c)
    gate=out.sol(1.08)[0]+1.062/(2*1.08**2)+1/outer-1.062/(2*outer**2)
    gap=parts(1.013,out.sol(1.013)[0])
    mass=out.y[1:,-1]
    print("b %.1e n %d mass %.8f %.4e %.4e overlaps %.4e %.4e gate %+.4e gap %.3e"%
          (b,n,*mass,overlap_core,overlap_layer,gate,sum(gap)))
    assert min(overlap_core,overlap_layer,gate)>1.e-6 and min(mass[:2])>0
    assert (gap[2]>0)==(b>0) and max(gap[:2])==0
    return np.array([overlap_core,overlap_layer,gate])
base=solve(0.,160)
small=solve(2.e-8,128)
smaller=solve(1.e-8,128)
fine=solve(1.e-8,256)
assert .48<np.linalg.norm(smaller-base)/np.linalg.norm(small-base)<.52
assert max(abs(fine-smaller))<1e-9
print("PASS actual coupled radial potential, bridge and empty-gap control.")

"""Signed apsidal chart from Cartesian trajectories. Compare both signs
and the j=0 mean against a separate Abel integral on a Lane-Emden star."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from turns import Star

star=Star(2.)
R0=2.6
E=-star.y(R0)[0]
def trace(j):
    R=brentq(lambda r:-star.y(r)[0]+.5*(j/r)**2-E,2.,2.9)
    def rhs(t,z):
        x,y,u,v=z
        r=np.hypot(x,y)
        force=star.y(r)[1]/r if r>1e-6 else -1./3.
        return u,v,force*x,force*y
    def outer(t,z):
        return z[0]*z[2]+z[1]*z[3]
    outer.direction=-1
    sol=solve_ivp(rhs,[0.,30.],[R,0.,0.,j/R],method="DOP853",dense_output=True,
                  events=outer,rtol=1.e-13,atol=1.e-14)
    T=sol.t_events[0][1]
    assert sol.success and 2*T<30.
    X,Y=sol.sol(T)[:2]
    angle=np.arctan2(-Y,-X)
    t=np.arange(65536)*2*T/65536.
    x,y=sol.sol(t)[:2]
    z=(x+1j*y)*np.exp(-1j*angle*t/T)
    # m=2 component of r cos(2 angle), regularized deep inside
    # the crossing on a scale much smaller than any tested |j|.
    h=z*z/np.sqrt(abs(z)**2+1e-14)
    return T,h.mean(),h[:len(h)//4].mean(),angle/T

def abel(a):
    def integrand(t):
        r=R0*(1-t*t)
        return 2*t*R0*r**a/np.sqrt(2*(E+star.y(r)[0]))
    return quad(integrand,0,1,epsabs=1.e-9)[0]

A0=abel(1)/abel(0)
T,a,c,rho=trace(0.)
print("diameter error %.3g radial period error %.3g"%(abs(a-A0),abs(T-2*abel(0))))
assert abs(a-A0)<2e-8 and abs(T-2*abel(0))<2e-8
bounds=[]
for j in [.08,.04,.02,.01,.005]:
    T,b,e,r=trace(j)
    U,d,f,s=trace(-j)
    ratio=abs(b-A0)/j**2
    control=abs(e-f)/j
    print("j %.4f slope %.6f parity %.1g quadratic ratio %.5f quarter odd/j %.6f"%
          (j,r/j,abs(b-d),ratio,control))
    assert abs(b-d)<1e-9 and abs(r+s)<1e-11 and r/j>.01 and control>.1
    bounds.append(ratio)
assert .01<min(bounds) and max(bounds)<10
assert bounds[-1]>bounds[0]*1.2
print("PASS Cartesian diameter, signed reversal, logarithmic growth diagnostic and broken-mean control")

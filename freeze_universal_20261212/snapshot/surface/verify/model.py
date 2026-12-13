"""Local numerical model. Normalized central units for a nonintegral power."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

N=2.75
def rhs(r,y):
    return [-y[1]/r**2,3*r**2*max(y[0],0.)**N]
def edge(r,y):return y[0]
edge.terminal=True
r0=1.e-6
eq=solve_ivp(rhs,(r0,12.),[1-r0**2/2,r0**3],events=edge,dense_output=True,
             method='DOP853',rtol=3.e-14,atol=2.e-16,max_step=.013)
assert eq.success and len(eq.t_events[0])==1
R=eq.t[-1]
S=R**2
g=eq.y[1,-1]/(2*R**3)
def y(s):return eq.sol(np.sqrt(s))[0]
def P(s):return 2*s*y(s)
def coeff(a,b):
    slope=(P(b)-P(a))/(b-a)
    return slope/2,np.sqrt(P(a)-slope*a)
def Q(a,b,s):
    # Stable near a,b by the midpoint derivative.
    def dd(c,z):
        close=abs(z-c)<1.e-5*(z+c)
        out=(P(z)-P(c))/np.where(close,1.,z-c)
        r=np.sqrt((z[close]+c)/2)
        if not len(r):return out
        u,m=eq.sol(r)
        out[close]=2*u-m/r
        return out
    return (dd(a,s)-dd(b,s))/(b-a)
nodes,weights=roots_legendre(112)
phi=(nodes+1)*np.pi/2
def td(a,b):
    e,j=coeff(a,b)
    s=a+(b-a)*np.sin(phi/2)**2
    q=Q(a,b,s)
    assert np.all(q>0)
    z0=np.sqrt(a*b)/j
    f=q**(-.5)
    return (np.pi/2*(weights@f),np.pi*(1+j*(weights@((f-z0)/s))/2))
def inner(b,rho):
    return brentq(lambda a:td(a,b)[1]/np.pi-rho,1.e-5,.49*b,xtol=2.e-11)


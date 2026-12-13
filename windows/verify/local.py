"""Check the local virial step on crossing trajectories including
a barely bound orbit beyond the equilibrium cutoff. Evaluate all terms
on independent time panels, splitting at the multiplier kink."""
import numpy as np
from star import Star,gauss
from scipy.integrate import solve_ivp

s=Star(1.5)
def test(E,d):
    r=.3*d
    T=1.71
    def accel(t,x):
        R=np.linalg.norm(x,axis=0)
        return -x*(s.mass(R)/R**3+.14*np.cos(5*t)/(R**2+.1)**1.5)
    def rhs(t,z):
        return np.r_[z[2:],accel(t,z[:2])]
    def event(t,z):
        return np.linalg.norm(z[:2])-d
    speed=np.sqrt(2*(E-s.U(r)))
    init=np.array([r,0.,0.,speed])
    sol=solve_ivp(rhs,[0,T],init,rtol=3e-12,atol=2e-14,
                  dense_output=True,method="DOP853",events=event,max_step=d/7)
    assert sol.success
    # Positive time dependent weight tests the transported source term.
    q=lambda t:1+.31*np.sin(8*t)
    dq=lambda t:2.48*np.cos(8*t)
    def moment(t):
        z=sol.sol(t)
        return q(t)*min(1,d/np.linalg.norm(z[:2]))*np.dot(z[:2],z[2:])
    change=moment(T)-moment(0.)
    grid=np.unique(np.r_[0.,sol.t_events[0],np.linspace(0,T,130),T])
    h=np.diff(grid)*.5
    a,b=gauss(22)
    t=(grid[:-1,None]+h[:,None]*(a+1)).ravel()
    wt=(h[:,None]*b).ravel()
    z=sol.sol(t)
    x=z[:2]
    v=z[2:]
    R=np.linalg.norm(x,axis=0)
    fac=np.minimum(d/R,1.)
    inn=lambda x,v:(x*v).sum(axis=0)
    rad=inn(x,v)
    moving=fac*(inn(v,v)-(R>d)*(rad/R)**2)
    assert min(moving)>-1e-10
    loc=wt@(q(t)*inn(v,v)*(R<d))
    grav=wt@(q(t)*fac*inn(x,accel(t,x)))
    src=wt@(dq(t)*fac*rad)
    err=abs(wt@(q(t)*moving)+grav+src-change)
    wrong=abs(wt@(q(t)*fac*inn(v,v))+grav+src-change)
    print("E %.2f d %.3f kinetic/d %.5f defect/d %.2g wrong/d %.3f"%
          (E,d,loc/d,err/d,wrong/d))
    assert err<d*1e-7 and wrong>d
    return loc/d
for E in (-1.7,-.46):
    a=[test(E,d) for d in (.04,.02,.01)]
    assert max(a)/min(a)<1.4 and min(a)>.1
print("PASS moving-field local virial with source and wrong exterior Jacobian.")

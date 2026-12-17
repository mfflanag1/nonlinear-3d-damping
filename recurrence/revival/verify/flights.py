"""True path tests in a prescribed time-dependent, noncentral field."""
import numpy as np
from orbits import Star
from scipy.integrate import solve_ivp
star=Star(1.5)


def trace(b,hot):
    E=1.+.56*(star.esc-1) if hot else .42
    T=1/b
    def rhs(t,z):
        q,p=z[:3],z[3:6]
        r=np.linalg.norm(q)
        F=-q*(star.phi(r,1)/r if r<=star.R else star.M/r**3)
        y=q/b-np.array([.35*np.cos(t),.11*np.sin(t),0.])
        h=max(1.-y@y/.55**2,0.)
        D=b**3*6*y*h**4
        return np.r_[p,F+D,np.linalg.norm(D)]
    def cross(t,z): return z[:3]@z[:3]-b*b
    def inner(t,z): return z[:3]@z[:3]-(star.R+.15)**2
    def outer(t,z): return z[:3]@z[:3]-(star.R+.55)**2
    def start(energy):
        x=np.array([0.,.16*b,.09*b])
        return np.r_[x,np.sqrt(2*(energy-star.W(np.linalg.norm(x)))),0.,0.,0.]
    end=T if not hot else min(T,18.)
    sol=solve_ivp(rhs,[0.,end],start(E),rtol=3.e-11,atol=1.e-13,method='DOP853',
                  events=(cross,inner,outer),max_step=min(.06,.9*b))
    assert sol.success
    t=sol.t_events[0]
    visit=np.sum(np.diff(np.r_[0.,t,end])[::2])
    I=sol.y[-1,-1]
    j=np.linalg.norm(np.cross(sol.y[:3].T,sol.y[3:6].T),axis=1)
    speed=np.sqrt(np.sum(sol.y[3:6]**2,axis=0)+2*star.W(np.linalg.norm(sol.y[:3],axis=0)))
    drift=np.max(abs(speed-speed[0]))
    assert I<b and drift<1.01*I and max(j)<b and np.ptp(j)<1.01*b*I
    if hot:
        dwell=sol.t_events[2][0]-sol.t_events[1][0]
        assert .2<dwell<4 and .35<visit/b<1.2
        print(f"hot b {b:.4f}, central time/b {visit/b:.4f}, shell time {dwell:.5f}")
    else:
        cost=visit/(end*b)
        assert .25<cost<1.1 and not len(sol.t_events[1])
        print(f"bound b {b:.4f}, visits {len(t)//2+1}, fraction/b {cost:.5f}, "
              f"drift/impulse {drift/I:.4f}, shell time zero")


def volume(b):
    # Integrate the velocity restriction in cylindrical coordinates.
    # K(r) = 4 pi int_0^min(1,b/r) s acosh(1/s) ds for unit speed.
    r=np.geomspace(1.e-7,3.,8000)
    h=np.minimum(1.,b/r)
    kernel=2*np.pi*(h*h*np.arccosh(1/h)+1-np.sqrt(1-h*h))
    return np.sqrt(4*np.pi*np.trapezoid(kernel**2*r*r,r))/b**1.5


if __name__=="__main__":
    for b in (.05,.025,.0125):
        trace(b,True)
        trace(b,False)
    vals=[volume(b) for b in [.01,.001,.0001]]
    print("scaled source weights",np.round(vals,4))
    assert max(vals)<1.15*min(vals)
    print("PASS central residence, exterior detection and angular-cap weight")

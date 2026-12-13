"""Fixed-energy radial edge determinant from turning quadratures and real return times."""
import numpy as np
from star import Star,gauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

for k in (1.05,1.5,2.4,3.25):
    s=Star(k)
    a0=.54
    E=s.U(a0)
    T=s.period(0,a0**2,128)
    om=2*np.pi/T
    x,w=gauss(200)
    r=a0*np.sin(.25*np.pi*(1+x))
    q=2*(E-s.U(r))/(a0**2-r*r)
    q0=2*(E-s.U(0))/a0**2
    H=.5*np.pi*np.dot(w,(1/np.sqrt(q)-1/np.sqrt(q0))/r**2)
    h=.0002
    def radial(e):
        b=brentq(lambda r:s.U(r)-e,.2,.9)
        return 2*np.pi/s.period(0,b*b,100)
    pred=om*H*(radial(E+h)-radial(E-h))/(4*np.pi*h)
    # Independently solve the Cartesian IVP to the next apocenter.
    def freq(e,j):
        b=brentq(lambda r:s.U(r)+j*j/(2*r*r)-e,.2,.9)
        def rhs(t,y):
            r=np.linalg.norm(y[:2])
            return np.r_[y[2:],-s.mass(r)*y[:2]/r**3]
        def event(t,y):
            return np.dot(y[:2],y[2:])
        event.direction=-1
        sol=solve_ivp(rhs,[0,1.38*T],[b,0.,0.,j/b],events=event,
                      method='DOP853',rtol=2e-11,atol=2e-13,max_step=T/50)
        assert sol.success and len(sol.t_events[0])==2
        z=sol.y_events[0][-1]
        phi=np.arctan2(-z[1],-z[0])+np.pi
        return np.array([2*np.pi,phi])/sol.t_events[0][-1]
    j=.0005
    de=(freq(E+h,j)-freq(E-h,j))/(2*h)
    dj=(freq(E,1.5*j)-freq(E,.5*j))/j
    det=np.linalg.det(np.array([de,dj]))
    print("k %.2f H %.6g edge J %.7g Cartesian %.7g relative %.2g"%
          (k,H,pred,det,abs(det/pred-1)))
    assert pred<0 and abs(det/pred-1)<.004
    assert abs(det/(-pred)-1)>1.9
print("PASS four edge determinants from independent Cartesian apocenter returns.")

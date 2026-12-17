"""A family concentrating at the central turning scale, of constant
degree-two energy norm. The slow and diameter coefficients differ by
order sqrt(j), a sensitive endpoint of the real-axis estimate. Independent
straight-line prediction for the limiting coefficient. No ansatz for
the precession frequency is used in the trajectory integral."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from star import Star,gauss
from edge import diameter
x,w=gauss(112)
profile=lambda r:r**2*np.maximum(1-r/4,0.)**3
def quad(g,end):
    return .5*end*(w@g(.5*end*(1+x)))
pred=quad(lambda t:profile(np.hypot(1,t))*(1-t*t)/(1+t*t),np.sqrt(15.))+quad(profile,4.)
print("straight line scaled defect %.10f"%pred)
assert pred>.5
for k in (1.05,1.50,2.40,3.25):
    star=Star(k)
    R=1.25/star.rc
    E=star.U(R)
    v=np.sqrt(2*(E-star.U(0.)))
    T=diameter(star,E,144)[0]
    def flow(t,z):
        r=np.linalg.norm(z[:2])
        return np.r_[z[2:],-star.mass(r)*z[:2]/r**3]
    def apo(t,z):
        return np.dot(z[:2],z[2:])
    apo.direction=-1
    loss=[]
    for ratio in (.04,.01,.0025):
        ell=R*ratio
        j=ell*v
        rp=brentq(lambda r:star.U(r)+.5*(j/r)**2-E,.95*ell,1.1*ell,xtol=2.e-16)
        sol=solve_ivp(flow,[0.,.75*T],[rp,0.,0.,j/rp],method="DOP853",
                      events=apo,rtol=3e-13,atol=3e-15,dense_output=True,max_step=T/64)
        assert sol.success
        t=sol.t_events[0][0]
        X,Y=sol.sol(t)[:2]
        delta=2*np.arctan2(Y,X)
        assert np.pi<delta<2*np.pi
        om=(delta-np.pi)/t
        cap=brentq(lambda u:np.linalg.norm(sol.sol(u)[:2])-4*ell,0.,t)
        def measure(u):
            X,Y=sol.sol(u)[:2]
            return profile(np.hypot(X,Y)/ell)*np.cos(2*np.arctan2(Y,X)-om*u)
        slow=quad(measure,cap)/(t*np.sqrt(ell))
        radial=-2*quad(lambda r:profile(r/ell)/np.sqrt(2*(E-star.U(r))),4*ell)/(T*np.sqrt(ell))
        defect=slow-radial
        ratio_pred=defect*T*v/(2*np.sqrt(ell)*pred)
        loss.append(defect/j)
        print("k %.2f width %.4f ratio %.8f linear quotient %.5g"%(k,ratio,ratio_pred,loss[-1]))
    assert abs(ratio_pred-1)<.0002 and loss[-1]>3.5*loss[0]
print("PASS concentrated tests exhibit square-root loss. A linear-in-j norm bound fails this check.")

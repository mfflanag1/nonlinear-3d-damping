"""Compare full backward endpoints at a core observation under prescribed fields.
Independent diagnostic of the long orbit estimate. Neither path solves the
self-consistent PDE in this experiment.
"""
from orbits import Star
from scipy.integrate import solve_ivp
import numpy as np


def compare(star,b):
    T=b**(-1.5)
    r0=.22*b
    s=np.sqrt(2*(.37-star.W(r0)))
    start=np.array([r0,0.,0.,s])
    def trace(amplitude):
        def rhs(t,z):
            x,y,p,q=z[:4]
            r=np.hypot(x,y)
            L=star.phi(r,1)/r
            a,h=x/b,y/b
            cut=max(0.,1.-a*a-h*h)
            factor=amplitude*b**3*(1.+.38*np.sin(b*t))
            D1=factor*cut**4*(10*a*a-cut)
            D2=factor*cut**4*10*a*h
            return p,q,-x*L+D1,-y*L+D2,abs(p*D1+q*D2),abs(x*D2-y*D1)
        sol=solve_ivp(rhs,(T,0.),np.r_[start,0.,0.],method="DOP853",
                      rtol=1.e-11,atol=1.e-13,max_step=min(.09,1.2*b))
        assert sol.success
        x,y,p,q=sol.y[:4]
        energy=.5*(p*p+q*q)+star.W(np.hypot(x,y))
        return sol.y[:4,-1],np.ptp(energy),-sol.y[4,-1],-sol.y[5,-1]
    free=trace(0.)[0]
    actual,spread,work,torque=trace(1.)
    bigger=trace(1/b)[0]
    shift=np.linalg.norm(free-actual)/b**2
    neg=np.linalg.norm(free-bigger)/b**2
    print(f"b {b}, time {T:.2f}, shift/b^2 {shift:.5e}, "
          f"stronger {neg:.4f}, energy spread/absolute work {spread/work:.4f}, "
          f"absolute torque/(T b^5) {torque/(T*b**5):.4f}")
    assert shift<1. and neg>4*shift and spread<work and torque<3*T*b**5
    return shift,neg


if __name__=="__main__":
    star=Star(1.5)
    records=[compare(star,r) for r in [.10,.064,.04,.025]]
    print("PASS full backward comparison in a localized moving potential with amplified control")

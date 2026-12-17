"""Differentiate a three-dimensional crossing at fixed circle angle versus fixed time."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from orbits import Star,pi

def run(k):
    star=Star(k)
    def flight(x,v,theta,tfix=None):
        E=.5*(v@v)+star.W(np.linalg.norm(x))
        L=np.cross(x,v)
        H,B,*_=star.periods(E,np.linalg.norm(L),n=64)
        t=H*theta/pi if tfix is None else tfix
        def rhs(_,Z):
            r=np.linalg.norm(Z[:3])
            return np.r_[Z[3:],-star.phi(r,1)*Z[:3]/r]
        sol=solve_ivp(rhs,[0.,t],np.r_[x,v],rtol=2.e-12,atol=1.e-14,method="DOP853")
        y=Rotation.from_rotvec(-theta*B*L/pi).apply(sol.y[:3,-1])
        return y,t

    ratios=[]
    for b in (.05,.025,.0125):
        x=b*np.array([.31,.18,.32])
        v=np.array([-.42,.8,.24])
        angle=pi+.3*b
        y,t=flight(x,v,angle)
        assert np.linalg.norm(y)<1.5*b
        def diff(h,fix):
            return np.array([(flight(x,v+e,angle,fix)[0]-
                              flight(x,v-e,angle,fix)[0])/(2*h) for e in h*np.eye(3)]).T
        A=diff(5.e-5,None)
        P=diff(2.5e-5,None)
        W=diff(5.e-5,t)
        d=np.linalg.norm(P,2)/b
        wrong=np.linalg.norm(W,2)/b
        err=np.linalg.norm(P-A)/b
        print(f"k={k:.2f} b={b:.4f} angle derivative/b={d:.5f} fixed time/b={wrong:.4f} mesh drift={err:.2e}")
        assert err<.002 and d<3. and wrong>10*d
        ratios.append((d,wrong))
    assert ratios[-1][1]>3.7*ratios[0][1] and ratios[-1][0]<1.2*ratios[0][0]

for k in (1.15,2.95):
    run(k)
print("PASS corrected Cartesian derivative at a crossing and fixed-time control")

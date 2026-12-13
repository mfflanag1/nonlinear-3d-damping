"""Match long periods via split radial quadrature. Independently propagate
Cartesian initial states for a full period. Check a compact radial test."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from star import Star,gauss
def calc(k):
    g=Star(k)
    z,w=gauss(180)
    def orbital(e,r):
        l=2*r*r*(e-g.U(r))
        apo=(1+np.sqrt(1+2*e*l))/(-2*e)
        return l,apo
    def quarter(e,r):
        l,apo=orbital(e,r)
        # pericenter to r=1 by a square-root substitution
        u=(1+z)/2
        rr=r+(1-r)*u**2
        W=2*(e-g.U(rr))-l/rr**2
        inside=(1-r)*np.dot(w,u/np.sqrt(W))
        # r=1 to apocenter by Kepler's eccentric anomaly
        A=-.5/e
        ecc=apo/A-1
        E=np.arccos(np.clip((1-1/A)/ecc,-1,1))
        return inside+A**1.5*(np.pi-E+ecc*np.sin(E))
    tau=1.63
    n=8
    T=2*np.pi*n/tau
    print("k %.2f target %.6f"%(k,T))
    for r in [.035,.31,.79,.965]:
        e=brentq(lambda E:2*quarter(E,r)-T,-.25,-.075,xtol=1e-13)
        l,apo=orbital(e,r)
        # Direct Newton motion with a cosine moment and a control with a phase error
        def rhs(t,state):
            x,y,v,w,_,_=state
            s=np.hypot(x,y)
            a=-float(g.mass(s))/s**3
            V=max(1-s*s,0.)**2
            return [v,w,a*x,a*y,V*np.cos(tau*t),V*np.cos((tau+np.pi/T)*t)]
        def event(t,state):
            return state[0]*state[2]+state[1]*state[3]
        event.direction=1
        path=solve_ivp(rhs,[0,T+.01],[r,0,0,np.sqrt(l)/r,0,0],method="DOP853",
                       rtol=1e-11,atol=2e-13,dense_output=True,events=event,
                       max_step=.17)
        assert path.success
        period=path.t_events[0][-1]
        # Direct Abel integral from y to 1 using radial time as an ODE
        def chord(u,z):
            s=r+(1-r)*u*u
            W=2*(e-g.U(s))-l/s**2
            if u<1e-4:
                D=2*l/r**3-2*float(g.mass(r))/r**2
                dt=2*np.sqrt((1-r)/D)
            else:
                dt=2*(1-r)*u/np.sqrt(W)
            return [dt,dt*(1-s*s)**2*np.cos(tau*z[0])]
        check=solve_ivp(chord,[0,1],[0.,0.],rtol=5e-10,atol=1e-13,
                        method='DOP853',max_step=.03)
        expected=2*check.y[1,-1]
        real,wrong=path.sol(T)[-2:]
        print(" y %.3f e %.6f apo %.4f period %.7f moment %.7f chord %.7f shifted %.7f"%
              (r,e,apo,period,real,expected,wrong))
        assert abs(period-T)<2e-5 and abs(real-expected)<3e-5*expected
        assert abs(wrong)<.05*expected and expected>0
for k in [1.06,1.5,2.45]:
    calc(k)
print("PASS common periods, Cartesian phase integrals and off-resonance control.")


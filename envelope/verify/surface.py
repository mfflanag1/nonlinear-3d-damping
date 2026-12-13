"""Backward shooting from the fixed stellar surface into a perturbed
frozen field. Read initial stellar energy directly from position and
velocity. The added field is prescribed, not a VP time evolution.
"""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.interpolate import CubicHermiteSpline
def run(k):
    def rhs(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**(k+1.5)]
    a=1.e-6
    def zero(r,y):return y[0]
    zero.terminal=True
    sol=solve_ivp(rhs,[a,350],[1-a*a/6,-a/3],events=zero,dense_output=True,
                  rtol=3.e-14,atol=3.e-16,method="DOP853")
    R=sol.t_events[0][0]
    M=-sol.sol(R)[1]*R**2
    x=R*np.linspace(0,1,18001)**1.35
    value,grad=sol.sol(np.maximum(a,x))
    value[0],grad[0],value[-1]=1.,0.,0.
    Y=CubicHermiteSpline(x/R,value*R/M,grad*R**2/M)
    dY=Y.derivative()
    def wait(y):return 2*y/np.sqrt(2*Y(1-y*y)) if y>1.e-6 else np.sqrt(2.)
    T=quad(wait,0,1,epsabs=1.e-10)[0]
    t=quad(wait,0,np.sqrt(.5),epsabs=1.e-10)[0]
    # A compact nonspherical quadrupole about z, measured in x,z.
    def bump(X):
        r=X@X
        b=max(1-r/.84**2,0.)
        p=X[1]**2-.5*X[0]**2
        return p*b**5,np.array([-X[0],2*X[1]])*b**5-10*p*b**4*X/.84**2
    n=np.array([.6,.8])
    lead=-bump(.5*n)[0]
    def shoot(amp):
        def move(s,vec):
            X=vec[:2]
            r=np.linalg.norm(X)
            return np.r_[vec[2:],dY(r)*X/r-amp*bump(X)[1]]
        tr=solve_ivp(move,[t,0],np.r_[n,0.,0.],method="DOP853",
                     rtol=2e-13,atol=1e-15,max_step=t/80)
        X=tr.y[:2,-1]
        v=tr.y[2:,-1]
        return np.linalg.norm(X-.5*n),.5*(v@v)-Y(np.linalg.norm(X))
    pos,ctrl=shoot(0.)
    ratios=[shoot(b)[1]/(lead*b) for b in (.02,.01,.005,-.005)]
    print("k %.2f T %.6f unperturbed %.2e rays"%(k,T,pos),*[round(y,7) for y in ratios])
    assert max(pos,abs(ctrl))<2e-8 and max(abs(y-1) for y in ratios)<.02
    assert abs(ratios[2]-1)<.4*abs(ratios[0]-1)
    assert (ratios[2]-1)*(ratios[3]-1)<0
for k in (1.05,1.5,2.65,3.31):run(k)
print("PASS surface shooting, reversed signs, higher-order remainder and undriven control.")

"""Trace velocity rays back to a Lane-Emden energy shell. The imposed
multipoles are the exterior Taylor data from a compact central seed.
This tests the geometric coefficient, not the nonlinear evolution.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from numpy.polynomial.legendre import Legendre
from math import factorial

def star(k):
    def eq(r,y):return [y[1],-2*y[1]/r-y[0]**(k+1.5)]
    e=1.e-6
    sol=solve_ivp(eq,(e,2),[1-e*e/6,-e/3],method="DOP853",
                  atol=2.e-15,rtol=2.e-13,dense_output=True,max_step=.008)
    r=np.linspace(.23,1.9,3301)
    return CubicSpline(r,sol.sol(r)[0])

def run(k,m):
    Y=star(k)
    dY=Y.derivative()
    x0=.84
    r0=np.sqrt(2*Y(x0))
    eps=.075
    mu,w=roots_legendre(24)
    unit=np.array([np.sqrt(1-mu**2),mu])
    B=np.stack([Legendre.basis(i)(mu) for i in range(4)])
    P=Legendre.basis(m)
    D=P.deriv()
    def defect(t,drive=True):
        def ode(s,Z):
            X,V=Z.reshape(2,2,-1)
            r=np.linalg.norm(X,axis=0)
            assert min(r)>.3 and max(r)<1.8
            n=X/r
            F=dY(r)*n
            if drive:
                c=n[1]
                # V_m=-eps*d_z^m(1/r), G_m=-grad V_m.
                F+=eps*(-1)**m*factorial(m)*s**m/r**(m+2)*(
                    -(m+1)*P(c)*n+D(c)*(np.array([[0.],[1.]])-c*n))
                # Extra smooth gradient force at the next order.
                F+=.11*s**(m+1)*np.array([X[0],2*X[1]])
            return np.r_[V.ravel(),F.ravel()]
        def excess(R):
            sol=solve_ivp(ode,(t,0),np.r_[np.tile([[0.],[x0]],(1,len(mu))).ravel(),
                         (unit*R).ravel()],method="DOP853",max_step=t/6,
                         rtol=4e-14,atol=3e-16)
            assert sol.success
            X,V=sol.y[:,-1].reshape(2,2,-1)
            return .5*(V**2).sum(axis=0)-Y(np.linalg.norm(X,axis=0))
        R=np.full_like(mu,r0)
        for j in range(6):
            val=excess(R)
            R=R-val/R
        assert max(abs(excess(R)))<1e-12
        basis=np.array([B[0],B[1]*R,B[2]*R**2])
        coeff=np.linalg.solve((B[:3]*w)@basis.T,-(B[:3]*w)@R**2)
        fit=R**2+coeff@basis
        return 3.5*(B[3]*w)@fit
    lead=-2*eps*(-1)**m*factorial(m)*r0**3/x0**(m+4)
    ts=[.12,.06,.03]
    ratios=[defect(t)/(lead*t**(m+3)) for t in ts]
    control=abs(defect(.12,False))
    print("k",k,"m",m,"ratios",*[round(x,5) for x in ratios],
          "undriven %.1e"%control)
    assert abs(ratios[-1]-1)<.015 and control<1.e-11
    assert abs(ratios[-1]-1)<abs(ratios[0]-1)
for k in [1.2,2.76]:
    for m in [0,1,2,4]:run(k,m)
print("PASS backward characteristic defect at four orders and undriven control.")

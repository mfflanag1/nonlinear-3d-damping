"""Two methods on four Lane–Emden stars.
Newtonian work and torque from the real-time Cartesian ODE versus
sampling a two-turn Fourier kernel in radius. A true interior resonance
tests the difference between a zero energy coefficient and nonzero torque.
This does not test infinite-time summability or assume small coupling.
"""
import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre

def star(k):
    def rhs(r,y):
        return y[1],-2*y[1]/r-3*max(0., y[0])**(k+1.5)
    q=solve_ivp(rhs,(1.e-6,2.3),[1-0.5e-12,-1.e-6],method="DOP853",
                dense_output=True,rtol=4.e-14,atol=2.e-15,max_step=.005)
    assert q.success
    r=np.linspace(.0002,2.25,4500)
    depth,d=q.sol(r)
    assert depth[0]>0
    return (CubicSpline(np.r_[0.,r],np.r_[0.,1-depth]),
            CubicSpline(np.r_[0.,r],np.r_[1.,-d/r]))

def run(k):
    U,f=star(k)
    a=.195
    def invariants(a,c):
        j=np.sqrt(2*(U(c)-U(a))/(a**-2-c**-2))
        return U(a)+j*j/(2*a*a),j
    def trace(a,c,dense=False):
        E,j=invariants(a,c)
        def ode(t,y):
            x1,x2,v1,v2=y
            F=f(np.hypot(x1,x2))
            return v1,v2,-x1*F,-x2*F
        def minimum(t,y):
            return y[0]*y[2]+y[1]*y[3]
        minimum.direction=1
        tr=solve_ivp(ode,(0,10.),[a,0.,0.,j/a],rtol=2e-13,atol=6.e-15,
                     method="DOP853",events=minimum,max_step=.04,dense_output=dense)
        T=tr.t_events[0][1]
        x,y=tr.y_events[0][1,:2]
        return np.array((T,np.arctan2(-y,-x)+pi)),tr
    def ratio(c):
        return trace(a,c)[0][1]/(2*pi)
    nu=21
    c=brentq(lambda z:ratio(z)-11/nu,.45,1.6,xtol=2.e-12)
    E,j=invariants(a,c)
    assert E<1
    (T,Psi),tr=trace(a,c,True)
    h=.00002
    det=np.linalg.det(np.array([trace(a+h,c)[0]-trace(a-h,c)[0],
                                trace(a,c+h)[0]-trace(a,c-h)[0]])/(2*h))
    assert abs(det)>.001
    r0,h=a+.85*(c-a),.1*(c-a)
    def pulse(r):
        q=(r-r0)/h
        left=np.maximum(1-q*q,0.)
        return left**9,-18*q/h*left**8
    # Initial longitude and radial phase drift with both frequencies.
    z,v=roots_legendre(2100)
    t=T*(z+1)/2
    x,y,vx,vy=tr.sol(t)
    rho=np.hypot(x,y)
    C,Cp=pulse(rho)
    phase=((x+1j*y)/rho)**nu
    # Cartesian force of C(r) exp(i nu longitude) on the equatorial plane
    ax=-phase*(Cp*x/rho-1j*nu*C*y/rho**2)
    ay=-phase*(Cp*y/rho+1j*nu*C*x/rho**2)
    work=vx*ax+vy*ay
    torque=x*ay-y*ax
    # Independent radial calculation on the actual profile support,
    # with nested Gaussian integration from the pericenter.
    r,w=roots_legendre(200)
    r=r0+r*h
    w=w*h
    v0=np.sqrt(2*(E-U(r))-(j/r)**2)
    s,d=roots_legendre(76)
    s=(1+s)/2
    u=a+(r[:,None]-a)*s**2
    H=(r[:,None]-a)*s*d/np.sqrt(2*(E-U(u))-(j/u)**2)
    tau=H.sum(1)
    longitude=(H*(j/u**2)).sum(1)
    C,Cp=pulse(r)
    for n in (-11,-7):
        kap=(n*2*pi+nu*Psi)/T
        true=np.array([work,torque])@(v*np.exp(-1j*kap*t))/2
        arg=kap*tau-nu*longitude
        radial=2j/T*(w@(np.sin(arg)*Cp))
        transverse=-2j*nu/T*w*C*np.cos(arg)/v0
        calc=np.array([radial+transverse@(j/r**2),transverse.sum()])
        error=np.max(abs(true-calc))
        bad=abs(true[0]-radial)
        assert error<2.e-7 and abs(true[1])>.01 and bad>.005
        assert abs(true[0]-kap/nu*true[1])<2e-7
        if n==-11:
            assert abs(kap)<1.e-9 and abs(true[0])<2e-7
        else:
            assert abs(true[0])>.02
        print(f"k={k:.2f} n={n} nu={nu} r+={c:.5f} det={det:.4f} "
              f"kap={kap:.5f} |work|={abs(true[0]):.5f} "
              f"|torque|={abs(true[1]):.5f} radial-only-err={bad:.5f} "
              f"agreement < 2e-7")

if __name__ == "__main__":
    for k in (1.04,1.5,2.61,3.45):
        run(k)

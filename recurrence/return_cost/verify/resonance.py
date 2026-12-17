"""Cartesian stellar transits and an independent work test at fixed Jacobi energy."""
from math import cos, sin, sqrt, pi, atan2
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

def test(k):
    N=k+1.5
    def rhs(r,v):
        y,dy=v
        return dy,-2*dy/r-3*max(0.,y)**N
    sol=solve_ivp(rhs,(1.e-6,1.7),(1.-.5e-12,-1.e-6),rtol=3.e-14,
                  atol=1.e-15,method='DOP853',max_step=.004,dense_output=True)
    assert sol.success
    grid=np.linspace(.0002,1.69,6200)
    Y, slope=sol.sol(grid)
    potential=CubicSpline(np.r_[0.,grid],np.r_[0.,1.-Y])
    strength=CubicSpline(np.r_[0.,grid],np.r_[1.,-slope/grid])
    q=17
    sec=.14
    def return_time(E,j=0.,ordinary=True,full=False):
        v0=-sqrt(2*(E+(0. if ordinary else j)-potential(sec))-(j/sec)**2)
        def orbit(t,z):
            x,y,u,v=z
            f=strength(np.hypot(x,y))
            return u,v,-x*f,-y*f
        def event(t,z):
            return z[0]**2+z[1]**2-sec**2
        event.direction=-1
        tr=solve_ivp(orbit,(0.,5.),(sec,0.,v0,j/sec),rtol=1.e-12,
                     atol=3.e-14,method="DOP853",max_step=.046,
                     events=event,dense_output=full)
        t=tr.t_events[0][-1]
        x,y=tr.y_events[0][-1][:2]
        assert t>2.
        return t,atan2(-y,-x)+pi-t,tr
    E=brentq(lambda a:return_time(a)[0]-pi*(1+2/q),.025,.29)
    t,phase,orbit=return_time(E,full=True)
    ds=6.e-6
    deriv=lambda b:(return_time(E,ds,b)[1]-return_time(E,-ds,b)[1])/(2*ds)
    right,wrong=deriv(False),deriv(True)
    assert right<0<wrong and abs(phase*q+2*pi)<1.e-9
    # Radial center passage versus a moving compact smooth force.
    # Here the central approximation is deliberately not flattened.
    d=.02
    h=.00038
    hit=brentq(lambda a:orbit.sol(a)[0]-d,.0,.48)
    grid,wt=np.polynomial.legendre.leggauss(120)
    times=hit+grid*(4*h)
    x=orbit.sol(times)[0]
    def mel(offset):
        phi=hit+offset-times
        s=((x*np.cos(phi)-d)**2+(x*np.sin(phi))**2)/h**2
        return 4*h*(wt@np.maximum(1-s,0.)**7)
    peak=mel(0.)
    eps=.0002
    second=(mel(eps)-2*peak+mel(-eps))/eps**2
    assert peak>0 and second<0 and mel(.07)==0.
    print(f"k={k:.2f} q={q} E={E:.6f} twist={right:.6f} "
          f"wrong fixed-E={wrong:.6f} peak={peak:.7f} curvature={second:.3f}")

for k in (1.05,1.50,2.25,3.49):
    test(k)

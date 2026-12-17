"""Check the radial velocity inverse through the first turn on actual stars.
Integrate the flight-time and variational equations independently, including
the loss of the angular Jacobian when a source returns to the center.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from star import Star
from scipy.optimize import brentq
from scipy.special import roots_legendre

def test(k):
    star=Star(k)
    # Smooth interpolants near zero avoid dividing by the turning radius.
    x=np.r_[0.,np.geomspace(1.e-5,star.R*1.05,15001)]
    u,m,rho=star.values(x[1:])
    pot=CubicSpline(x,np.r_[star.e0-1.,u])
    g=CubicSpline(x,np.r_[0.,m/x[1:]**2])
    def solve(v):
        E=star.e0-1+v*v/2
        rm=brentq(lambda r:pot(r)-E,0.,x[-1])
        q,w=roots_legendre(100)
        r=rm*(1-(q+1)**2/4.)
        turn=rm/2.*np.dot(w,(q+1)/np.sqrt(2*(E-pot(r))))
        def ode(t,z):
            y,z1,u,u1=z
            return z1,-np.sign(y)*g(abs(y)),u1,-g(abs(y),1)*u
        sol=solve_ivp(ode,[0.,2.08*turn],[0.,v,0.,1.],dense_output=True,
                      rtol=5.e-12,atol=2.e-13,method="DOP853",max_step=turn/60.)
        assert sol.success
        err=abs(sol.sol(turn)[2]*g(rm)/v-1.)
        assert err<1.e-5 and abs(sol.sol(2*turn)[0])<5.e-6*rm
        return sol.sol,turn,err
    vstar=np.sqrt(2.)
    tstar=solve(vstar)[1]
    # Choose the annulus below, but sufficiently close to, the escape cutoff.
    src=np.sqrt(2*(1.-abs(star.e0)*np.array([.04,.02,.01])))
    tt=tstar*1.13
    lo=100.
    er=0.
    for v in src:
        y,t,e=solve(v)
        assert t<tt<2*t
        grid=np.linspace(tt/1000,tt,400)
        a,b,au,bu=y(grid)
        step=2.e-6
        deriv=(solve(v+step)[0](grid)[0]-solve(v-step)[0](grid)[0])/(2*step)
        er=max(er,e,np.max(abs(deriv/au-1)))
        radial=au/grid
        transverse=a/(v*grid)
        lo=min(lo,radial.min(),transverse.min())
        assert b[-1]<0 and y(2.05*t)[0]<0
    print("k %.2f R %.6f half period %.7f min singular %.6f error %.2g past-return %.4f"%
          (k,star.R,tstar,lo,er,y(2.05*t)[0]/(2.05*t*v)))
    assert lo>.05 and er<1.e-4
for k in [1.1,1.5,2.5,3.25]: test(k)
print("PASS derivative through the turn, direct flight time, lost injectivity after refocusing")

"""Test both angle and clock in the core map by direct forced flights."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

pi=np.pi
b,a,eta=.16,.095,.04


def background():
    # Lane-Emden k = 3/2, smooth harmonic replacement through r=b.
    def rhs(r,p):
        return p[1],3*max(1-p[0],0.)**3-2*p[1]/r
    grid=np.linspace(1.e-8,4.,8001)
    sol=solve_ivp(rhs,(grid[0],4.),(.5e-16,1.e-8),rtol=4.e-14,
                  atol=2.e-15,method="DOP853",t_eval=grid)
    return CubicSpline(grid,sol.y[0],bc_type=((1,1.e-8),(1,sol.y[1,-1])))


star=background()


def W(r,d=0):
    if r<=b: return r if d else .5*r*r
    if r>=2*b: return star(r,d)
    s=(r-b)/b
    z=s**3*(10+s*(-15+6*s))
    return (star(r,d)*z+(r if d else .5*r*r)*(1-z)
            + (30*s*s*(1-s)**2/b)*(star(r)-.5*r*r)*d)


def u(y,sg,d=0):
    # sg=0 is sign-changing
    q=1.-(y/a)**2
    if q<=0: return 0.
    p=sg if sg else 8*(1-q)-.55
    if d: return .00048*2*y/a**2*q**3*(-4*p+(0. if sg else 8*q))
    return .00048*q**4*p


def direct(t,I,side,sg):
    def rhs(t,y):
        x,v=y
        return v,-np.sign(x)*W(abs(x),1)-u(x-eta*np.cos(t),sg,1)
    def reach(t,y):return y[0]+side*b
    reach.terminal=True
    reach.direction=side
    y0=(side*b,-side*np.sqrt(2*I-b*b))
    res=solve_ivp(rhs,(t,t+15.),y0,method="DOP853",atol=8.e-15,
                  rtol=1.e-13,max_step=.008,events=reach)
    end=res.t_events[0][0]
    x,v=res.y_events[0][0]
    return (x+1j*v)*np.exp(1j*end),end-t


def H(I):
    D=brentq(lambda r:W(r)-I,.4,3.99,xtol=1.e-14)
    return quad(lambda s:4*D*s/np.sqrt(2*(I-W(D*(1-s*s)))),
                0.,1.,epsabs=2.e-11,epsrel=2.e-11,
                points=[np.sqrt(1-r/D) for r in (b,2*b)])[0]


def prediction(t,I,side,sg,center=eta):
    z=np.exp(1j*t)*(side*b-1j*side*np.sqrt(2*I-b*b))
    J=.5*abs(z-center)**2
    delay=quad(lambda y:(2*J-y*y-2*u(y,sg))**(-.5)-(2*J-y*y)**(-.5),
               -a,a,epsabs=1.e-14)[0]
    B=center+np.exp(1j*delay)*(z-center)
    I1=.5*abs(B)**2
    out=np.exp(1j*(H(I1)-pi))*B
    phi=lambda I:np.arctan2(np.sqrt(2*I-b*b),-b)
    return out,3*pi+np.angle(out/z)+phi(I)-phi(I1)


if __name__=="__main__":
    I0=brentq(lambda I:H(I)-3*pi,.76,.90)
    print(f"modified k=1.5 resonant energy {I0:.7f}")
    for sg in (1,-1,0):
        es,dt,ctrl=[],[],[]
        for side in (1,-1):
            for t,I in ((.25,I0-.01),(1.8,I0),(.82,I0+.012)):
                z,h=direct(t,I,side,sg)
                Z,H0=prediction(t,I,side,sg)
                Zbad,_=prediction(t,I,side,sg,center=0.)
                es.append(abs(z-Z))
                dt.append(abs(h-H0))
                ctrl.append(abs(z-Zbad))
        print(f"sign {sg:+d}, amplitude {max(es):.2e}, time {max(dt):.2e}, "
              f"wrong center {max(ctrl):.2e}")
        assert max(es+dt)<1.e-8 and max(ctrl)>1.e-6
    print("PASS two orientations and lab time against direct diameter transport")

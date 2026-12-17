"""Fixed-L free action chart used to restart the finite pulse experiment."""
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from orb import Model,torus

pi=np.pi
def chart(k):
    M=Model(k,.008)
    ini=.135
    E0,omega,oe,xx,rr,wb,V=torus(M,ini,1.44,2048)
    j=2*E0*ini-M.B(ini)
    # Tabulate the free orbit for a continuum of energies at this j.
    # Quadrature in eccentric anomaly avoids the square-root turns.
    base=np.linspace(0,pi,2049)
    grid=np.linspace(E0-.039,E0+.039,43)
    lookup=np.linspace(0,pi,1025)
    def sheet(e):
        eq=lambda y:2*e*y-M.B(y)-j
        a=brentq(eq,.015,.43,xtol=1.e-14)
        c=brentq(eq,.43,3.,xtol=1.e-14)
        r2=a+(c-a)*np.sin(base/2)**2
        y=r2[1:-1]
        f=np.sqrt((c-y)*(y-a)/eq(y))
        v=np.r_[(4*f[0]-f[1])/3,f,(4*f[-1]-f[-2])/3]
        t=.5*cumulative_simpson(v,x=base,initial=0)
        x=pi/t[-1]
        return x,CubicSpline(x*t,np.sqrt(r2))(lookup),a,c,CubicSpline(base,x*t)(lookup)
    collection=[sheet(e) for e in grid]
    X,R,A,C,Q=[np.array(v) for v in zip(*collection)]
    om=CubicSpline(grid,X)
    rtab=RectBivariateSpline(grid,lookup,R)
    ang=RectBivariateSpline(grid,lookup,Q)
    turns=CubicSpline(grid,np.stack((A,C),axis=1))
    assert abs(om(E0)/omega-1)<1.e-7 and abs(om(E0,1)/oe-1)<1.e-5
    def oval(e,theta):
        u=(theta+pi)%(2*pi)-pi
        r=rtab.ev(e,np.abs(u))
        w=rtab.ev(e,np.abs(u),dy=1)*np.sign(u)*om(e)
        return r,w
    def inverse(r,w):
        e=.5*(w*w+(M.B(r*r)+j)/(r*r))
        assert np.all((e>grid.min())&(e<grid.max()))
        a,c=np.moveaxis(turns(e),-1,0)
        y=np.arccos(np.clip((a+c-2*r*r)/(c-a),-1,1))
        return e,np.sign(w)*ang.ev(e,y)
    return M,E0,j,oe,om,oval,inverse,xx,rr

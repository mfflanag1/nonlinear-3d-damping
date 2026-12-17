"""Two terminal controls with a velocity-integrated band susceptibility.

Use the companion's signed nearly circular example on a finite gap.
Compute the derivative of the actual density with respect to relative
potential, integrate the homogeneous terminal problems backward, manufacture
sources, then solve the nonlinear radial equations forward with those
Eulerian sources. At first order these are the two specified lift densities.
"""
import sys
from pathlib import Path
import numpy as np
from math import pi
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.integrate import solve_ivp
from scipy.special import betainc,beta
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"annular"/"verify"))
from band import Band


def run():
    band=Band(.06)
    h=band.h
    left,right=-4.,4.
    # z=(r-1)/h, y=(W-s/2)/h^2
    z=np.linspace(left,right,29)
    y=np.linspace(-.006,.006,19)
    def value(a,b):
        s=(1+h*a)**2
        return band.density(s,-2*s*b)
    data=np.array([[value(a,b) for b in y] for a in z])
    interp=RectBivariateSpline(z,y,data)
    susceptibility=CubicSpline(z,4*pi*interp(z,0.,dy=1).ravel())
    def hom(x,u):
        return [u[1],susceptibility(x)*u[0]-2*h*u[1]/(1+h*x)]
    terminal=[]
    for v in np.eye(2):
        sol=solve_ivp(hom,(right,left),v,method="DOP853",dense_output=True,
                      rtol=4.e-12,atol=2.e-13)
        assert sol.success
        terminal.append(sol.sol)
    def source(x):
        if abs(x)>=1.8:
            return np.zeros(2)
        a=.5+x/3.6
        dx=(a*(1.-a))**8/beta(9,9)/3.6
        ddx=(a*(1.-a))**7*8*(1.-2*a)/beta(9,9)/3.6**2
        Z=np.array([u(x) for u in terminal])
        return (ddx+2*h*dx/(1+h*x))*Z[:,0]+2*dx*Z[:,1]
    def end(lam,wrong=False):
        def rhs(x,u):
            assert abs(u[0])<.005
            forcing=lam@source(x)
            response=4*pi*(interp.ev(x,u[0])-interp.ev(x,0.))
            gain=0. if wrong else response
            return [u[1],gain+forcing-2*h*u[1]/(1+h*x)]
        sol=solve_ivp(rhs,(left,right),[0.,0.],method="DOP853",rtol=2.e-11,
                      atol=1.e-14,max_step=.09)
        assert sol.success
        return sol.y[:,-1]
    def jac(e,wrong=False):
        return np.column_stack([(end(e*v,wrong)-end(-e*v,wrong))/(2*e)
                                for v in np.eye(2)])
    print("scaled susceptibility %.5f .. %.5f"%
          (min(susceptibility(z)),max(susceptibility(z))))
    for e in [2.e-4,4.e-5]:
        J=jac(e)
        error=np.linalg.norm(J-np.eye(2))
        print("step %.0e terminal det %.8f, identity error %.3e"%
              (e,np.linalg.det(J),error))
    bad=jac(e,True)
    miss=np.linalg.norm(bad-np.eye(2))
    print("ignore velocity response: identity error %.4f"%miss)
    assert error < 2.e-5 and miss>.3
    print("PASS two independent terminal controls in a polar velocity model")


if __name__=="__main__":
    run()

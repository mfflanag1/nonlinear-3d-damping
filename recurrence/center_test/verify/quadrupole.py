"""Precession and the central quadrupole. Integrate with Cartesian time on
actual stellar orbits and compare with a line at a finite impact parameter.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
from scipy.integrate import solve_ivp
k=2.
star=Star(k,1.e-7)
E=-.57
s=np.sqrt(2*(1+E))
def bump(x):
    return np.maximum(1.-(6*(x-.5))**2,0)**6
z,w=leggauss(220)
def line(J):
    # Cartesian x along the velocity at the pass
    r=J/s
    b=np.sqrt((2/3)**2-r*r)
    a=np.sqrt(max(0.,(1/3)**2-r*r))
    x=(b+a)/2+z*(b-a)/2
    return (b-a)/s*(w@((x*x-r*r)*bump(np.hypot(x,r))))
def sample(d,J):
    j=d*J
    c,jc=star.circle(E)
    ri,ro=star.turns(E,c,j*j)
    T,D=star.orbit(E,j)
    # Launch from pericenter with positive x velocity.
    def rhs(t,q):
        x,y,vx,vy=q
        r=np.hypot(x,y)
        f=-star.profile(r)[1]/r**3
        return vx,vy,x*f,y*f
    sol=solve_ivp(rhs,[0.,d/s],[0.,-ri,j/ri,0.],method='DOP853',rtol=1.e-12,
        atol=1.e-15,dense_output=True)
    t=(1+z)*d/(2*s)
    y=sol.sol(t)
    X=(y[0]+1j*y[1])*np.exp(-1j*(D-np.pi)*t/T)/d
    val=(w@(bump(abs(X))*np.real(X*X)))/s
    return val,(D-np.pi)/(T*d)
for J in (.045,.14,.22):
    ref=line(J)
    a,wa=sample(.05,J)
    b,wb=sample(.025,J)
    c,wc=sample(.0125,J)
    err=abs((4*c-b)/(3*ref)-1)
    print('J %.3f line %+.7f finite ratios %.8f %.8f %.8f precession/J %.7f'%(
        J,ref,a/ref,b/ref,c/ref,wc/J))
    assert err<1.e-5 and abs(wb/wc-1)<.002 and abs(ref)>.002
    assert abs(c/2-ref)>.35*abs(ref)
# Check phase response of a whole momentum band against numerical rotations.
J,bandw=leggauss(25)
J=.1325+.0875*J
samples=np.array([sample(.015,j) for j in J])
t=np.linspace(0.,500.,500)
a= bandw*samples[:,0]**2
signal=np.cos(2*np.outer(t,samples[:,1]))@a/a.sum()
print('quadrupole band weights normalized  t=0 %.5f  last rms %.5f  omitted precession %.5f'%(
      signal[0],np.mean(signal[-100:]**2)**.5,1.))
assert abs(signal[0]-1)<1.e-10 and np.mean(signal[-100:]**2)<.3
print('PASS two central passages, precession and quadrupole signal versus a frozen orientation')

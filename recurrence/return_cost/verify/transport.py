"""Test crossing fast and slow characteristics. The potential is prescribed."""
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss

def profile(s):
    a, h = .17, .00045
    z = np.maximum(0., 1.-s/a**2)
    return h*z**5, -5*h*z**4/a**2

def center(t, re=.044, axis=1.):
    z = np.zeros_like(t)
    return re*np.array([np.cos(t), axis*np.sin(t), z]), re*np.array([-np.sin(t),axis*np.cos(t),z])

def trial(speed,axis):
    C0,V0 = center(np.array(0.),axis=axis)
    def evolve(t,z):
        pos, vel = z[:3], z[3:]
        y = pos-center(t,axis=axis)[0]
        a = -pos-2*profile(y@y)[1]*y
        return np.r_[vel,a]
    t = np.linspace(0., 7.1, 2560)
    z0 = np.r_[C0+[.065,.02,-.01], V0+speed*np.array([.11,.9,.33])]
    sol=solve_ivp(evolve,(0.,t[-1]),z0,method='DOP853',t_eval=t,
                  rtol=2.e-12,atol=1.e-14,max_step=.019)
    assert sol.success
    v,x = sol.y[3:],sol.y[:3]
    C,V = center(t,axis=axis)
    y,p = x-C,v-V
    dot = lambda a,b: (a*b).sum(axis=0)
    energy = .5*(dot(x,x)+dot(v,v))+profile(dot(y,y))[0]
    J = energy-(x[0]*v[1]-x[1]*v[0])
    E = .5*(dot(y,y)+dot(p,p))+profile(dot(y,y))[0]
    L = np.cross(y.T,p.T)
    return np.ptp(energy),np.ptp(J),np.ptp(E),np.abs(L-L[0]).max()

for speed in (1.35,.118):
    de,dj,du,dl=trial(speed,1.)
    _,broken,_,_=trial(speed,.65)
    print(f"speed {speed:.3f} Jacobi {dj:.2e} shifted energy {du:.2e} "
          f"L {dl:.2e} inertial {de:.2e} ellipse Jacobi {broken:.2e}")
    assert max(dj,du,dl)<1.e-9 and min(de,broken)>1.e-7

# Check the density identity after velocity integration. Test the horizontal
# derivative at fixed Z by a five-point stencil on a prescribed profile.
# This check concerns the shift identity, not the orbital lift.
def B(x):
    s = x@x
    return (1.-s)**6*(.2+x[2]**2)
def Jdensity(x):
    def shift(a):
        y=x.copy()
        y[:2]*=np.sqrt(1.+a/(x[:2]@x[:2]))
        return B(y)
    h = 2.e-4
    return (shift(-2*h)-8*shift(-h)+8*shift(h)-shift(2*h))/(6*h)
g,w = leggauss(18)
g,w = (1+g)/2,w/2
loss=gap=0.
for t in (.21,1.4,3.74):
    C,V=center(np.array(t))
    x=np.array([.36,-.5,.24])
    target=B(x)-B(x-C)
    val=sum(a*(C@(x-b*C))*Jdensity(x-b*C) for a,b in zip(w,g))
    wrong=sum(a*(C@x)*Jdensity(x-b*C) for a,b in zip(w,g))
    loss=max(loss,abs(val-target))
    gap=max(gap,abs(wrong-target))
print(f"displaced profile error {loss:.2e} unshifted pairing {gap:.2e}")
assert loss<1.e-10 and gap>1.e-5

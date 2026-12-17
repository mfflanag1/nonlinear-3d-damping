"""Block dephasing and dual denominator cost on actual stellar frequencies.
Use integrated Cartesian orbits to tabulate the functions for quadrature.
The comparison with a coherent radial frequency falsifies the bound if
the radial spread is first erased."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from scipy.optimize import brentq
from orbits import Star
s=Star(1.5)
E0=-.72
E=np.linspace(-.84,-.61,30)
nu=CubicSpline(E,[s.passage(e,0.)[0] for e in E])
assert np.max(nu(E,1))<-.32
grid=np.linspace(-.84,-.61,150001)
spread=nu(grid)-nu(E0)
j=np.linspace(0.,.22,45)
data=np.array([s.passage(E0,k) for k in j])
rho=CubicSpline(j,data[:,1])
T=CubicSpline(j,np.pi/data[:,0])
assert np.min(rho(j,1))>.04
def denominator(eps):
    delta=.06*eps**3
    O=.028*eps
    jc=brentq(lambda x:rho(x)-O,0.,.22)
    # Resolve the cubic width by tangent coordinates.
    w=delta/(2*rho(jc,1))
    def f(t,sgn):
        x=jc+w*np.tan(t)
        D=-np.expm1((-delta+2j*(O+sgn*rho(x)))*T(x))
        return x*w/(abs(D)**2*np.cos(t)**2)
    l,r=np.arctan(-jc/w),np.arctan((.22-jc)/w)
    val=[quad(f,l,r,args=(k,),epsabs=1e-9,limit=300)[0] for k in [-1,1]]
    pred=np.pi*jc/(2*delta*rho(jc,1)*T(jc)**2)
    return val[0]/pred,val[1]/pred,eps**2*val[0]
rows=[]
for eps in [.14,.07,.035,.0175]:
    # Matched temporal frequency locks the central energy only.
    h=eps**(2./3.)
    delta=.06*eps**3
    mean=np.sinc(spread*h/(2*np.pi*delta))
    size=np.linalg.norm(mean)/np.sqrt(len(grid))
    control=np.max(np.abs(mean))
    ratio,wrong,mass=denominator(eps)
    print('eps %.5g rms %.6g flat control %.4g pole %.6g opposite %.5g mass %.6g'%
         (eps,size,control,ratio,wrong,mass))
    assert control>.99
    rows.append([size,ratio,wrong,mass])
size,ratio,wrong,mass=np.array(rows).T
assert np.all((size[:-1]/size[1:]>2.)&(size[:-1]/size[1:]<2.6))
assert abs(ratio[-1]-1)<.01 and max(wrong)<.18 and mass[-1]>.01
assert abs(mass[-1]/mass[-2]-1)<.03
print('PASS block decay and singular layer mass. Opposite channel misses the concentration.')

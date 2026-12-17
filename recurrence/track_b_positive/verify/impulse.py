"""Geometric and scaling falsifiers, independent of the orbital quadrature."""
from math import pi, sqrt, log, isclose
from scipy.integrate import quad

def require(value, name):
    if not value:
        raise AssertionError(name)

# Free characteristics x(t)=x+t v with |v|<=1.  For two times separated
# by q, integrate the intersection of two radius-r balls over v.
def overlap(r, q):
    def integrand(v):
        d=v*q
        volume=pi*(4*r+d)*(2*r-d)**2/12
        return 4*pi*v*v*volume
    vmax=1. if q==0 else min(1.,2*r/q)
    return quad(integrand,0.,vmax,epsabs=1.e-22)[0]

print("Free-streaming two-time kernel on [0,1], unit velocity ball")
norms=[]
static=[]
for j in (3,5,7,9,11,13):
    r=2.**(-j)
    # On q>2r the velocity constraint never cuts the two position balls.
    full=(4*pi*r**3/3)**2
    require(isclose(overlap(r,3*r),full/(3*r)**3,rel_tol=1.e-11),"Jacobian")
    short=quad(lambda a:2*(1-r*a)*overlap(r,r*a)/r**3,0,2)[0]
    long=2*full/r**4*(.5+1/(8*r*r)-1/(2*r))
    norms.append(short+long)
    static.append(overlap(r,0)/r**4)
    print(f"  r=2^-{j:02d}  actual squared norm {norms[-1]:.5f}  frozen {static[-1]:.3f}")
require(min(norms)>10 and max(norms)<100,"one scale uniform bound")
require(static[-1]/static[0]>1000,"negative control too small")
print("REJECT keeping only one-time volume gives a uniform estimate")
# Replacing a short interval by an arbitrary long one can lose return control.
# Harmonic flow at time pi maps (x,v) to (-x,-v) with all velocities refocused.
r=2.**-10
ratio=overlap(r,0)/(r**3*(r/pi)**3)
require(ratio>1.e9,"refocusing was missed")
print("REJECT two-time volume with a long separation across a harmonic focus")

# A high velocity filament: unit-height rectangular block with side a in x,
# side h in v centered at speed V.  Choose (a*h)^3=eps/(1+V^2).
# Its spatial density is h^3. The H norm of the potential scales as m/sqrt(a)
# up to the fixed unit cube constant, by dilation of the Newton kernel.
print("Velocity filament with fixed weighted budget, unit cube constant suppressed")
for j in (6,12,18,24):
    eps=2.**(-j)
    V=eps**(-.25)
    m=eps/(1.+V*V)
    h=V/4
    a=m**(1./3.)/h
    kinetic=m*(V*V+h*h/4)
    field=m/sqrt(a)
    require(m+kinetic<=1.02*eps and field<=eps**(5/6),"tail interpolation")
    require(field<=m**(7/12)*kinetic**.25,"separate mass and kinetic powers")
    print(f"  eps=2^-{j:02d}  center speed {V:.4f}  field/eps^(5/6) {field/eps**(5/6):.6f}")
require(h**3>100 and V>60,"filament control")
print("REJECT uniform tail density or bounded speed from mass, height and kinetic bounds")
print("PASS geometric probes; neither example is a nonlinear stellar solution")

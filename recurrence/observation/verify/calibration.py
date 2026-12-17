"""Direct integration over phase space of mass, energy and rigid shift.
The stellar density normalization is the one in star.py.
"""
import numpy as np
from scipy.special import beta
from scipy.integrate import cumulative_simpson
from star import Star

pi=np.pi
z,w=np.polynomial.legendre.leggauss(104)
u=(z+1)/2
def invariants(k,a,b,wrong=False):
    h=Star(k)
    # Source field plus distribution rescaled separately.
    r=np.linspace(0,h.R/b,2049)
    U=h.values(np.maximum(1.e-8,b*r))[0]
    y=np.maximum(h.e0-U,0)
    amplitude=1/(16*pi**2*np.sqrt(2)*beta(1.5,k+1))
    speed=np.sqrt(2*y)/a
    v=speed[:,None]*u
    density=amplitude*(a*b*b if not wrong else b**2)*np.maximum(y[:,None]-.5*a*a*v*v,0)**k
    measure=8*pi*pi*speed*r*r
    line=measure*((density*v**2)@w)
    kinetic=.5*np.trapezoid(measure*((density*v**4)@w),r)
    mass=cumulative_simpson(line,x=r,initial=0.)
    potential=-np.trapezoid(mass[1:]*line[1:]/r[1:],r[1:])
    return mass[-1],kinetic+potential,2*kinetic+potential,h.M

goal=np.array(invariants(1.5,1.,1.)[:2])
for k in [np.sqrt(2.2),np.sqrt(5.3),np.sqrt(9.8)]:
    M,H,vir,Mstar=invariants(k,1.,1.)
    assert abs(M/Mstar-1)<2.e-6 and abs(vir/H)<2.e-6
    a=np.sqrt(H/M*goal[0]/goal[1])
    b=M/(a*a*goal[0])
    right=np.array(invariants(k,a,b)[:2])
    wrong=np.array(invariants(k,a,b,True)[:2])
    err=max(abs(right/goal-1))
    ctrl=max(abs(wrong/goal-1))
    print(f"k={k:.5f} a={a:.6f} b={b:.6f} calibrated<1e-7 {err<1.e-7} omit height factor {ctrl:.4g}")
    assert err<1.e-7 and ctrl>.001
# Integrate the directional phase directly and minimize over opposite fields.
dist=np.linspace(.01,43.,1200)
angular=np.cos(dist[:,None]*z)@w/2
ratio=np.sqrt((1+angular)/2)
print(f"worst opposite-field ratio {min(ratio):.6f} at kr={dist[np.argmin(ratio)]:.3f}")
assert min(ratio)>np.sqrt(3./8.) and min(ratio)<.64
# A single direction can instead cancel the two fields.
assert abs(1+np.exp(1j*pi))<1.e-12
print("PASS mass and energy from velocity quadrature, virial, height control and directional averaging")

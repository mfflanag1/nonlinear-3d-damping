"""Independent off-center test of the whole-space force identity. Use
two translated equal uniform balls, their direct fields, and quadrature
inside the source balls. Outside the balls the field is retained.
"""
import numpy as np
from scipy.special import roots_legendre
def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2
def run(d):
    # origin at midpoint, centres at z=+-d. Unit radii and masses.
    # Integrate in r and mu=z/r. Split at all force-law transitions.
    total=inner=moment=0.
    for left,right in [(0,d-1),(d-1,d+1),(d+1,12.)]:
        r,wr=gauss(66,left,right)
        for a,w in zip(r,wr):
            m=(a*a+d*d-1)/(2*a*d)
            cuts=[-1,-m,m,1] if m<1 else [-1,1]
            for c,e in zip(cuts,cuts[1:]):
                mu,wm=gauss(32,c,e)
                p=np.sqrt(1-mu*mu)*a
                z=a*mu
                rm=np.hypot(p,z-d)
                rp=np.hypot(p,z+d)
                em=np.maximum(1,rm)**-3
                ep=np.maximum(1,rp)**-3
                Dp=p*(ep-em)
                Dz=(z+d)*ep-(z-d)*em
                rho=3/(4*np.pi)*((rm<1).astype(float)-(rp<1))
                W=2*np.pi*a*a*w*wm
                total+=W@(Dp**2+Dz**2)
                inner+=W@((Dp**2+Dz**2)*(rho!=0))
                moment+=W@((p*Dp+z*Dz)*rho)
    # Tail from 12 to infinity by inversion.
    u,wu=gauss(42,0,1/12)
    mu,wm=gauss(52,-1,1)
    for y,w in zip(u,wu):
        p=np.sqrt(1-mu*mu)/y
        z=mu/y
        ep=np.hypot(p,z+d)**-3
        em=np.hypot(p,z-d)**-3
        total+=2*np.pi*w/y**4*(wm@((p*(ep-em))**2+((z+d)*ep-(z-d)*em)**2))
    predicted=-8*np.pi*moment
    analytic=4*np.pi*(12/5-1/d)
    print("d %.2f full %.7f moment rel %.3g exact rel %.3g source-only fraction %.4f"%
          (d,total,abs(total/predicted-1),abs(total/analytic-1),inner/total))
    assert abs(total/predicted-1)<5.e-8 and abs(total/analytic-1)<5.e-8
    assert inner<.6*total
for d in [1.13,1.54,2.10]:run(d)
print("PASS virial identity for the full field and omission-of-vacuum control.")

"""An anchor-integrated test of the singular radial weight.
Use exact arc lengths in anchor time and accurate sampled energies.
Align the observation clock with a near-diameter period.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from orbits import Orbit

def compare(k,number):
    star=Orbit(k)
    E=star.u0+.44
    # A small squared angular momentum fixed throughout this test.
    d=1./(9*number)
    ell=.8*d*d
    x0=star.freq(E,ell)
    step=2*np.pi/x0
    # A finite sequence of equally spaced observations.
    # Average over a uniform anchor phase in one orbit, counting Q^2.
    # For the pair separation l, the anchor overlap is a triangular function.
    # For a fixed theta the common shift leaves that average unchanged.
    energy=np.linspace(E-.13,E+.13,257)
    x=CubicSpline(energy,[star.freq(v,ell) for v in energy])
    # Independent angular integral of 1/r^2 on each stellar orbit.
    p,w=leggauss(256)
    t=(1+p)*np.pi/2
    def radial(e):
        a,b=star.turns(e,ell)
        r=a+(b-a)*np.sin(t/2)**2
        return x(e)*(b-a)/4*np.dot(w,np.sin(t)/(r*r*np.sqrt(star.V(r,e,ell))))
    weight=CubicSpline(energy,[radial(v) for v in energy])
    def moment(n,flat):
        y=np.linspace(energy[0],energy[-1],n+1)
        y=(y[1:]+y[:-1])/2
        offset=step*x(y) if not flat else 2*np.pi
        width=2.9*d
        total=number*2*width
        for l in range(1,number):
            phase=abs((l*offset+np.pi)%(2*np.pi)-np.pi)
            total+=2*(number-l)*np.maximum(2*width-phase,0.)
        return np.mean(weight(y)*total)/(2*np.pi*number)
    first=moment(64000,False)
    fine=moment(128000,False)
    wrong=moment(32000,True)
    print(f"k={k:.2f} samples={number:2d} normalized weighted count {fine:.6f}",
          f"refinement {abs(fine-first):.3e} flat {wrong:.4f}")
    assert abs(fine-first)<.0001
    assert wrong/fine>.55*number
    return fine
for k in (1.14,2.97):
    out=[compare(k,n) for n in (8,24,64)]
    assert max(out)/min(out)<1.12
print("PASS weighted resonance overlaps, shrinking radii and collapsed-twist control")

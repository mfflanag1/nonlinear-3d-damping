"""Two square root singularities at neighboring turning radii.
Use actual stellar trajectories on a distant annulus. Independently
integrate over the two profiles to test the logarithmic loss.
"""
import numpy as np
from scipy.integrate import quad
from star import Star
s=Star(1.6)
R=100*s.R
j=s.moment(.9)
def test(d,drop):
    h=1+d
    top=min(1,h)
    # r/R=top-x^2. After removing the first square root, the other
    # singularity has the scale sqrt(abs(d)).
    def integrand(x):
        z=top-x*x
        # Difference of effective energies evaluated in factored form.
        coef=s.M/R/(z*h)-.5*(j/R)**2*(h+z)/(z*h)**2
        v=np.sqrt(2*coef/(s.M/R))
        part=2/v
        if drop:
            return part*(1 if d<0 else x/np.hypot(x,np.sqrt(abs(d))))
        return part/np.hypot(x,np.sqrt(abs(d)))
    return quad(integrand,0,np.sqrt(top-.5),epsabs=1.e-10,epsrel=1.e-11)[0]
for sign in (-1,1):
    z=np.arange(3.,13.)
    vals=np.array([test(sign*10**(-p),False) for p in z])
    alt=np.array([test(sign*10**(-p),True) for p in z])
    slope=np.diff(vals)/(np.log(10))
    expected=1/np.sqrt(2*(1-j**2/(s.M*R)))
    print(f"side={sign:+d} fitted slope={slope[-1]:.6f} predicted={expected:.6f} max without second turn={alt.max():.4f}")
    assert np.max(abs(slope[-4:]-expected))<.0001
    assert alt.max()<1.2 and vals[-1]>15
print("PASS coincident turns. Removing the observation weight misses logarithmic growth.")

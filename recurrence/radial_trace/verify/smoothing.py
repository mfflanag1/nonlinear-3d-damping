"""Direct translated-ball integration versus projected radial smoothing."""
import numpy as np
from scipy.special import roots_legendre
from star import Star

x,w=roots_legendre(240)
st=Star(2.)
R=.8
# Model even compactly supported kernel, radial displacements with density proportional
# to a^2(1-a^2)^4. Project it onto a spatial axis by averaging over the sphere.
a=(x+1)*.5
wk=w*a*a*(1-a*a)**4
wk=wk/wk.sum()
def mass(delta):
    shifts=delta*a[None,:]
    r=R+x[:,None]*delta
    rho=st.values(r[:,0])[2]
    # Uniform cosine. The translated 3D ball is counted via its exact cap.
    def cdf(t):
        return np.clip(.5*(1+t),0,1)
    actual=cdf((R**2-r*r-shifts**2)/(2*r*shifts))
    projected=cdf((R-r)/shifts)
    # Control using a purely outward shift, discarding the zero first moment.
    outward=(r+shifts<R)
    measure=delta*w*rho*r[:,0]**2
    return np.array([measure@((actual-approx)@wk) for approx in (projected,outward)])
errors=[]
for delta in [.08,.04,.02,.01,.005]:
    p,c=mass(delta)
    print(f"width {delta:.4f}  translated minus projected {p:.5e}  one-sided {c:.5e}")
    errors.append([p,c])
orders=np.log2(abs(np.array(errors[:-1])/errors[1:]))
assert np.max(abs(orders[:,0]-2))<.02 and np.max(abs(orders[:,1]-1))<.08
print("PASS radial convolution geometry on a stellar density with a first-order control")

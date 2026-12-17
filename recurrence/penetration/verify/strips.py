"""Test coarea through a degenerate turning velocity.
Unweighted slices of u^2 - y^4 can exceed a linear bound.
Integrate first in u over the exact strip. Use both signs of u.
"""
from scipy.integrate import quad
import numpy as np

def strip(h):
    def yint(y):
        b=np.sqrt(y**4+h)
        a=np.sqrt(max(y**4-h,0))
        # Componentwise absolute gradient, equivalent to the Euclidean length.
        return np.array([b*b-a*a+4*y**3*(b-a),b-a])
    return np.array([2*quad(lambda y:yint(y)[i],0,1,points=[h**.25],epsabs=1e-14)[0]/h for i in [0,1]])
a=np.stack([strip(2.**(-j)) for j in [6,10,14,18,22]])
for i,v in enumerate(a):
    print(f'width 2^-{6+4*i} weighted/h {v[0]:.5f} bare/h {v[1]:.4f}')
assert a[:,0].max()<9 and a[-1,1]>14*a[0,1]
# Sum squared profiles for nested spatial sets saturating the two norm constraints.
# G_i=h_i on a spatial interval of length m_i/h_i^2, h_i increasing.
for n in [4,12,40,120]:
    h=2.**np.arange(n)
    width=1/(n*h*h)
    direct=(width-np.r_[width[1:],0.])@np.cumsum(h)**2
    naive=np.sum(h*np.sqrt(width))**2
    print(f'bands {n} actual {direct:.4f} triangle {naive:.2f}')
    assert direct<3.01 and abs(naive-n)<1.e-10
print('PASS weighted turning strip and cross terms versus unweighted and triangle controls')

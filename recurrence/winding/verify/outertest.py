"""Outer turning overlap. Compare singular radial integration in the physical
coordinate to an independently desingularized integral. Measure the logarithmic loss.
"""
import numpy as np
from scipy.integrate import quad
def test(relative):
    # Kepler radial time measure at a zero-angular-momentum ellipse.
    # r = b sin^2(s), dr time weight = 4/pi sin^2(s) ds.
    b=1.+relative
    physical=quad(lambda r: 2*np.sqrt(r)/(np.pi*b*np.sqrt(b-r)),.5,1.,
                  weight='alg',wvar=(0,-.5),epsabs=2.e-11,epsrel=2.e-11)[0]
    # change to s=asinh(sqrt((1-r)/relative)), use the exact product cancellation
    cap=np.arcsinh(np.sqrt(.5/relative))
    second=quad(lambda s:4*np.sqrt(1-relative*np.sinh(s)**2)/(np.pi*b),0,cap)[0]
    return physical,second
gaps=10.**(-np.arange(2.,9.))
vals=np.array([test(y) for y in gaps])
print('relative %.3g overlap ratio %.3g'%(np.max(abs(vals[:,0]/vals[:,1]-1)),vals[-1,1]/vals[0,1]))
assert np.allclose(vals[:,0],vals[:,1],rtol=1.e-8)
alpha=np.polyfit(-np.log(gaps[-4:]),vals[-4:,1],1)[0]
print('logarithmic slope %.6f'%alpha)
assert abs(alpha-2/np.pi)<.001
# The zero-log control at fixed rescaled mass cannot predict the last integral.
assert vals[-1,1]>3*vals[0,1]
print('PASS double-turn time overlap, bounded-kernel approximation misses logarithmic growth')

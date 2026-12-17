"""Cell estimates for a rapidly translated angular law. A curved displacement
has a different error from the (potentially much larger) affine displacement.
Angular square errors of one bounded harmonic are evaluated exactly.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
q,w=leggauss(160)
def local_error(N,S,power):
    k=np.sqrt(N)
    # Delta=N^(-7/8) is the theorem's cell choice with epsilon=1/2.
    delta=N**(-.875)
    # z=(x-center)/Delta
    z=.5*q
    # The variable part of the phase is quadratic. Subtract the secant.
    curvature=8.*N**power
    actual=S*delta*z+.5*curvature*delta**2*z*z
    secant=S*delta*z+.125*curvature*delta**2
    return np.sqrt(w@(1-np.cos(k*(actual-secant)))/2), np.sqrt(w@(1-np.cos(k*actual))/2)
for m in (6,8,10,12):
    N=float(2**(2*m))
    e,plain=local_error(N,1.e4*N,1.)
    shifted,_=local_error(N,-1.e3*N,1.)
    wrong,_=local_error(N,1.e4*N,1.25)
    # Use a second computation with the common affine part removed in advance.
    predicted,_=local_error(N,0.,1.)
    print(f"N=2^{2*m} translated {e:.7f} omitted slope {plain:.5f}",
          f"higher curvature {wrong:.6f}")
    assert abs(e-predicted)<3.e-7 and abs(shifted-predicted)<3.e-7
    assert e<.08 and plain>.55 and wrong>.4
print("PASS cell approximations, arbitrary slope sign and high-curvature control")

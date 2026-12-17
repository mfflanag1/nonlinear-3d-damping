"""The covariance argument needs a continuum of frequencies, not a
single eigenvector or a small discrete replacement for the population.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

# E uniform on [0,1] with frequency scale 1+E. Scalar coefficient exp(i tau).
# Use the time kernel in one computation, energy pairs in the other.
u,w=leggauss(540)
u=(u+1)/2
w=w/2
for T in (4.,24.,144.,512.):
    sinc=np.sinc(T*(u[:,None]-u[None,:])/(2*np.pi))
    pair=w@(sinc*sinc)@w
    t=2*w@((1-u)*np.sinc(T*u/(2*np.pi))**2)
    assert abs(pair-t)<1.e-10
    print('length %.0f  trace square %.8f  direct %.8f  monochromatic %.1f'%(T,pair,t,1.))
assert pair<.015 and pair>0
# Removing the entire invariant space is necessary.
atom=np.ones_like(u)
bad=.25*pair+.25+.5*(w@np.sinc(T*(1+u)/(2*np.pi))**2)
assert bad>.25
print('half of the norm squared in the fixed projection gives %.7f'%bad)
print('PASS continuous covariance, slow spectral atom and unremoved invariant term separated')

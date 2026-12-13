"""Haar averaging of orientation factors. Use sampled real-space harmonics
on tilted orbits, no angular momentum recoupling coefficients as input."""
import numpy as np
from scipy.special import roots_legendre, lpmv, gammaln
c,w=roots_legendre(48)
w=w/2
t=2*np.pi*np.arange(128)/128
x=c[:,None]*np.cos(t)
y=np.sin(t)[None,:]
z=-np.sqrt(1-c[:,None]**2)*np.cos(t)
def coeff(l,m,nu):
    norm=np.sqrt((2*l+1)*np.exp(gammaln(l-m+1)-gammaln(l+m+1)))
    Y=norm*lpmv(m,l,z)*np.exp(1j*m*np.arctan2(y,x))
    return np.mean(Y*np.exp(-1j*nu*t),axis=1)
for m in (2,-2):
    for nu in (0,2,-2):
        v=coeff(2,m,nu)
        def obs(l,power):
            return np.vdot(coeff(l,m,nu),w*v*c**power)
        leak=max(abs(obs(l,1)) for l in range(3,12))
        ctrl=abs(obs(4,2))
        print("m %+d nu %+d norm %.6f directed %+.6f leak %.2g control %.6f"%
              (m,nu,obs(2,0).real,obs(2,1).real,leak,ctrl))
        expected=.25 if nu==0 else .375
        assert abs(obs(2,0)-expected)<3e-13
        assert abs(obs(2,1)-m*nu*expected/6)<3e-13
        assert leak<3e-13 and ctrl>.01
print("PASS orientation weights and degree preservation. A squared axial factor leaks into degree four.")

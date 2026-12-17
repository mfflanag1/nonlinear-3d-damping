"""Check the signed outer precession coefficient in two independent ways.
Finite-index values are diagnostic. They are not interval certificates.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
q,w=leggauss(144)
t=(q+1)*np.pi/2
for k in (1.01,1.1,1.2,1.5,2.,2.75,3.25,3.45):
    star=Star(k,1.e-6)
    R=star.R
    r=R*np.sin(t/2)
    P=2*star.profile(r)[0]/(R**2-r*r)
    T=np.pi/2*(w@(1/np.sqrt(P)))
    d=np.pi/2*(w@((P**(-.5)-R/np.sqrt(2))/r**2))
    ratio=d*R**2/T
    # Extrapolate the symmetric j^2 expansion using a direct Cartesian integration.
    def direct(j):
        TT,ang=star.orbit(0.,j)
        return (ang-np.pi)/j*R**2/TT
    obs=(4*direct(.0025)-direct(.005))/3
    print('k=%.2f R=%.5f  ratio %.7f  observed %.7f  excess %+.6f'%(k,R,ratio,obs,obs-1))
    assert abs(ratio/obs-1)<1.e-5
    if k==1.01:
        assert obs<.92
    if k>1.3:
        assert obs>1.05
    assert abs(.5*ratio-obs)>.3
print('PASS signed diameter derivative versus orbits, universal sign and half coefficient rejected')

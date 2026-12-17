"""Global shell normalization from physical velocity/radius integrals and the action formula."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import beta
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
q,w=leggauss(120)
s=(1+q)/2
for k in (1.06,1.5,2.,2.4,3.15):
    star=Star(k)
    R=star.R
    slope=star.profile(R)[1]/R**2
    # Integrate velocities on [0,sqrt(2y)] and compute mass above R_h.
    # Use coefficient one for both measures. It cancels in their ratio.
    speed=2**1.5*2*np.pi*(w@(s**2*(1-s*s)**k))
    def exact(h):
        r0=brentq(lambda r:star.profile(r)[0]-h,.3*R,R)
        r=r0+s*(R-r0)
        return 2*np.pi*(R-r0)*(w@(r*r*speed*star.profile(r)[0]**(k+1.5)))
    # The phase prefactor in the proof, using the actual period convention.
    per=star.orbit(0.,.003)[0]
    nu=np.pi/per
    C=2*np.sqrt(2)/(per*slope)
    norm=4*np.pi**2*C*beta(k+1,1.5)/nu
    act=norm*2*np.pi*R*R/(k+2.5)
    def rat(e):
        h=e*slope*R
        return exact(h)/(h**(k+2.5)*act)
    r1,r2=rat(1.e-3),rat(1.e-4)
    print('k %.2f ratio %.8f %.8f linearly extrapolated %.9f   no cover %.6f'%(
          k,r1,r2,(10*r2-r1)/9,r2/2))
    assert abs((10*r2-r1)/9-1)<2.e-6 and abs(r2/2-1)>.4 and 1-r2<(1-r1)*.12
print('PASS Cartesian phase mass and shell factor agree, dropping the cover fails')

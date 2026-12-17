"""Velocity-cap gain using the exact spherical force. A comparison
distribution with a much wider angular tail defeats the extra factor b."""
import numpy as np
from scipy.integrate import cumulative_trapezoid as cumint
pi=np.pi
# f=1_{j<w}1_{v<1}(1-r^2)_+ . The velocity-slice volume is analytic.
def field(b,w):
    r=np.linspace(1.e-8,1.,40001)
    V=4*pi/3*(1-np.maximum(0.,1-(w/r)**2)**1.5)
    rho=(1.-r*r)*V
    norm=np.sqrt(4*pi*np.trapezoid((r*(1.-r*r))**2*V,r))
    M=4*pi*cumint(rho*r*r,r,initial=0.)
    F=np.sqrt(4*pi*(np.trapezoid((M/r)**2,r)+M[-1]**2))
    return F/(b*norm)

ratios=[]
for b in (1/16,1/64,1/256,1/1024):
    tight=field(b,b)
    loose=field(b,np.sqrt(b))
    print(f"b={b:.7f} tight={tight:.4f} wide={loose:.4f}")
    ratios.append((tight,loose))
assert max(r[0] for r in ratios)<8*pi*np.sqrt(2*pi)
assert ratios[-1][1]>7*ratios[0][1] and ratios[-1][1]>25*ratios[-1][0]
print("PASS angular-cap gain against a broadened velocity distribution")

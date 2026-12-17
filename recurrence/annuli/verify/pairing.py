"""A two-window dual-norm comparison with a large static background.
Use a physical-space Poisson solve, not a scaled copy of the force."""
import numpy as np
from scipy.integrate import cumulative_trapezoid as cint

def norm(q,q2,R,l,condition):
    r=np.linspace(0,R/l,65000)
    def rho(t):
        c=1 if condition else .65
        return 20*np.cos(4*r)+np.sin(3*(t**c)*r)*np.exp(-((t**c)*r)**2)
    # Gradient of the Dirichlet potential of a radial source.
    mass=cint((rho(l*q)-rho(l*q2))*r**2,r,initial=0.)
    return np.sqrt(4*np.pi*np.trapezoid((mass[1:]/r[1:])**2,r[1:]))
ref=[norm(.76,.39,4.,1.,v) for v in (True,False)]
for s in [.5,.25,.125,.0625]:
    y=[norm(.76,.39,4.,s,v)/u*s**2.5 for u,v in zip(ref,(True,False))]
    print(f"lambda {s:.4f} recovered {y[0]:.10f} wrong clock {y[1]:.5f} wrong power {y[0]/s:.3f}")
    assert abs(1-y[0])<1.e-7 and abs(1-y[1])>.15 and abs(1-y[0]/s)>.8
print("PASS paired Dirichlet comparison and rejection of incorrect dilation and power")

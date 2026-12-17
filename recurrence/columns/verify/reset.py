"""Signed work between interior times along a characteristic in a prescribed time-dependent potential."""
from osc import Model
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import simpson

def test(k):
    m=Model(k,.008)
    a,c=.037,1.1
    E=m.Eder(a,c)[0]
    ell=2*a*E-m.B(a)
    def amplitude(t):
        return .027*np.sin(1.89*t)+.013*np.cos(.52*t)
    def speed(t):
        return .027*1.89*np.cos(1.89*t)-.013*.52*np.sin(.52*t)
    # The extra potential is amplitude(t) exp(-r^2).
    def rhs(t,z):
        r,w=z
        return (w,ell/r**3-m.star.slope(r)+2*r*amplitude(t)*np.exp(-r**2))
    t=np.linspace(0,18,8193)
    path=solve_ivp(rhs,[0.,18.],[np.sqrt(a),0.],t_eval=t,method="DOP853",rtol=3.e-12,atol=3.e-14)
    assert path.success
    r,w=path.y
    free=.5*(w*w+ell/r**2)+m.star.values(r)[0]
    now=free+amplitude(t)*np.exp(-r**2)
    assert max(now)<m.e0
    Vj=-speed(t)*np.exp(-r**2)
    height=(m.e0-now)**k
    worst=bad=0.
    for l,d in [(232,3476),(836,5764),(2390,6132),(534,8130)]:
        ix=slice(l,d+1)
        def read(e):
            return -simpson(k*(m.e0-e[ix])**(k-1)*Vj[ix],x=t[ix])
        # The actual transported value is constant, leaving this difference.
        expected=height[l]-height[d]
        worst=max(worst,abs(read(now)-expected))
        bad=max(bad,abs(read(free)-expected))
    assert worst<2.e-8 and bad>1.e-5 and bad>1.e4*worst
    print(f"k={k:.1f} largest endpoint error={worst:.2e} wrong-weight control={bad:.2e}")
for k in (1.5,2.6,3.,3.3):
    test(k)
print("PASS moving energy vs quadrature on interior windows of prescribed dynamics, frozen-weight control")

"""Test grazing residence by physical-time radial motion through an exact shell."""
import numpy as np
from scipy.integrate import solve_ivp


def measure(t, a, side):
    # Positive density 3/(4 pi) on the test shell. Continue by vacuum on each
    # side down to 1/2, where a compact central core could be attached.
    ell=1+side*a
    def ode(time, y):
        r,w=y
        M=min(1+t,max(1-t,r*r))**1.5
        return w, (ell-r*M)/r**3
    def exit_(time, y):
        return side*(y[0]**2-1)-t
    def turn(time,y):
        return side*y[1]
    turn.direction=-1
    turn.terminal=True
    res=solve_ivp(ode,(0.,16.),[1.,0.],rtol=5.e-12,atol=5.e-14,
                  events=(exit_,turn),method="DOP853",max_step=.025)
    assert res.success and res.y[0].min()>.5 and res.y[0].max()<2.
    u=res.t_events[0][0]
    h=res.t_events[1][0]
    # Independent harmonic prediction, only valid up to the exit.
    assert abs(u/np.arcsin(np.sqrt(t/a))-1.)<3.e-6
    return h,u/h


if __name__=="__main__":
    for side in [-1,1]:
        for a in [.025,.09,.21]:
            half,frac=np.asarray([measure(q*a,a,side)
                                  for q in [1.e-2,1.e-4,1.e-6,1.e-8]]).T
            scaled=frac/10.**(-np.arange(1,5))
            bad=frac/10.**(-2*np.arange(1,5))
            print(f"side {side:+d}, a={a:.3f}, half-period {half.min():.5f}..{half.max():.5f}, "
                  f"scaled fraction {scaled.min():.5f}..{scaled.max():.5f}, "
                  f"linear ratio growth {bad[-1]/bad[0]:.1f}")
            assert .5<half.min()<=half.max()<9.
            assert .10<scaled.min() and scaled.max()<1.1*scaled.min()
            assert bad[-1]/bad[0]>900
    print("PASS turning inside thin shell and square-root residence")

"""Resolve an exact frequency crossing at zero radial velocity.
Integrate in physical radial velocity, compare to a local quadratic prediction.
"""
import numpy as np
from scipy.special import roots_legendre
from orbits import Star, pi

def resonance(star):
    r,u=.53,.021
    E0=star.W(r)+.5*u*u
    j=r*u
    n,p=11,-2
    def freq(E):
        H,B,*_=star.periods(E,j,n=96)
        return (n*pi+p*j*B)/H
    dE=2.e-4
    d=(freq(E0-2*dE)-8*freq(E0-dE)+8*freq(E0+dE)-freq(E0+2*dE))/(12*dE)
    assert d<0
    freq0=freq(E0)
    # Quadrature on a graded mesh in w. The left endpoint is the resonant state.
    z,w=roots_legendre(24)
    edges=np.r_[0.,.6*2.**np.arange(-12,1)]
    lo,hi=edges[:-1],edges[1:]
    wr=((lo+hi)[:,None]+(hi-lo)[:,None]*z)*.5
    wt=(hi-lo)[:,None]*w
    f=np.array([freq(E0+.5*a*a) for a in wr.ravel()]).reshape(wr.shape)
    expect=pi*np.sqrt(n/abs(d))
    vals=[]
    for T in [128.,2048.,32768.]:
        obs=T*n*np.sum(wt/(1+(T*(f-freq0))**2))
        val=obs/np.sqrt(T*n)
        # A nondegenerate interior crossing would give a constant before rescaling.
        shifted=T*n*np.sum(wt/(1+(T*(f-freq0+.35))**2))
        print(f"k={star.k:.2f} T={T:.0f} scaled={val:.7f} limit={expect:.7f} raw={obs:.3f} shifted={shifted:.3f}")
        vals.append((val,obs,shifted))
    assert abs(vals[-1][0]/expect-1)<.002
    assert vals[-1][1]>15.8*vals[0][1]
    assert vals[-1][2]<.08*vals[-1][1]
    # A false bound uniform at a turning point is rejected by the raw ratios above.

for k in (1.12,2.8):
    resonance(Star(k))
print("PASS velocity quadrature at a turning resonance and detuned control")

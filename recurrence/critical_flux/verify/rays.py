"""Concentrated, reversed and dispersed data with the same large angular indices.
The chart is the true stellar frequency on nearly diametral levels.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from orbits import Orbit

def check(k,side):
    star=Orbit(k)
    d=1/96
    ell=.88*d*d
    e=star.u0+np.linspace(.25,.77,377)
    O=np.array([star.freq(a,ell) for a in e])
    assert np.diff(O).max()<0
    span=O[0]-O[-1]
    n=8192
    x=O[-1]+span*np.arange(n)/n
    energy=PchipInterpolator(O[::-1],e[::-1])(x)
    taper=np.maximum(0.,1-((energy-star.u0-.51)/.25)**2)**4
    delays=side*(60+np.arange(9)*3.91+np.sin(np.arange(9))*.28)
    js=np.arange(65,119)
    xi=2*np.pi*np.fft.fftfreq(n,span/n)
    shift=np.exp(1j*js[:,None]*x)
    # A positive baseline plus a bounded sum of narrow real angular patterns
    # can realize the positive coefficients below up to a common factor.
    h=np.zeros_like(shift)
    for t in delays:
        h+=d*taper*np.exp(1j*js[:,None]*x*t)
    h/=len(delays)
    power=abs(np.fft.fft(h,axis=1))**2
    def fractions(sched):
        ctr=js[:,None]*sched
        rows=np.zeros_like(power,dtype=bool)
        for center in ctr.T:
            rows|=abs(xi[None,:]-center[:,None])<72
        return power[rows].sum()/power.sum(),rows.mean()
    near,share=fractions(delays)
    reverse,_=fractions(-delays)
    offset,_=fractions(delays+side*1.8)
    broad=(power*(abs(xi)<1.6e4)).sum()/power.sum()
    pulse=np.array([np.mean((h*np.exp(-1j*js[:,None]*x*t)).sum(axis=0))
                   for t in delays])
    control=np.array([np.mean((h*np.exp(1j*js[:,None]*x*t)).sum(axis=0))
                     for t in delays])
    print(f"k {k:.2f} side {side:+d} detected {near:.5f} broad {broad:.5f}",
          f"share {share:.4f} reversed {reverse:.2e} offset {offset:.4f}")
    print(f"  phase readings min {abs(pulse).min():.6f}",
          f"reversed max {abs(control).max():.2e}")
    assert broad>.99 and near>.93 and share<.025
    assert reverse<1.e-8 and offset<.1
    assert abs(pulse).min()>500*abs(control).max()
    # Preserve energy in each angular harmonic, scramble all phases.
    rng=np.random.default_rng(3115)
    random=h*np.exp(2j*np.pi*rng.random(h.shape))
    assert np.allclose(abs(random),abs(h))
    mis=np.array([np.mean((random*np.exp(-1j*js[:,None]*x*t)).sum(axis=0))
                 for t in delays])
    assert abs(mis).max()<.05*abs(pulse).min()

for k in (1.10,2.8):
    for side in (-1,1): check(k,side)
print("PASS narrow frequency strips on both sides, sign, timing and phase controls")

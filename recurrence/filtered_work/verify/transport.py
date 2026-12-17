"""Discontinuous levels under exact shear. The frequency cutoff goes FIRST.
Compute Fourier coefficients from values on a shifted mesh. Independent model
of the block-end test, not a gravitational solution.
"""
import numpy as np
for k in (11,23,43):
    for t in (1/16,1/64,1/256):
        # theta=0, x across one period. After rotation through k the x
        # dependence drops out, then sample theta on one angular period.
        n=2**18
        grid=(np.arange(n)+.3)*2*np.pi/n
        a=np.sqrt(t)/k**2
        def obs(x,ang):
            v=k*k*x+k*ang
            return (np.cos(v)>0).astype(float)-(np.cos(v+k*k*a)>0).astype(float)
        x=grid/(k*k)
        start=obs(x,0.)
        ang=grid/k
        end=obs(.774,ang-k*.774)
        assert np.array_equal(start,end)
        # Projection in x onto |xi|<k^2 on a function of period 2pi/k^2.
        before=abs(start.mean())
        after=abs(np.mean(end*np.exp(-1j*k*ang)))
        exact=2*np.sin(np.sqrt(t)/2)/np.pi
        assert before<1.e-6 and abs(after/exact-1)<.0004
        # Affine translation at the lower transverse band: sum of 1/tau
        # perturbations with scaled size tau^(1-eta) sqrt(tau).
        low=np.sqrt(t)*t**(1-1/32)
        saving=abs(np.expm1(1j*low))/t
        naive=after/t
        print(f"k {k:2d} tau {t:.7f} before {before:.2e} after {after:.7f}",
              f"low sum {saving:.5f} high sum {naive:.5f}")
        assert saving<.30 and naive>1.
print("PASS noncommutation on bounded level sets, refinement in scale and wrong-order control")

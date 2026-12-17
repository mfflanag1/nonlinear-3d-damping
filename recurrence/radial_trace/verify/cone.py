"""Fourier exclusion on free trajectories and an inadmissible compact pulse."""
import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

# Schwartz regularity is not needed in this one-dimensional line test.
# A sinc^8 envelope gives total frequency width .32 per temporal/spatial factor.
s = np.linspace(-420., 420., 42001)
def line(v, omega, x):
    y = x + s*v
    win = np.sinc(.04*s/np.pi)**8 * np.sinc(.04*y/np.pi)**8
    return abs(simpson(win * np.exp(1j*(omega*s-y)), x=s))
off = max(line(v, 3., x) for v in np.linspace(-1.5, 1.5, 25) for x in [-2., .1, 3.])
inside = line(1.25, 1.25, .1)
fast = line(3., 3., .1)
print(f"free line worst outside speed cone {off:.3e}   matched {inside:.3f}   overspeed {fast:.3f}")
assert off < 5.e-8 and min(inside, fast) > 10.

# Smooth mean-zero radial potential whose gradient is -2y for |y|<1.
def bump(x):
    out = np.zeros_like(x)
    mask = abs(x)<1
    out[mask] = np.exp(-1/(1-x[mask]**2))
    return out
def expinv(x):
    a = np.zeros_like(x)
    a[x>0] = np.exp(-1/x[x>0])
    return a
def pairing(n):
    x, w = roots_legendre(n)
    r = 2*(1+x)
    wr = 2*w*r*r
    low, high = expinv(2-r), expinv(r-1)
    core = (3-r*r)*low/(low+high)
    out = bump(2*(r-3))
    potential = core-out*(wr@core)/(wr@out)
    # Transform of the Laplacian by parts. Compare with axial angular quadrature.
    k, omega = .82, 3.
    assert omega > (1+1.5)*k
    tm = (w@(bump(x)*np.cos(omega*x)))/(w@bump(x))
    radial = wr@(potential*np.sinc(k*r/np.pi))
    direct = (wr*potential)@(np.cos(k*r[:,None]*x)@w)*.5
    assert abs(radial-direct)<2.e-11 and abs(wr@potential)<1.e-12
    return -4*np.pi*k*k*tm*direct
p, q = pairing(800), pairing(1200)
print(f"pulse divergence Fourier value {q:.8f}   refinement difference {abs(p-q):.2e}")
assert abs(p-q)<1.e-7 and abs(q)>1
print("PASS free transport exclusion, matched and overspeed controls, compact pulse signal")

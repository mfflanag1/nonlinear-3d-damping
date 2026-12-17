"""A twisted annulus with many turns, testing §13's corrected winding area.
The residual action stays macroscopic as the strip width tends to zero.
"""
import numpy as np
from scipy.special import roots_legendre


def check(n):
    j, amp, stop = 1.2, .12/n, np.pi/3
    t = (2*np.pi*n-stop)/(amp*np.sin(stop))
    # Spatial polar orientation: r=3+sqrt(2i)cosθ and w=−sqrt(2i)sinθ.
    def polygon(count):
        x = np.linspace(0., stop, count+1)
        i = j+amp*np.sin(x)
        theta = x+t*i
        r = 3+np.sqrt(2*i)*np.cos(theta)
        w = -np.sqrt(2*i)*np.sin(theta)
        dr = np.roll(r, -1)-r
        return np.sum((w+np.roll(w, -1))*dr/2)
    # Richardson on the Cartesian area includes the radial closing segment.
    raw = (4*polygon(2*n*1700)-polygon(n*1700))/3
    corr = raw-2*np.pi*n*j
    # Independent integral over rays: solve each of the n crossings.
    a, w = roots_legendre(94)
    phase = np.pi*(1+a)
    target = 2*np.pi*np.arange(n)[:, None]+phase
    x = target/(t*amp+1)
    for _ in range(9):
        x -= (x+t*amp*np.sin(x)-target)/(1+t*amp*np.cos(x))
    assert np.max(abs(x+t*amp*np.sin(x)-target)) < 2.e-12
    signed = np.pi*amp*((np.sin(x)-np.sin(t*j+phase))@w).sum()
    wrong = abs(raw-signed)
    err = abs(signed-corr)
    print(f"turns={n:2d} width={amp:.5f} action={corr:.6f}"
          f" ray error={err:.2e} omitted interior={wrong:.3f}")
    assert err < 3.e-8 and wrong > 6*n and corr > .26


for count in (1, 5, 19, 64):
    check(count)

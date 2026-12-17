"""Check the stellar memory and period fold on an actual single orbit.
Direct time correlations use only integrated Cartesian trajectories.
Angular coefficients use radius quadrature on squared-turn coordinates.
"""
import numpy as np
from scipy.special import roots_legendre
from orbits import Star, pi


def values(g, s, d):
    b = s*d
    u, e, j, angle = g.orbit(s, b)
    T, trajectory = g.fly(s-b, j, 2.25*pi/u)
    t = np.arange(4096)*(T/4096)
    # B_in = r+.12 r^3, U_out = exp(-.3 r^2)
    def source(t):
        z = trajectory(t % T)
        return np.sum(z[:2]*z[2:], axis=0)*(1+.12*np.sum(z[:2]**2, axis=0))
    def test(t):
        return np.exp(-.3*np.sum(trajectory(t % T)[:2]**2, axis=0))
    S = source(t)
    lag = T*np.array([.045, .18, .34, .58, .88])
    C = np.array([-np.mean(S*test(t+l)) for l in lag])
    v, weights = roots_legendre(112)
    y = .5*pi*(1+v)
    x = s-b*np.cos(y)
    r = np.sqrt(x)
    dr = weights*.25*pi*b*np.sin(y)/r
    l = np.arange(1, 25)
    # Each angle comes from a separate endpoint quadrature.
    th = np.array([angle(q) for q in x])
    P = np.sin(l[:, None]*th)
    Pin = P @ (dr*r*(1+.12*x))
    Pout = P @ (dr*.6*r*np.exp(-.3*x))
    coeff = u*Pin*Pout/(pi**2*l)
    pred = 2*np.sin(lag[:, None]*(l*u)) @ coeff
    errors = lambda p: np.linalg.norm(C-p)/np.linalg.norm(C)
    assert np.linalg.norm(C) > 1.e-4
    # Clock identity for a freely advected pulse. Integrate a folded
    # coefficient of the actual field directly, off exact commensurability.
    p1, N = 1.147*T, 7
    W = 2*pi/p1
    width = N*p1
    grid = (np.arange(65536)+.5)*width/65536
    folded = np.mean(-test(grid)*np.exp(1j*W*grid))
    # For one harmonic of -test(t), inversion is by
    # (D-iz)^(-1) applied to the damping term and both endpoint traces.
    modes = np.r_[-l[::-1], l]
    a = -Pout/(l*pi)
    a = np.r_[a[::-1], a]
    ratio = modes*u-W
    raw = a*(-np.expm1(-1j*ratio*width))/(1j*width*ratio)
    seam = a*(1-np.exp(-1j*modes*u*width))/width
    z = W+1j/width
    def fold(sign):
        return np.sum((raw/width+sign*seam)/(1j*(modes*u-z)))
    assert abs(folded) > 1.e-5
    return (errors(pred), errors(-pred), errors(pred/2),
            abs(fold(1)/folded-1), abs(fold(0)/folded-1))


for k in (1.02, 1.5, 2.35, 3.47):
    star = Star(k)
    c, neg, half, seam, omit = np.array([
        values(star, s, d) for s, d in ((1.2, .13), (2., .58), (3., .98))
    ]).T
    print(f"k={k:.2f} correlation err={max(c):.2e} sign={min(neg):.4f}"
          f" half={min(half):.4f} fold err={max(seam):.2e} no seam={min(omit):.4f}")
    assert max(c) < 1.e-6 and min(neg) > 1.99 and min(half) > .49
    assert max(seam) < 1.e-6 and min(omit) > .2

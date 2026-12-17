"""Velocity integration and radial Poisson solve for the dilation in folds §10.
Units ΔU=(1−U)^(k+3/2) inside. Only interior points enter the check.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre, roots_jacobi, beta


def check(k):
    n = k+1.5
    a = 1.e-7
    def ode(r, y):
        return y[1], (1-y[0])**n-2*y[1]/r
    star = solve_ivp(ode, (a, 3.05), (a*a/6, a/3), dense_output=True,
                     method="DOP853", rtol=3.e-14, atol=1.e-15, max_step=.025)
    assert star.success
    radii = np.linspace(.23, 3., 37)
    # Integrate g directly to normalize. Use different rules for g and p.
    _, wg = roots_jacobi(61, k, .5)
    c = 1/(4*np.pi*4*np.pi*np.sqrt(2)*beta(1.5, k+1))
    factor = 4*np.pi*np.sqrt(2)*c
    rho0 = factor*np.sum(wg)/2**(k+1.5)
    zv, wv = roots_jacobi(46, k-1, .5)
    zr, wr = roots_legendre(65)
    r = radii[:, None]*(1+zr)/2
    u, du = star.sol(r.ravel()).reshape((2,)+r.shape)
    speed2 = (1-u[..., None])*(1+zv)
    dd = speed2-(r*du)[..., None]
    rho_d = factor*k*(1-u)**(k+.5)*(dd@wv)/2**(k+.5)
    field = -4*np.pi*(r*r*rho_d@wr)/(2*radii)
    base, slope = star.sol(radii)
    density = rho0*(1-base)**n
    rel = np.max(abs(field/(-4*np.pi*radii*density)-1))
    # Estimate the derivative of Dd along a Cartesian orbit.
    vel = np.array([.38, .29, -.15])
    pos = np.stack([radii, 0*radii, 0*radii], axis=1)
    acc = np.stack([-slope, 0*radii, 0*radii], axis=1)
    def d1(t):
        x = pos+t*vel+.5*t*t*acc
        v = vel+t*acc
        rr = np.linalg.norm(x, axis=1)
        return np.sum(v*v, axis=1)-rr*star.sol(rr)[1]
    h = .00006
    free = (d1(h)-d1(-h))/(2*h)
    actual = free-vel[0]*field
    target = -vel[0]*slope
    err = np.max(abs(actual/target-1))
    bad = np.max(abs(free/target-1))
    print(f"k={k:.2f} field error={rel:.2e} second iterate={err:.2e}"
          f" missing feedback={bad:.3f}")
    assert rel < 2.e-10 and err < 3.e-8 and bad > .9


for index in (1.02, 1.5, 2.35, 3.47):
    check(index)

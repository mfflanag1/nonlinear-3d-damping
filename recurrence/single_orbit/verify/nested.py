"""Abel gradients for a multiscale Plummer patch inside the n=3 star.

Differentiate in the interpolation parameter to avoid subtracting nearly
equal densities at tiny radii. A cutoff with 8 vanishing derivatives
suffices. Coordinate s=r^2, 6u'+4su''=(1-u)^3 in the original star.
"""
import numpy as np
from math import factorial, pi
from numpy.polynomial import Polynomial as Poly
from scipy.special import roots_legendre

star = Poly([0.0])
for m in range(19):
    star += Poly([0.]*(m+1)+[((1-star)**3).coef[m]/(2*(m+1)*(2*m+3))])
a, b = star.coef[1:3]
a2 = -1.5*a/(2*b)
pl = [0., a]
for i in range(2, len(star.coef)):
    pl.append(-pl[-1]*(i-.5)/(i*a2))
diff = np.array(pl)-star.coef
assert np.max(np.abs(diff[:3])) < 1e-16 and abs(diff[3]) > 1e-6
grid = np.linspace(0, .25, 50)
err = np.max(np.abs(6*star.deriv()(grid)+4*grid*star.deriv(2)(grid)
                    -(1-star(grid))**3))
assert err < 1e-13
print(f"stellar ODE residual={err:.2e}  cubic mismatch={diff[3]:.7e}")
cut = (Poly([1.,0.,-1.])**8).integ()
cut = (cut(1.)-cut)/(cut(1.)-cut(-1.))
lo = .25
xg, wg = roots_legendre(48)
xg, wg = (1+xg)/2, wg/2
theta, weights = roots_legendre(3)
theta, weights = (1+theta)/2, weights/2


def part(R, i, N, t, energies):
    base = Poly(star.coef*R**(2*np.arange(len(star.coef))-2.))
    raw = Poly(np.r_[0., 0., 0., diff[3:]*R**(2.*np.arange(len(diff)-3))])
    base = base+(i/N)*R**4*raw
    upper = base(1.)
    energy = np.minimum(energies/R**2, upper)
    values = np.zeros_like(energy)
    for left, right, chi in ((0., lo, Poly([1.])), (lo, 1., cut)):
        center, length = (left+right)/2, (right-left)/2
        S = Poly([center, length])
        V = raw(S)*chi
        Y = base(S)+R**4*(t/N)*V
        tmin = np.sqrt(np.maximum(0, Y(-1)-energy))
        tmax = np.sqrt(np.maximum(0, Y(1)-energy))
        width = tmax-tmin
        idx = width > 1.e-13
        if not np.any(idx):
            continue
        y = energy[idx,None]+(tmin[idx,None]+width[idx,None]*xg)**2
        z = 2*(y-Y(-1))/(Y(1)-Y(-1))-1
        for _ in range(5):
            z -= (Y(z)-y)/Y.deriv()(z)
        assert np.max(abs(Y(z)-y)) < 2e-14
        yy = [Y.deriv(j)(z)/(length**j*factorial(j)) for j in range(7)]
        vv = [V.deriv(j)(z)/(length**j*factorial(j)) for j in range(6)]
        # Taylor in S. At fixed Y, subtract (6Y'+4SY'')' V/Y'.
        q, A = [], []
        for j in range(4):
            q.append((vv[j]-sum((l+1)*yy[l+1]*q[j-l]
                                  for l in range(1,j+1)))/yy[1])
            direct = (6+4*j)*(j+1)*vv[j+1]+4*S(z)*(j+2)*(j+1)*vv[j+2]
            indirect = sum(((10+4*l)*(l+2)*(l+1)*yy[l+2]
                      +4*S(z)*(l+3)*(l+2)*(l+1)*yy[l+3])*q[j-l]
                      for l in range(j+1))
            A.append(direct-indirect)
        dy, ddy, d3 = yy[1], 2*yy[2], 6*yy[3]
        dA3 = 6*A[3]/dy**3-6*A[2]*ddy/dy**4+A[1]*(3*ddy**2/dy**5-d3/dy**4)
        values[idx] += 2*width[idx]*np.sum(wg*dA3, axis=1)
    return values/(4*pi*np.sqrt(8)*pi**2*N*R)


def sample(N, first):
    radii = first*2.**(-np.arange(N))
    E = np.concatenate([r**2*np.linspace(.036,.162,57) for r in radii])
    grad = np.zeros_like(E)
    for i, r in enumerate(radii):
        for t, weight in zip(theta, weights):
            grad += weight*part(r,i,N,t,E)
    return np.max(np.abs(np.sqrt(2*E)*grad)), np.max(np.abs(grad))


peak = []
for N in (1, 2, 4, 8, 16):
    g, dg = sample(N,.5)
    bad, _ = sample(1,.5*2**(1-N))
    peak.append(g)
    print(f"N={N:2d}  max velocity grad={g:.6e}  scaled={N*g:.6e}"
          f"  max energy grad={dg:.5e}  single-step control={bad:.5e}")
assert peak[-1] < peak[0]/7 and bad > peak[0]/2

"""Cancel two transposed orbit averages simultaneously. The two
multipliers are the true radial time averages of 1 and r^2. Use
three sampled upper turns, a discrete test of the moment mechanism.
"""
import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre


def gauss(count, lo=0., hi=1.):
    x, w = roots_legendre(count)
    return lo+(hi-lo)*(x+1)/2, w*((hi-lo)/2)


def star(k):
    # Gauge U(0)=0, cutoff one. 4 pi rho = (1-U)^(k+3/2).
    r0, n = 1.e-6, k+1.5
    def surface(r, y):
        return y[0]-1
    surface.terminal = True
    sol = solve_ivp(lambda r, y: (y[1], max(0., 1-y[0])**n-2*y[1]/r),
                    (r0, 70.), (r0*r0/6, r0/3), method='DOP853',
                    dense_output=True, rtol=4.e-14, atol=1.e-16,
                    events=surface, max_step=.04)
    assert sol.status == 1
    R = sol.t[-1]
    r = np.linspace(0., R, 36001)
    U = CubicSpline(r, np.r_[0., sol.sol(r[1:])[0]], bc_type=((1, 0.), (1, sol.y[1,-1])))
    return U, R




U, R = star(1.5)
alpha, beta = .53, 1.22
d = np.array([1.57, 1.92, 2.39])[None, :]
a = np.linspace(alpha, beta, 1001)[:,None]
J = 2*(U(d)-U(a))/(a**-2-d**-2)
E = U(a)+.5*J/a**2
assert E.max()<1.
q0 = 0.
q2 = 0.
for theta,w in zip(*gauss(72,0.,pi)):
    r = a+(d-a)*(1-np.cos(theta))/2
    dt = w*(d-a)*np.sin(theta)/np.sqrt(2*(E-U(r))-J/r**2)
    q0 = q0+dt
    q2 = q2+dt*r*r
avg = CubicSpline(a[:,0], q2/q0, axis=0)
assert np.min(np.diff(q2/q0,axis=1))>.3
r = np.linspace(.7, 1.1, 15)[:,None,None]
t, wt = gauss(280)
u = t[None,:,None]*np.sqrt(r-alpha)
a = r-u**2
y = avg(a[...,0])
J = 2*(U(d)-U(a))/(a**-2-d**-2)
slope = J/a**3-U(a,1)
v2 = 2*(U(a)-U(r))+J*(a**-2-r**-2)
H = np.sqrt(2*slope*u*u/v2)
c = (U(a,2)+3*J/a**4)/(4*slope)
# Interpolate the smooth divided kernel at very close coincidences.
H = np.where(u<1.e-3, 1+c*u**2, H)
window = np.maximum(0.,1-((2*a-alpha-beta)/(beta-alpha))**2)**14
# Coefficients include m k_- at the three upper quadrature nodes.
A = np.roll(y,1,axis=2)-np.roll(y,-1,axis=2)
assert np.max(abs((A*y).sum(axis=2)))<2.e-14
kernel = 2*wt[None,:,None]*np.sqrt(r-alpha)*window*H
for multiplier in [np.ones_like(y), y]:
    errs=[]
    for N in [88,176,352]:
        base = kernel*multiplier*np.exp(-1j*N*u*u)
        def norm(B):
            return np.linalg.norm((base*B).sum(axis=(1,2)))
        errors = np.array([norm(1.), norm(A), norm(A*(1+.5j*c/N)), norm(A*(1-.5j*c/N))])
        print(f"N={N:3d} raw, two moments, next correction, wrong sign",*(f"{v:.4e}" for v in errors))
        errs.append(errors)
    powers=np.log2(errs[-2]/errs[-1])
    print(" powers",*(f"{v:.3f}" for v in powers))
    assert np.max(abs(powers-[.5,1.5,2.5,1.5]))<.13
    assert errs[-1][2]<.06*errs[-1][1] and errs[-1][3]>1.7*errs[-1][1]
print("PASS two distinct stellar orbit averages and first adjoint correction")

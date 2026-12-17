"""Oscillatory endpoint response on the k=3/2 star.

This isolates the principal, unscreened degree-two Green term. The
test action amplitude cancels the Jacobian and normalizes the leading
moment of the adjoint average. The omitted terms are handled in the
proof. No use is made of stellar eigenvectors in this check.
"""
import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp, cumulative_simpson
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
a0, d0, half = .875, 2.025, .375
J0 = 2*(U(d0)-U(a0))/(1/a0**2-1/d0**2)
E0 = U(a0)+J0/(2*a0**2)
assert E0 < 1
theta, wt = gauss(550, 0., pi)
robs = a0+(d0-a0)*(1-np.cos(theta))/2
dt = (d0-a0)*np.sin(theta)*wt/np.sqrt(2*(E0-U(robs))-J0/robs**2)
T = sum(dt)
Ns = np.array([80., 160., 320.])


def endcase(sign):
    center, other = (a0, d0) if sign == 1 else (d0, a0)
    radial = np.linspace(.5, 1.5, 2601) if sign == 1 else np.linspace(1.4, 2.4, 2601)
    r = radial[:, None]
    # t = target turning point, |r-t| = h^2. On this interval
    # the other turn u is uniformly separated. The other part of
    # the radial source is nonstationary in t and discarded here.
    nodes, w = gauss(232)
    base = center-sign*half
    H = np.sqrt(np.maximum(0., sign*(r-base)))
    h = H*nodes
    t = r-sign*h*h
    psi = np.maximum(0., 1-((t-center)/half)**2)**12
    uu, weights = gauss(9, other-.24, other+.24)
    weights *= np.maximum(0., 1-((uu-other)/.24)**2)**6
    weights /= weights.sum()
    kernel = np.zeros_like(t)
    Ut = U(t)
    for u, c in zip(uu, weights):
        J = 2*(U(u)-Ut)/(t**-2-u**-2)
        slope = sign*(J/t**3-U(t, 1))
        assert slope.min() > 0. and (Ut+J/(2*t*t)).max() < 1.
        speed2 = 2*(Ut-U(r))+J*(t**-2-r**-2)
        ratio = np.divide(2*h*h*slope, speed2, out=np.ones_like(t), where=h > 2.e-5)
        kernel += c*np.sqrt(ratio)
    mu = 2*H*w*psi*kernel
    # Integrate real and imaginary parts separately.
    def cumulative(x, arr):
        def integ(a):
            return cumulative_simpson(a, x=x, initial=0.)
        return integ(arr.real)+1j*integ(arr.imag)
    slope0 = sign*(J0/center**3-U(center, 1))
    endpoint = 2/(T*np.sqrt(2*slope0))
    pred = pi*.25*endpoint/center**2
    err = []
    for N in Ns:
        src = (mu*np.exp(1j*N*(t-center))).sum(axis=1)
        symbol = CubicSpline(radial, src)(center)*np.sqrt(N/pi)*np.exp(sign*1j*pi/4)
        # r_<^2/(20 r_>^3) applied to the transposed source.
        low = cumulative(radial, src*radial**2)
        high = cumulative(radial, src*radial**-3)
        value = (low/radial**3+radial**2*(high[-1]-high))/20
        f = CubicSpline(radial, value)(robs)
        f[robs < radial[0]] = robs[robs < radial[0]]**2*high[-1]/20
        f[robs > radial[-1]] = low[-1]/(20*robs[robs > radial[-1]]**3)
        target = N**3*(dt@f/T)/pred
        err.append(abs(target-1))
        print(f"  N={N:3.0f} source/leading={symbol:.6f} response/leading={target:.6f}")
    assert err[2] < .03 and err[2] < .2*err[0] and abs(symbol-1) < .03
    assert abs(symbol*np.exp(-sign*1j*pi/2)-1) > 1.
    assert abs(target/4-1) > .65  # drop p_2^2
    assert abs(target*2-1) > .8   # double the period weight


print(f"k=1.5 R={R:.7f} observation E={E0:.7f} j={np.sqrt(J0):.7f}")
for sign in [1, -1]:
    print("lower turn" if sign == 1 else "upper turn")
    endcase(sign)
print("PASS both endpoint phases, cubic scaling, Green and period controls")

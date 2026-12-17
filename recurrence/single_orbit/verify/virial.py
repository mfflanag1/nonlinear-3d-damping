"""Graph evolution versus the integrated action identity in folds.
A forced one-dimensional Hamiltonian is used to stress a compressed graph.
No claim of self-consistency for this diagnostic.
"""
import numpy as np
from scipy.special import roots_legendre


def test(n, k):
    angles = 2*np.pi*np.arange(48)[None, :]/48
    j = np.linspace(.3, 1.1, n)[:, None]
    h = j[1, 0]-j[0, 0]
    shift = int((n-1)/20)
    grid = np.fft.fftfreq(48)*48
    def dtheta(q):
        return np.fft.ifft(1j*grid*np.fft.fft(q, axis=1), axis=1).real
    def primitive(q):
        arr = np.fft.fft(q, axis=1)
        arr[:, 0] = 0
        arr[:, 1:] /= 1j*grid[1:]
        return np.fft.ifft(arr, axis=1).real
    def diff(q):
        return (np.roll(q, 2, 0)-8*np.roll(q, 1, 0)
                +8*np.roll(q, -1, 0)-np.roll(q, -2, 0))/(12*h)
    def forward(q):
        return (np.roll(q, -shift, 0)-q)/(shift*h)
    def H(i):
        return -.5/(.58+i)**2
    def W(i):
        return .024*(i**2*np.sin(angles)+.6*np.exp(-i)*np.cos(2*angles))
    def f(q):
        return H(j+q)-H(j)+W(j+q)
    def f_j(q):
        i = j+q
        return ((.58+i)**-3-(.58+j)**-3
                +.024*(2*i*np.sin(angles)-.6*np.exp(-i)*np.cos(2*angles)))
    def step(q, dt):
        rhs = lambda b: -dtheta(f(b))
        a = rhs(q)
        b = rhs(q+.5*dt*a)
        c = rhs(q+.5*dt*b)
        d = rhs(q+dt*c)
        return q+dt*(a+2*b+2*c+d)/6
    y = (j-.69)/.30
    base = np.maximum(0., 1-y*y)
    weight = base**6
    wp = -12*y*base**5/.30
    # The last sample nearly loses order, but remains a family of graphs.
    q = .965/k*np.sin(angles+k*j)+.032*np.sin(angles+.4)
    jac = 1+.965*np.cos(angles+k*j)
    assert np.min(jac) < .0352 and np.min(jac) > .0349
    def pair(q):
        a = weight*primitive(q)
        return np.array([np.mean(a*diff(q)), np.mean(a*forward(q))])
    dt = 3.e-5
    observed = (pair(step(q, dt))-pair(step(q, -dt)))/(2*dt)
    Z = np.zeros_like(q)
    Zj = Z.copy()
    x, w = roots_legendre(12)
    for xx, ww in zip(x, w):
        a = q*(1+xx)/2
        Z += .5*ww*q*f(a)
        Zj += .5*ww*q*f_j(a)
    lead = 2*np.mean(weight*Zj)
    exact = np.array([lead+np.mean(wp*(2*Z-q*f(q))),
                      np.mean(weight*(q*forward(f(q))-f(q)*forward(q)))])
    err = np.max(abs(observed-exact))/max(abs(exact))
    bad = abs(lead-observed[0])/abs(observed[0])
    return err, bad, np.sign(observed[0]-observed[1])


for slope in (6., 13., 27.):
    coarse, _, _ = test(501, slope)
    fine, wrong, sign = test(2001, slope)
    print(f"phase slope={slope:.0f} error {coarse:.2e} -> {fine:.2e}"
          f" missing cutoff derivative={wrong:.3e} virial-gap sign={sign:+.0f}")
    assert fine < 7.e-7 and wrong > .0001

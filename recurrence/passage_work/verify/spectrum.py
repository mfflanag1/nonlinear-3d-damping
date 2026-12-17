"""Spacetime test for the joint angular and energy measurement.
At each N inject a high angular mode of full strength into the energy chart.
Check the exact temporal Plancherel factor by a separate Fourier quadrature.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import trapezoid
from orbits import Orbit

def experiment(k):
    model = Orbit(k)
    mid = model.u0+.48
    grid = np.linspace(mid-.17,mid+.17,513)
    omega = CubicSpline(grid,[model.freq(e,1.e-6) for e in grid])
    Ei = np.linspace(grid[0],grid[-1],12288,endpoint=False)
    a = np.maximum(1.-((Ei-mid)/.135)**2,0.)**4
    x = omega(Ei)
    derivative = -omega(Ei,1)
    assert np.min(derivative)>.15
    norm = np.mean(a*a)*(grid[-1]-grid[0])
    xi = 229.
    w = np.exp(-1j*xi*(Ei-mid))*a*(Ei[1]-Ei[0])/np.sqrt(2*np.pi)
    j = 19
    t = np.linspace(-48,48,1201)
    value = np.concatenate([np.exp(-1j*j*y[:,None]*x[None,:])@w
                           for y in np.array_split(t,15)])
    measured = trapezoid(abs(value)**2,t)
    predicted = np.mean(a*a/derivative)*(grid[-1]-grid[0])/j
    dropped = norm/j
    print(f"k={k:.2f} Plancherel ratio={measured/predicted:.7f}",
          f"omitted twist ratio={measured/dropped:.5f}")
    assert abs(measured/predicted-1)<1.e-5 and abs(measured/dropped-1)>.025

    # Resolve the energy Fourier cutoff directly with FFTs. At large delays,
    # stop integration well before the first alias, with a tail control.
    eta = 2*np.pi*np.fft.fftfreq(len(Ei),Ei[1]-Ei[0])
    def fraction(m):
        N = m*m
        select = abs(eta)<=N
        f = np.zeros(181)
        time = np.linspace(0.,min(N,6*m),len(f))
        for i,t0 in enumerate(time):
            out = np.fft.fft(a*np.exp(-1j*m*x*t0))
            f[i] = np.sum(abs(out[select])**2)/np.sum(abs(out)**2)
        assert abs(f[0]-1)<.001 and f[-1]<.00001
        return trapezoid(f,time)/N, f[0]
    ratios = []
    for m in (16,32,64):
        part,flat = fraction(m)
        ratios.append(part*m)
        print(f"  N={m*m:4d} j={m:2d} window fraction={part:.5f}",
              f"sqrt(N) rescaled={part*m:.4f} flat={flat:.5f}")
        assert flat>m*part/2.
    assert max(ratios)/min(ratios)<1.04
    assert flat>24*part
for k in (1.1,2.85):
    experiment(k)
print("PASS angular and energy window, twist normalization and flat-frequency control")

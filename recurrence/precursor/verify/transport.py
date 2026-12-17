"""Two tests for the separate kinetic model. No gravitational interpretation."""
import numpy as np
from scipy.special import jn_zeros
pi = np.pi

def observe(force, nt, nx, nv):
    # n=2, d=2. Start in the measured half of the wedge at a=-2.
    # Integrate real pendulum trajectories and reconstruct density harmonics.
    x = np.tile(2*pi*(np.arange(nx)+.36)/nx, nv)
    v = np.repeat(np.linspace(-42., 42., nv), nx)
    w = np.exp(-.5*(v/6)**2-1j*(2*x+1.24*v))
    w /= np.sum(abs(w))
    dt = 1/nt
    out = np.zeros((nt+1, 2, 10))
    for i in range(nt+1):
        a = np.exp(1j*x)
        b = a.copy()
        for k in range(10):
            out[i, 0, k] = abs(np.sum(w*b))**2*(k+1)
            out[i, 1, k] = abs(np.sum(w*b.conj()))**2*(k+1)
            b *= a
        if i < nt:
            v += .5*dt*force*np.cos(x)
            x += dt*v
            v += .5*dt*force*np.cos(x)
    val = np.trapezoid(out, dx=dt, axis=0)/(np.sqrt(pi)/6)
    norms = np.sqrt([val.sum(), val[0, 1]])
    print(f"grid={nt}x{nx}x{nv} A={force:.2f} observed={norms[0]:.7f}"
          f" target-only={norms[1]:.7f}")
    return norms

zero = observe(0., 80, 32, 321)
weak = observe(.19, 100, 40, 401)
strong = observe(7., 100, 40, 401)
fine = observe(7., 200, 64, 641)
assert abs(zero[0]-1) < 1.e-6
assert weak[0] > 1-2*.19 and weak[0] > .94
assert max(abs(fine-strong)) < .005
assert fine[0] > fine[1]+.1

# A free positive angular mode enters from y>0, yet all negative-mode
# readings are zero. This is the positive crossing term of the trace.
t = np.linspace(0., 1., 1001)
x = np.linspace(0, 2*pi, 48, endpoint=False)
pos = np.exp(1j*x)[None,:]*np.exp(-80*(t[:,None]-.4)**2)
test = np.mean(pos*np.exp(-1j*x), axis=1)
wrong = np.mean(pos*np.exp(1j*x), axis=1)
assert max(abs(test)) > .99 and max(abs(wrong)) < 1.e-12
print(f"free crossing right sign={max(abs(test)):.6f} wrong sign below 1e-12")

# One instantaneous velocity shear at y=-1 and n=2, s=3/2.
# Prepare the angular spectrum from the strict negative part of the kick.
# After multiplication the strict negative side must vanish. With a
# bare boundary mode the Bessel zero kills it and emits earlier signals.
for size in (256, 1024):
    x = 2*pi*np.arange(size)/size
    amp = jn_zeros(0, 1)[0]
    bias = .37
    phase = np.exp(1j*(bias+amp*np.cos(x)))
    inp = np.exp(-1j*(amp/2)*np.exp(-1j*x))
    full = np.fft.fft(inp*phase)/size
    before = np.fft.fft(inp)/size
    bare = np.fft.fft(phase)/size
    leak = np.linalg.norm(full[size//2:])
    ctrl = np.linalg.norm(bare[size//2:])
    print(f"impulse grid={size} retained={abs(full[0]):.8f} leakage <1e-12"
          f" bare={abs(bare[0]):.8f} bare leakage={ctrl:.7f}")
    assert abs(before[0]-1) < 1.e-12 and np.linalg.norm(before[1:size//2]) < 1.e-12
    assert abs(full[0]-np.exp(1j*bias)) < 1.e-12 and leak < 1.e-12
    assert abs(bare[0]) < 1.e-12 and ctrl > .6
print("PASS continuous crossings and the Fourier atom with a Bessel-zero control")

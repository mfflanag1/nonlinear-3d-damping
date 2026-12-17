"""Count events at an exactly resonant comb by overlap of phase arcs."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from orbits import Orbit

def count(k,m):
    d = 1/(10.*m)
    ell = .83*d*d
    core = Orbit(k,2.1*d)
    E0 = core.u0+.46
    energy = np.linspace(E0-.16,E0+.16,385)
    x = np.array([core.freq(e,ell) for e in energy])
    derivative = np.diff(x)/np.diff(energy)
    assert derivative.max()<-.1
    X = PchipInterpolator(energy,x)
    X0 = X(E0)
    period = 2*np.pi/X0
    # At t_i=i*period, the E=E0 orbit repeats exactly.
    # Compute theta measure first, then integrate over a uniform energy law.
    width = 3*d
    def moment(n,flat):
        y = np.linspace(energy[0],energy[-1],n+1)
        z = X((y[:-1]+y[1:])/2) if not flat else X0
        total = 2*width*m
        for i in range(1,m):
            angle = abs((z*period*i+np.pi)%(2*np.pi)-np.pi)
            overlap = np.maximum(0.,2*width-angle)
            total += 2*(m-i)*np.mean(overlap)
        return total/(2*width*m)
    q1,q2 = moment(72000,False),moment(144000,False)
    control = moment(8,True)
    print(f"k={k:.2f} hits={m:2d} min twist={-derivative.max():.5f}",
          f"second/first={q2:.5f} refinement={abs(q1-q2):.6f} flat={control:.2f}")
    assert abs(q1-q2)<.005 and 1.01<q2<2.8
    assert abs(control-m)<.00001

for k in (1.1,1.5,3.15):
    for m in (8, 32, 64):
        count(k,m)
print("PASS resonant sampling, energy refinement and zero-twist control")

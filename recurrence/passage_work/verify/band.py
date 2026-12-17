"""A singular-value diagnostic at fixed orbital frequency, with turns in the shell."""
import numpy as np
from orbits import Orbit

def test(k,d,perturbed):
    model = Orbit(k,2.3*d if perturbed else None)
    E = model.u0+.47
    x = model.freq(E,d*d)
    n,m = 176,900
    r = d*(.6+1.8*(np.arange(m)+.5)/m)
    ells = d*d*(.45+1.5*(np.arange(n)+.5)/n)
    e = np.array([model.fixed(x,q,E) for q in ells])
    phase = np.stack([model.phase(p,q,x,r) for p,q in zip(e,ells)])
    slopes = 2*np.diff(e)/np.diff(ells)-1/(1.9*d)**2
    assert np.max(slopes)*d*d<-.22
    # dr/r^2 is the square of the dual input weight, output in d ell/d^2.
    norm = x/np.pi*np.sqrt((1.5/n)*(r[1]-r[0]))/r
    js = (2**np.arange(0,8))/d
    rows,wrong = [],[]
    for j in js:
        kernel = np.sin(j*phase)*norm
        rows.append(np.sqrt(np.linalg.eigvalsh(kernel@kernel.T)[-1]*d))
        # Same quadrature but evaluate every output at one angular momentum.
        wrong.append(np.linalg.norm(kernel[n//2])*np.sqrt(n*d))
    rows,wrong = np.array(rows),np.array(wrong)
    ratio = np.sqrt(js[-1]/js[1])
    display = lambda seq: " ".join(f"{v:.4f}" for v in seq)
    print(f"k {k:.2f} d {d:.6f} core {int(perturbed)} frequency {x:.6f}")
    print("  sqrt(d) times norm",display(rows))
    print("  sqrt(jd) growth factor from jd=2",
          f"{ratio*rows[-1]/rows[1]:.4f} control {ratio*wrong[-1]/wrong[1]:.4f}")
    assert .35 < ratio*rows[-1]/rows[1] < 2.5
    assert ratio*wrong[-1]/wrong[1]>4.
    return rows

for k in (1.1, 2.8):
    large = test(k,1/32,False)
    small = test(k,1/128,True)
    assert abs(small/large-1).max()<.16
print("PASS fixed-frequency singular values and collapsed-output control")

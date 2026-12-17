"""Overlap of angular bins at common times, including resonant clocks."""
import numpy as np
from orbits import Orbit

def bins(x, schedule, nb, active):
    arrival=(-x[:,None]*schedule[None,:]/(2*np.pi))%1
    centers=(arrival*nb+.5).astype(int)%nb
    code=centers+nb*np.arange(x.size)[:,None]
    def count(mask):
        return np.bincount(code[mask],minlength=nb*x.size)
    all_hits=count(active)
    second=np.mean(all_hits**2)/np.mean(all_hits)**2
    # Keep the same cut in phase space on either side of each time.
    overlap=0.
    for anchor in np.linspace(.27,.73,9):
        first=count(active & (schedule[None,:]<(anchor-.05)*schedule[-1]))
        last=count(active & (schedule[None,:]>(anchor+.05)*schedule[-1]))
        overlap+=np.mean((first>=2)&(last>=2))/9
    return second,overlap

def test(k,n):
    star=Orbit(k)
    d=1./(100*n)
    ell=d*d*.83
    x0=star.freq(star.u0+.46,ell)
    ends=[star.freq(star.u0+t,ell) for t in (.68,.25)]
    schedule=2*np.pi/x0*np.arange(n)
    assert np.diff(schedule).min()>1
    nb=n//16
    # A sample of the cell centers, skipping cells across the stellar chart.
    cell=2*np.pi/nb*d
    assert schedule[-1]*cell<2*np.pi/nb
    population=int(np.ptp(ends)/cell)
    rng=np.random.default_rng(489)
    x=ends[0]+rng.choice(population,512,replace=False)*cell
    rows=np.arange(x.size)[:,None]
    active=((rows*13+np.arange(n)[None,:]*17)%29>5)
    second,both=bins(x,schedule,nb,active)
    thin,thinboth=bins(x,schedule,8*n,active)
    flat,flatboth=bins(0*x+x0,schedule,nb,active)
    print(f"k={k:.2f} events={n} second moment {second:.4f} both {both:.4f}",
          f"thin {thin:.2f}/{thinboth:.5f} flat {flat:.1f}/{flatboth:.4f}")
    assert second<2. and both>.57
    assert flat>25. and flatboth<.05
    assert thin>5. and thinboth<.03
for k in (1.25,2.74):
    for n in (512,1024): test(k,n)
print("PASS common-bin overlap, unresolved angular scale and suppressed twist controls")

"""Parallel-character test in a continuous column. Solve the weighted
transport equation at height 1/4 and compare its norm and a moving tube
against force profiles with a small or large on-level value."""
import numpy as np
from numpy.polynomial.legendre import leggauss
u,w=leggauss(52)
def run(c,d,small):
    center=.83
    x=c*center
    eps=d**(1/3)
    g=d*2.**np.arange(34)
    g=g[g<.3]
    knots=np.r_[-.3,-g[::-1],0,g,.3]
    widths=.5*np.diff(knots)[:,None]
    t=knots[:-1,None]+widths*(1+u)
    v=center+t
    wt=widths*w
    p=(1.5-v)**.2
    J=.7+v*v
    F=(eps if small else 1.)+t*np.exp(v)
    den=.25+1j*(c*t)/d
    h=-1j*d*p*c*v*F/den
    profile=15/16*np.maximum(1-(t/d)**2,0)**2/d
    def reconstruct(freq):
        return np.sum(wt*J*h*(.25+1j*(c*t+(x-freq))/d)*profile/(-1j*d*p*c*v*J))
    tr=reconstruct(x)
    assert abs(tr-(eps if small else 1))<4*d*d+2.e-14
    assert abs(reconstruct(-x))>25*abs(tr)
    return np.sqrt(np.sum(wt*J*abs(h)**2))/d**1.5
for c in [-2.5,-1.,.5,2.]:
    delta=np.array([1.e-5,1.e-7,1.e-9])
    good=np.array([run(c,d,True) for d in delta])
    bad=np.array([run(c,d,False) for d in delta])
    slope=lambda arr:np.log(arr[-1]/arr[-2])/np.log(.01)
    print("ratio %+.1f trace powers %.5f vs %.5f"%(c,slope(good),slope(bad)))
    assert abs(slope(good)-1/3)<.005 and abs(slope(bad))<.001
print("PASS signed moving tubes, vanishing trace versus order-one trace")

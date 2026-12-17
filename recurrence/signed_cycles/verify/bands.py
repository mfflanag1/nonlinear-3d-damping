"""Low harmonics on normalized squared angular momentum slices at fixed frequency.
A physical shell shrinks to the origin, including inner turns.
"""
import numpy as np
from orbits import Orbit
from scipy.special import roots_legendre
def check(k,d,n):
    star=Orbit(k)
    center=star.u0+.47
    x=star.freq(center,d*d)
    t,wt=roots_legendre(36)
    z=1.4+1.2*t
    u,w=roots_legendre(n)
    # Smoothly zoom to the inner turn for each slice by a common log radius grid.
    lo=.27*d
    hi=.21
    span=np.log(hi/lo)
    r=lo*np.exp(span*(u+1)/2)
    dr=span*r*w/2
    data=[]; visible=[]
    for zz in z:
        ell=d*d*zz
        e=star.fixed(x,ell,center)
        a,c=star.turns(e,ell)
        data.append(star.phase(e,ell,x,r))
        visible.append((r>a*(1+1.e-6)).astype(float))
    data=np.array(data)
    base=np.sqrt(1.2*wt[:,None]*dr[None,:])/r
    def norm(mat):
        return np.sqrt(np.linalg.eigvalsh(mat@mat.T)[-1])
    lead=np.array([norm(base*np.sin(j*data))/np.sqrt(j) for j in (1,4,16)])
    false=norm(base*np.asarray(visible)*np.cos(data))
    return lead,false
for k in [1.5,3.25]:
    results=[]
    for d in [.02,.01,.005,.0025]:
        true,bad=check(k,d,384)
        coarse,_=check(k,d,180)
        err=max(abs(coarse/true-1))
        print("k %.2f d %.5f sine/sqrt(j)"%(k,d),np.round(true,5),
              "cosine %.4f mesh %.2g"%(bad,err))
        assert err<.005
        results.append([*true,bad])
    ratio=np.array(results[-1])/results[0]
    assert max(ratio[:3])<1.45 and ratio[3]>2.5
print("PASS low-mode angular cancellation, shrinking inner turns and dropped sign control")

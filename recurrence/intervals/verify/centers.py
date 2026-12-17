"""Density-gradient centroids measured without using the source centers.

Quadrature uses spherical grids centered at the fixed barycenter.
A single centroid of the unpartitioned signal does not resolve the
separate relative offsets.
"""
import numpy as np
from scipy.special import roots_legendre

radii=np.array([.5,.82,1.18])
width=np.array([.19,.105,.098])
windows=np.array([0.,.68,1.,1.36])
C=np.array([[.01,.014,-.022],[-.012,.021,-.012],[-.02,.008,.011]])


def observe(x):
    v=np.zeros_like(x)
    for r,b,c in zip(radii,width,C):
        y=x-c
        length=np.linalg.norm(y,axis=1)
        # derivative of a finite-order smooth step with a zero in the middle
        a=(length-r)/b
        F=(1.-np.minimum(a*a,1.))**10*(a+.25)
        v+=y*(F/length)[:,None]
    return (v*v).sum(axis=1)


def centroid(a,b):
    t,w=roots_legendre(100)
    r=.5*((b-a)*t+b+a)
    rw=.5*(b-a)*w*r**2
    z,h=roots_legendre(18)
    phi=2*np.pi*np.arange(35)/35
    unit=np.stack(np.broadcast_arrays(
        np.sqrt(1.-z[:,None]**2)*np.cos(phi),
        np.sqrt(1.-z[:,None]**2)*np.sin(phi),z[:,None]),axis=-1)
    x=r[:,None,None,None]*unit
    prob=rw[:,None,None]*h[None,:,None]*np.ones((1,1,len(phi)))
    value=observe(x.reshape(-1,3))*prob.ravel()
    return (value@x.reshape(-1,3)),value.sum()


def main():
    moments,total=zip(*(centroid(a,b) for a,b in zip(windows,windows[1:])))
    centers=np.array(moments)/np.array(total)[:,None]
    error=np.max(np.linalg.norm(centers-C,axis=1))
    single=sum(moments)/sum(total)
    miss=np.min(np.linalg.norm(C-single,axis=1))
    print(f"3 recovered centers, maximum error {error:.3e}, "
          f"global centroid minimum distance {miss:.3e}")
    assert error<1.e-7 and miss>.003
    print("PASS shellwise detection in the barycentric frame")


if __name__=="__main__":
    main()

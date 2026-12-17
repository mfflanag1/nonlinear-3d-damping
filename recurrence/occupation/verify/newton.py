"""Direct angular integration near a shell, including radial and angular force."""
import numpy as np
from scipy.special import roots_legendre,eval_legendre


def measure(j,d):
    # At x=north pole, shell mass densities P_j(mu) and
    # sqrt(1-mu^2) P'_j(mu) cos(phi), respectively.
    # Resolve the near singularity on a geometric mesh in 1-mu.
    q=1.-d
    edges=np.r_[0.,np.geomspace(d*d,2.,42)]
    t,w=roots_legendre(24)
    u=(edges[:-1,None]+.5*(t+1)*np.diff(edges)[:,None]).ravel()
    weights=(np.diff(edges)[:,None]*w*.5).ravel()
    mu=1.-u
    den=(d*d+2*q*u)**1.5
    p=eval_legendre(j,mu)
    p1=j*(eval_legendre(j-1,mu)-mu*p)
    radial=-2*np.pi*np.sum(weights*(d+q*u)*p/den)
    tang=np.pi*q*np.sum(weights*p1/den)
    # amplitude at the pole of the transverse density gradient
    tang/=j*(j+1)/2.
    true=4*np.pi*q**j/(2*j+1)
    err=max(abs(radial+(j+1)*true),abs(tang-true)*np.sqrt(j*(j+1)))
    bad=abs(radial+(j+1)*true*(2*j+1))
    return err,bad


if __name__=="__main__":
    for d in [.05,.003,.0002,.00001]:
        r=np.array([measure(l,d) for l in [1,2,5,10,20,36]])
        print(f"gap {d:.5f} RMS-multiplier error {max(r[:,0]):.2e}, "
              f"omit harmonic denominator {max(r[:,1]):.3f}")
        assert max(r[:,0])<1.e-6 and max(r[:,1])>40.
    print("PASS direct gravitational quadrature at close shell radii")

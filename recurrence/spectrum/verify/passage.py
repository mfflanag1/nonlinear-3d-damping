"""The two small-b gains used for the force-only cost."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from orbits import Star,pi


def line(star,E,b,z):
    a=np.sqrt(2*E)
    H,B,*_=star.periods(E,0.)
    rate0=B/H
    r=z*b
    for _ in range(6):
        v=np.sqrt(a*a-2*star.W(r))
        j=r*v
        h,g,*_=star.periods(E,j)
        rate=g/h
        r=z*b*(a/v)*(rate0/rate)
    # physical flight, with neither angular nor energy-frequency linearization
    def rhs(t,y):
        x,z0,u,d=y
        R=np.hypot(x,z0)
        K=star.phi(R,1)/R
        return u,d,-x*K,-z0*K
    sol=solve_ivp(rhs,(0.,2*b/a),[r,0.,0.,v],rtol=1.e-12,atol=2.e-15,
                  method="DOP853",dense_output=True)
    t,w=roots_legendre(96)
    s=t+1
    points=sol.sol(b*s/a)
    co=(points[0]+1j*points[1])*np.exp(-1j*rate*j*b*s/a)/b
    def test(q):
        return np.real(q**2)*np.maximum(1.-abs(q)**2/2.25,0.)**6
    return abs(w@(test(co)-test(z+1j*s))),abs(v/a-1)


def primitive(N):
    # Period 2pi. Direct Fourier series of the primitive on one cell.
    j=np.arange(1,N)
    c=np.maximum(1-((j/N-.5)/.3)**2,0.)**6
    c/=sum(c)
    grid=2**16
    def norm(d):
        return np.mean(np.abs(np.fft.fft(d/j,grid)))
    baseline=norm(c)
    # Averaging just one late visit loses the cancellation over indices.
    wrong=1./(N//2)
    return N*N*baseline,wrong/baseline


if __name__=="__main__":
    for k in [1.12,2.85]:
        star=Star(k)
        for E in [.038,.65]:
            vals=[line(star,E,.5**n*np.sqrt(2*E),.45) for n in [3,4,5,6]]
            a,c=np.array(vals).T
            print(f"k {k}, E {E}, line errors {np.round(a,9)}, speed losses {np.round(c,9)}")
            assert np.all((a[:-1]/a[1:]>3.7)&(a[:-1]/a[1:]<4.3)) and min(c)>0.
    v=[]
    for n in [8,16,64,256,1024]:
        q,r=primitive(n)
        print(f"N {n}, N^2 mean |primitive| {q:.6f}, one late index ratio {r:.3f}")
        v.append(q)
    assert r>50 and max(v)<1.05*min(v)
    print("PASS straight passage and inverse-square primitive gain with a single-index control")

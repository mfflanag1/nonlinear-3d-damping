"""Resolve narrow bands in the original angular momentum variable.
This tests the phase overlap on one energy shell, not the VP approximation.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from orbits import Star,pi


def test(k,b):
    s=Star(k)
    E=.22
    H,B,*_=s.periods(E,0.)
    beta0=B/H
    # A nonasymptotic b resolves the shift from the actual precession.
    print(f'b {b}')
    P=2*pi*55
    N=4
    S=N*P
    x=np.linspace(.33,3.25,181)
    q=np.array([s.periods(E,b*J,60)[:2] for J in x])
    period=CubicSpline(x,q[:,0])
    rate=CubicSpline(x,q[:,1]/q[:,0])
    y=(x[:-1]+x[1:])/2
    qq=np.array([s.periods(E,b*J,84)[:2] for J in y])
    assert max(abs(qq[:,1]/qq[:,0]-rate(y)))<1.e-7
    print(f"k {k}, radial rate {beta0:.6f}")
    h=2*pi/P
    centers=h*np.arange(46,65)
    Bstar=np.maximum(1.-((centers-1.)/.17)**2,0.)**4
    g,t=roots_legendre(98)
    costs=[]
    for A in [4.,16.,64.]:
        width=1/(P*A)
        samples=[]
        for p in (2,4):
            # Find each orbital center using the actual apsidal advance.
            J0=centers/(p*beta0)
            for _ in range(6):
                J0=centers/(p*rate(J0))
            half=1.08*width/(p*beta0)
            J=J0[:,None]+half*g
            assert J.min()>x[0] and J.max()<x[-1]
            u=p*rate(J)*J
            arg=(u-centers[:,None])/width
            assert arg.min(axis=1).max()<-1 and arg.max(axis=1).min()>1
            G=h*Bstar[:,None]*np.maximum(1-arg**2,0.)**6/width
            # Conditional orientation factor for Y_4. Only ratios matter.
            C={2:5/32,4:35/128}[p]
            weight=half*t*period(J)*G**2*p**2/(C*J)
            samples.append((weight.ravel(),u.ravel(),(p*beta0*J).ravel()))
        W,U,F=map(np.concatenate,zip(*samples))
        size=np.sqrt(W.sum())
        error=np.sqrt([sum(W*abs(np.expm1(1j*U*j*P))**2) for j in range(1,N+1)])
        quiet=(W@np.cos(U*P/2))/size**2
        ratio=np.sqrt(2*(1-quiet))
        wrong=np.sqrt(np.sum(W*abs(np.expm1(1j*F*S))**2))/size
        if A==64.:
            assert wrong>7*error.max()/size
        costs.append((size/np.sqrt(A),error.max()*np.sqrt(A)/N))
        print(f"A {A:2.0f}, phase {size:.5f}, return {error.max():.5f}, "
              f"return fraction {error.max()/size:.6f}, quiet {ratio:.6f}, radial-rate control {wrong:.5f}")
        assert abs(quiet)<.01 and (b<.025 or wrong>.1) and error.max()/size < .29*N/A
    spread=np.ptp(costs,axis=0)/np.mean(costs,axis=0)
    print("relative variation after scaling",np.round(spread,6))
    assert max(spread)<.02


if __name__=="__main__":
    for b in [.022,.029]:
        test(1.5,b)
        test(2.9,b)
    print("PASS phase return tradeoff and intermediate decorrelation in angular momentum coordinates")

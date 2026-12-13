"""Static normalization vs direct velocity volume, plus circular contact."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import beta
from stellar import Star

def spatial(star,k):
    # Direct spherical velocity integration. Test radial function r^2 exp(-r).
    u,w=leggauss(180)
    r=(u+1)*min(60,star.R)/2
    y=star.profile(r)[0]
    n0=4*np.pi*np.sqrt(2)*k*beta(1.5,k)*y**(k+.5)
    return 4*np.pi*np.dot(w,r**6*np.exp(-2*r)*n0)*min(60,star.R)/2

def phase(star,k,N=38):
    # Identity multiplier in the orbital form, including the mean.
    z,w=leggauss(N)
    t=(np.arange(80)+.5)*np.pi/80
    x=(1+z)/2
    ans=np.zeros(2)
    for e,we in zip(x,w/2):
        E=-e*e
        c,jc=star.circle(E)
        for u,wu in zip(x,w/2):
            j=u*jc
            ri,ro=star.turns(E,c,j*j)
            s=ri**2+(ro**2-ri**2)*np.sin(t/2)**2
            r=np.sqrt(s)
            Q=(star.F(E,r)-j*j)/((s-ri**2)*(ro**2-s))
            assert Q.min()>0
            time=np.pi*np.mean(s**2*np.exp(-2*r)/np.sqrt(Q))
            ans+=np.array([j,1])*we*wu*2*e*jc*k*(-E)**(k-1)*time
    return 8*np.pi**2*ans

def contact(star):
    c,jc=star.circle(-.235)
    def point(r):
        y,mass=star.profile(r)
        m=r**3*y**star.n/mass
        a=np.sqrt(mass/r**3)
        return np.array([a*np.sqrt(1+m),a])
    # Use finite differences of the two frequencies to get the tangent.
    vec=point(c*1.000001)-point(c*.999999)
    slope=vec[1]/vec[0]
    assert 1/3<slope<1
    def probe(h):
        d=point(c*(1+h))-point(c)
        ri,ro=star.turns(-.235,c,jc**2*(1-h*h))
        tau=1-(ri/ro)**2
        return np.array([slope*d[0]-d[1],1-np.sqrt(1-h*h),tau,d[0]])
    ratios=probe(.002)/probe(.001)
    assert abs(ratios[0]-4)<.04 and abs(ratios[3]-4)>1.5
    assert abs(ratios[1]/ratios[2]**2-1)<.01
    # Move inward off the circle at fixed energy and test the signed gap.
    normal=np.array([-slope,1.])
    peak=normal@point(c)
    def dist(E,q):
        J=star.circle(E)[1]*q
        T,D=star.orbit(E,J)
        return peak-normal@np.array([2*np.pi/T,D/T])
    assert peak>0
    assert min(dist(E,q) for E in (-.67,-.235,-.1,0.) for q in (.3,.97))>0
    inward=dist(-.235,.9998)/dist(-.235,.9999)
    assert abs(inward-2)<.01
    return ratios[0],ratios[3],ratios[1]/ratios[2]**2,inward

for k in (1.5,2.5,3.25):
    star=Star(k,1.e-6)
    rel,wrong=phase(star,k)/spatial(star,k)-1
    print('k %.2f static error %.3g no-j %.3g tangent %.5f untilted %.5f gap/tau^2 %.5f inward %.6f'%
          (k,rel,wrong,*contact(star)))
    assert abs(rel)<.0001 and abs(wrong)>.05
print('PASS static normalization, j control, tangent contact and quadratic action gap')

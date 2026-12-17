"""Period/action identities and the central scaling at actual Lane-Emden stars."""
import numpy as np
from scipy.optimize import brentq
from star import Star,gauss
def circular(s,E):
    r=brentq(lambda r:s.U(r)+.5*s.mass(r)/r-E,1.e-8/s.rc,1.)
    return r,np.sqrt(r*s.mass(r))
def orbit(s,E,j,N=100):
    r,jc=circular(s,E)
    assert 0<j<jc and E<=-1.
    f=lambda u:2*u**2*(E-s.U(u))-j**2
    a=brentq(f,0.,r,xtol=1.e-15)
    b=brentq(f,r,1.,xtol=1.e-15)
    t,w=gauss(N)
    z=(1+t)*np.pi/2
    R=a+(b-a)*np.sin(z/2)**2
    dr=w*np.pi*(b-a)*np.sin(z)/4
    vr=np.sqrt(f(R))/R
    return np.array([dr@vr/np.pi,2*dr@(1/vr),2*j*dr@(1/(vr*R**2))])
def test(k):
    s=Star(k)
    D=-1.-s.U(0.)
    E=-1.-.72*D
    jc=circular(s,E)[1]
    j=.41*jc
    I,T,A=orbit(s,E,j)
    deriv=[]
    for a,b in [(D*2.e-5,0.),(0.,jc*2.e-5)]:
        deriv.append((orbit(s,E+a,j+b)[0]-orbit(s,E-a,j-b)[0])/(2*(a+b)))
    ratios=np.array(deriv)*2*np.pi/[T,-A]
    assert max(abs(ratios-1))<2e-6
    edge=[]
    for y in (.03,.41,.85):
        edge.append(orbit(s,-1.,circular(s,-1.)[1]*y,156)[2]/(2*np.pi))
    assert .5<min(edge)<max(edge)<1. and np.ptp(edge)>.03
    E2=-1.-.51*D
    T2=orbit(s,E2,.018*jc)[1]
    T1=orbit(s,E,.018*jc)[1]
    assert T2/T1>1.12
    # Infer the central drop from a nearly central radial period and central
    # phase value, independent of the Poisson solver's central frequency.
    from scipy.special import gamma
    C=(2*np.pi)**1.5*gamma(k+1)/gamma(k+2.5)
    peak=s.rho(0)/(C*D**1.5)
    E3=s.U(0)+.0001*D
    T3=orbit(s,E3,.32*circular(s,E3)[1])[1]
    Gslope=k*(-1-E3)**(k-1)*2*np.pi/T3/D**k
    est=(2*k*np.sqrt(4*np.pi*C*peak/3)/Gslope)**4
    assert abs(est/D-1)<.003
    print("k %.2f derivative ratios %.8f %.8f edge %.5f %.5f %.5f T2/T1 %.5f drop %.6f"%
          (k,*ratios,*edge,T2/T1,est/D))
if __name__=='__main__':
    for k in (1.05,1.5,2.,2.4,3.25):
        test(k)
    print("PASS both action derivatives, edge variation, central scale and non-affinity including k=2.")

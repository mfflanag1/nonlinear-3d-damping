"""Check the one-period right inverse by two independent representations.
The period and advance use the turning substitution. All test integrals follow
the actual Cartesian equations, including a start away from the apses."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star,gauss
def test(k,ratio):
    star=Star(k)
    r=.98/star.rc
    a,b=(ratio*r)**2,r*r
    e,j2=star.constants(a,b)
    assert e < -1.
    j=np.sqrt(j2)
    x,q=gauss(184)
    th=np.pi*(x+1)/2
    u=a+(b-a)*np.sin(th/2)**2
    dr=(b-a)*np.sin(th)/2
    dt=np.pi/2*q*dr/np.sqrt(2*u*(e-star.U(np.sqrt(u)))-j2)
    T=dt.sum()
    advance=dt@(j/u)
    def flow(t,y):
        radius=np.linalg.norm(y[:2])
        return np.r_[y[2:],-star.mass(radius)*y[:2]/radius**3]
    sol=solve_ivp(flow,[0,1.95*T],[r,0.,0.,j/r],method='DOP853',
                  rtol=1.e-12,atol=2.e-14,dense_output=True,max_step=T/120)
    assert sol.success
    X,W=gauss(164)
    def integrate(start,length,degree,time=False):
        s=(1+X)*length/2
        y=sol.sol(start+s)
        z=(y[0]+1j*y[1])/r
        h=z**degree*(1+.23*abs(z)**2+.37*(y[0]*y[2]+y[1]*y[3])/j)
        return length/2*np.dot(W,(s if time else 1)*h)
    A,lag=.22*T,.531*T
    errs=[]; wrong=[]
    for m in (0,2,4):
        target=integrate(A,lag,m)
        if m==0:
            target-=lag/T*integrate(A,T,m)
            diff=(integrate(A+lag,T,m,True)-integrate(A,T,m,True))/T
            wrong.append(abs(diff-integrate(A,lag,m))/T)
        else:
            den=np.expm1(1j*m*advance)
            diff=(integrate(A+lag,T,m)-integrate(A,T,m))/den
            wrong.append(abs(diff*den/den.conjugate()-target)/T)
        errs.append(abs(diff-target)/T)
    print("k %.2f radius ratio %.3f advance %.8f m2 divisor %.5g max err %.3g min control %.3g"%
          (k,ratio,advance,abs(np.expm1(2j*advance)),max(errs),min(wrong)))
    assert max(errs)<2.e-6 and min(wrong)>.0003
    return advance
for k in (1.05,1.5,2.4,3.25):
    advances=[test(k,h) for h in (.06,.19,.61)]
    assert np.pi<advances[0]<advances[1]
print("PASS Cartesian flow, apsidal quadrature, zero mode, complex divisors and sign controls.")

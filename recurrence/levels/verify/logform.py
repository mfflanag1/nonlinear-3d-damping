"""One continuous part of the stellar response, at fixed inner turn.
Integrate the raw complex kernel in b. Compare with integration of the
log kernel in frequency using the transformed density and its derivative.
"""
from stars import Star,np,roots_legendre
from scipy.integrate import cumulative_simpson,simpson
from scipy.interpolate import CubicSpline
def one(k,n):
    S=Star(k)
    a=.26
    B=np.linspace(.75,4.,1201)
    p=np.linspace(0,np.pi,361)
    f=[]; amp=[]
    for b in B:
        E,l=S.pair(a,b)
        qa=(2*E-S.dB(a))/(b-a)
        qb=(S.dB(b)-2*E)/(b-a)
        assert E<0
        s=a+(b-a)*(1-np.cos(p))/2
        Q=np.r_[qa,(2*E*s[1:-1]-S.B(s[1:-1])-l)/((b-s[1:-1])*(s[1:-1]-a)),qb]
        clock=cumulative_simpson(1/np.sqrt(Q),x=p,initial=0.)
        theta=np.pi*clock/clock[-1]
        w=2*np.pi/clock[-1]
        # Probe an oscillatory radial potential on this orbit family.
        V=np.cos(.84*n*s+.2)
        vn=simpson(V*np.cos(n*theta),x=theta)/np.pi
        f.append(w)
        amp.append(vn*vn*(b-a)*qa*qb*(-E)**(k-1)/w*(b-.75)**2*(4.-b)**2)
    F=CubicSpline(B,f)
    G=CubicSpline(B,amp)
    xb=np.array(f)[::-1]
    assert np.all(np.diff(xb)>0)
    Z=CubicSpline(xb,xb*np.array(amp)[::-1]/(-F(B[::-1],1)))
    wrong=CubicSpline(xb,xb*np.array(amp)[::-1])
    c=xb[np.argmax(Z(xb))]
    xx=np.linspace(xb[0],xb[-1],60001)
    bb=np.linspace(B[0],B[-1],60001)
    h=(xb[-1]-xb[0])*.0013
    z=n*(c+1j*h)
    raw=simpson(n*F(bb)*G(bb)/(n*F(bb)-z),x=bb)
    def via(T,zz):
        return -simpson(np.log(xx-zz/n)*T(xx,1),x=xx)
    err=abs(via(Z,z)/raw-1)
    sign=abs(via(Z,np.conjugate(z))/raw-1)
    jac=abs(via(wrong,z)/raw-1)
    print('k %.2f n %2d response %.5g%+.5gi log error %.3g reversed %.4g no jac %.4g'%(
          k,n,raw.real,raw.imag,err,sign,jac))
    assert err<.00003 and sign>.25 and jac>.35
for k in [1.12,1.5,3.32]:
    for n in [4,12,24]:one(k,n)
print('PASS one continuous response integral in turn and log frequency variables, wrong branch and measure rejected')

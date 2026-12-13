"""Numerical Y virial using a forced phase profile on Lane--Emden rays.
The left side differentiates the phase integral in time and integrates
Y on a physical turning-radius grid. RHS from the transport source."""
import numpy as np
from star import Star
def calc(k,y,N):
    star=Star(k)
    R=np.linspace(.027,.55,N)
    a,b=y*R,(1-y)*R
    e,l=star.constants(a,b)
    om=2*np.pi/np.array([star.period(x,z,96) for x,z in zip(a,b)])
    # Jacobian determinant d(e,l)/d(R,y) by box differences
    h=1e-5
    def param(t,s):
        return np.array(star.constants(t*s,t*(1-s)))
    de,dl=(param(R+h,y)-param(R-h,y))/(2*h)
    ge,gl=(param(R,y+h)-param(R,y-h))/(2*h)
    wt=np.abs(de*gl-ge*dl)/om
    assert (wt>0).all()
    dD=lambda s:2*(e-star.U(np.sqrt(s)))-star.mass(np.sqrt(s))/np.sqrt(s)
    check=-dD(a)*dD(b)*R/(2*(b-a)*om)
    assert max(abs(check/wt-1))<2e-5
    def dy(f):
        return np.gradient(f,R,axis=0,edge_order=2)
    dom=dy(om)
    assert dom.max()<0
    theta=2*np.pi*np.arange(32)/32
    n=np.fft.fftfreq(32,1/32)
    def apply(f,mult):
        return np.fft.ifft(np.fft.fft(f,axis=1)*mult[None,:],axis=1).real
    def J(f):
        return apply(f,np.where(n==0,0,-1j/np.where(n==0,1,n)))
    def total(f):
        return np.trapezoid(f.mean(axis=1)*wt,R)
    r=R[:,None]
    bump=np.sin(np.pi*(r-R[0])/(R[-1]-R[0]))**4
    def data(t):
        return bump*(np.cos(theta+2*r-1.8*t)+.31*np.sin(2*theta-1.75*r+t)+.7*t)
    def V(t):
        f=data(t)
        return total(J(f)*dy(f))
    t=.318
    f=data(t)
    src=(data(t+h)-data(t-h))/(2*h)+om[:,None]*apply(f,1j*n)
    q=f-f.mean(axis=1,keepdims=True)
    lhs=(V(t+h)-V(t-h))/(2*h)
    shear=total(q*q*dom[:,None])
    deriv=-2*total(q*J(dy(src)))
    volume=-total(q*J(src)*(dy(wt)/wt)[:,None])
    norm=abs(shear)
    return abs(lhs-shear-deriv-volume)/norm,abs(lhs-shear-deriv)/norm
for k,y in [(1.06,.003),(1.5,.19),(2.55,.47)]:
    c,d=calc(k,y,101)
    f,w=calc(k,y,501)
    print("k %.2f ratio %.3f coarse %.3e fine %.3e no-divergence %.4f"%(k,y,c,f,w))
    assert f<c*.12 and f<.001 and w>.01 and f<w*.01
print("PASS forced virial, Jacobian, quadrature refinement and missing divergence control.")


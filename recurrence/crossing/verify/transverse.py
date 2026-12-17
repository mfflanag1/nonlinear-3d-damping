"""Compare the transverse shear product with a laboratory Jacobi integration."""
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq,root
from passage import W,H,a,b,u,eta,pi


def rot(A):
    return np.array([[np.cos(A),-np.sin(A)],[np.sin(A),np.cos(A)]])


def shear(c):
    return np.array([[1.,c],[0.,1.]])


def Q(f,l,r,**kwargs):
    return quad(f,l,r,epsabs=1.e-11,epsrel=3.e-10,**kwargs)[0]


def outside(I):
    D=brentq(lambda r:W(r)-I,.4,3.99,xtol=1.e-14)
    def integrand(t):
        r=D*(1-t*t)
        A=2*(I-W(r))
        B=2*I*(1-(r/D)**2)
        return (4*D*t*(W(r)/r**2-I/D**2)/
                (np.sqrt(A*B)*(np.sqrt(A)+np.sqrt(B))))
    return 4*I*Q(integrand,0.,1.,points=[np.sqrt(1-r/D) for r in (b,2*b)])


def trial(I0,sg,scale,saddle):
    def U(y,d=0):
        return scale*u(y,sg,d)
    def turn(x):
        th,I=x
        z=np.sqrt(2*I)*np.exp(1j*th)
        J=.5*abs(z-eta)**2
        delay=2*Q(lambda r:(2*J-r*r-2*U(r))**(-.5)-(2*J-r*r)**(-.5),0.,a)
        dev=np.angle((z-eta)*np.exp(-1j*th0))
        return np.array([delay+2*dev,H(I)-3*pi-2*(th-th0)])
    th0=pi if sg*(1 if saddle else -1)>0 else 0.
    fix=root(turn,[th0,I0],tol=1.e-11)
    th,I=fix.x
    assert np.max(abs(fix.fun))<1.e-10 and abs(th-th0)<.002
    vc=np.sqrt(2*I)
    phi=np.arctan2(np.sqrt(2*I-b*b),-b)
    t0=th-phi
    # True lab time. No shear factors are used in this integration.
    def lab(t,Y):
        x,v=Y[:2]
        y=x-eta*np.cos(t)
        F=-np.sign(x)*W(abs(x),1)-U(y,1)
        k=(W(abs(x),1)/abs(x) if x else 1.)+(U(y,1)/y if y else -8*sg*scale*.00048/a**2)
        return np.r_[v,F,Y[4:6],-k*Y[2:4]]
    C=np.array([-b,np.sqrt(2*I-b*b),1.,0.,0.,1.])
    sol=solve_ivp(lab,[t0,t0+3*pi],C,atol=5.e-15,rtol=8.e-14,method="DOP853",
                  max_step=.004)
    assert sol.success and max(abs(sol.y[:2,-1]+C[:2]))<1.e-8
    observed=-rot(-phi)@sol.y[2:,-1].reshape(2,2)@rot(phi)
    z=vc*np.exp(1j*th)
    vm=abs(z-eta)
    alpha=np.angle(z/(z-eta))
    c=outside(I)
    # Finite part via integration by parts of 1/(r^2 speed).
    sigma=2*vm**2*Q(lambda r:(1+U(r,1)/r)/(vm**2-r*r-2*U(r))**1.5,0.,a)
    sigma-=2*a/np.sqrt(vm**2-a*a)
    pref=shear(c)@rot(alpha)@shear(sigma)
    pred=pref@rot(alpha)
    wrong=pref@rot(-alpha)
    err=np.max(abs(pred-observed))
    eps=2*eta*Q(lambda r:abs(U(r)),0.,a)
    gap=2.-np.trace(observed)
    trace_err=abs(np.trace(pred)-np.trace(observed))
    assert c>0 and np.sign(gap)==(1. if saddle else -1.)
    print(f"trace error relative to splitting {trace_err/abs(gap):.3e}")
    assert err<2.e-8 and trace_err<.001*abs(gap)
    assert abs(2.-np.trace(wrong))<.01*abs(gap)
    assert np.max(abs(wrong-observed))>50.*err
    print(f"sign {sg:+d}, weight {scale:.2f}, axial saddle {int(saddle)}, "
          f"2-tr {gap:.6e}, ratio {gap/eps:.5f}, "
          f"matrix error {err:.1e}, reversed turn error {np.max(abs(wrong-observed)):.1e}")
    return gap/eps


if __name__=="__main__":
    I0=brentq(lambda I:H(I)-3*pi,.76,.90)
    ratio=outside(I0)/(2*I0)**2
    print(f"modified Lane-Emden k=1.5, I_0 {I0:.7f}, exterior shear {outside(I0):.6f}, "
          f"small offset coefficient {ratio:.6f}")
    for sg in (1,-1):
        trial(I0,sg,1.,False)
        for scale in (1.,.25):
            assert abs(trial(I0,sg,scale,True)/ratio-1)<.2
    print("PASS transverse product, trace sign at both fixed points and reversed-turn control")

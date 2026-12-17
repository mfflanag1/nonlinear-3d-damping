"""Measure each line and drift by two actual outer turns in Cartesian coordinates."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from orbits import Star,pi


def turns(model,r,w,u):
    def rhs(t,q):
        x,y,v,h=q
        R=np.hypot(x,y)
        K=model.phi(R,1)/R
        return v,h,-K*x,-K*y
    def apo(t,q):
        return q[0]*q[2]+q[1]*q[3]
    apo.direction=-1
    apo.terminal=2
    sol=solve_ivp(rhs,(0.,20.),[r,0.,w,u],method="DOP853",events=apo,
                  atol=4.e-14,rtol=4.e-12)
    a,b=sol.t_events[0]
    v1,v2=sol.y_events[0][:,:2]
    z1,z2=v1@[1.,1j],v2@[1.,1j]
    drift=np.angle(-z2/z1)/(b-a)
    return np.angle(z1)-a*drift, drift


def g(z):
    # A finite-regularity Fourier gap around zero of radius 3.
    return 1j*z**5*np.sinc(z/pi)**16*np.cos(19*z)


def trial(k,E,R,tau):
    star=Star(k)
    H,B,*_=star.periods(E,0.)
    s=np.sqrt(2*E)
    c=2*s*B/H
    assert c*tau<3.
    # At the pole of a zonal harmonic the azimuthal average is exact.
    # Integrate the prediction in z using z=R sin(theta) at the fold.
    a,d=roots_legendre(175)
    th=pi*(1+a)/4
    z=R*np.sin(th)
    integrand=np.real(g(z)*np.exp(-1j*c*tau*z))
    target=(pi/(4*R))*np.dot(d,integrand*np.cos(2*th))
    no_angle=(pi/(4*R))*np.dot(d,integrand)
    print(f"k {k}, E {E}, R {R}, slow time {tau}, c {c:.6f}")
    print(f"fold {target:.9e}, omit angular factor {no_angle:.9e}")
    assert abs(target)>1.e-4 and abs(no_angle-target)>.25*abs(target)
    t,weights=roots_legendre(54)
    err=[]
    for b in [.09,.03,.01]:
        r=R*b
        speed=np.sqrt(2*(E-star.W(r)))
        ws,us=speed*t,speed*np.sqrt(1-t*t)
        line,om=np.array([turns(star,r,w,u) for w,u in zip(ws,us)]).T
        z=r*us/(b*s)
        def measure(time):
            angular=np.exp(2j*(line-om*time/b))
            return np.dot(weights,np.real(g(z)*angular/z))*speed/(2*s)
        actual=measure(tau)
        rel=abs(actual/target-1.)
        err.append(rel)
        ctrl=measure(-tau)
        null=measure(0.)
        print(f"b {b:.3f}, shell {actual:.9e}, rel {rel:.3e}, "
              f"zero time {null:.2e}, reversed {ctrl:.9e}")
        assert abs(null)<1.e-9 and abs(ctrl-target)>abs(target)
    assert err[-1]<.015 and err[0]>20*err[-1]


if __name__=="__main__":
    trial(1.5,.23,.85,3.)
    trial(2.7,.34,1.,2.5)
    print("PASS time-dependent quadrupole against Cartesian turns, with sign and index controls")

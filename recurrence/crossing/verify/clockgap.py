"""Check a three-period discrepancy with 3D off-axis flights in the lab."""
from passage import H,W,a,b,eta,u,pi
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq

T=6*pi
I0=brentq(lambda I:H(I)-3*pi,.76,.90)
eps=eta*quad(lambda y:u(y,1),-a,a)[0]
axis=np.array([1.,0.,0.])


def step(th,I,sg):
    z=np.sqrt(2*I)*np.exp(1j*th)
    J=abs(z-eta)**2/2.
    d=quad(lambda y:(2*J-y*y-2*u(y,sg))**(-.5)-(2*J-y*y)**(-.5),-a,a,epsabs=1.e-14)[0]
    w=eta+np.exp(1j*d)*(z-eta)
    I1=abs(w)**2/2.
    return th+np.angle(w/z)+H(I1)-3*pi,I1


def twice(th,I,sg):
    return step(*step(th,I,sg),sg)


def flight(C,start,end,sg,offset):
    def rhs(t,z):
        x=z[:3]
        y=x-offset*axis*np.cos(t)
        r=np.linalg.norm(x)
        s=np.linalg.norm(y)
        return np.r_[z[3:],-x*(W(r,1)/r if r else 1.)
                     -y*(u(s,sg,1)/s if s else 0.)]
    R=solve_ivp(rhs,[start,end],C,atol=1.e-14,rtol=1.e-13,
                method="DOP853",max_step=.023)
    assert R.success
    return R.y[:,-1]


def chart(th,I,sg):
    v=np.sqrt(2*I-b*b)
    tm=th-np.arctan2(v,-b)
    return flight(np.r_[-b*axis,v*axis],tm,0.,sg,eta)


def f(z):
    return max(1.-.5*z[3:]@z[3:]-W(np.linalg.norm(z[:3])),0.)**1.5


def main():
    for sg in (1,-1):
        for th in (2.12,2.30):
            I=brentq(lambda I:twice(th,I,sg)[0]-th,I0-.0005,I0+.0005,xtol=2.e-14)
            th1,J=twice(th,I,sg)
            assert abs(th1-th)<1.e-10 and abs(J-I)>.3*eps
            Z=chart(th,I,sg)
            end=flight(Z,0.,T,sg,eta)
            miss=max(abs(end-chart(th,J,sg)))
            assert miss<1.e-8
            ref=abs(f(end)-f(Z))
            assert ref>.15*eps
            off=[]
            for j in (-1,1):
                x=chart(th,I+j*.15*eps,sg)
                x[[1,2,4,5]]+=j*eps*np.array([.21,-.29,.11,.24])
                off.append(abs(f(flight(x,0.,T,sg,eta))-f(x)))
            assert min(off)>.9*ref
            # Keep the compact force but remove its motion. Both endpoints
            # lie outside its support, so the static energy gives a control.
            ctl=flight(Z,0.,T,sg,0.)
            assert min(abs(ctl[0]),abs(Z[0]))>a
            wrong=abs(f(ctl)-f(Z))
            assert wrong<.001*ref
            print(f"sign {sg:+d}, angle {th:.2f}, action change/eps {(J-I)/eps:.5f}, "
                  f"lab endpoint error {miss:.1e}, min off-axis f gap/eps {min(off)/eps:.5f}, "
                  f"static gap {wrong:.1e}")
    print("PASS full-clock graph and nearby off-axis transport, stationary control")


if __name__=="__main__":
    main()

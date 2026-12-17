"""Particle check for the odd degree-five reading.
Transport the initial dipole plus both waves by the prescribed field,
independently of the harmonic bracket computation. Change the even
field at second order. An equal-degree control must lose the signal.
"""
import numpy as np
from numpy import pi,cos,sin
from scipy.special import roots_legendre

def integrate(eta,speed,T,mixed,correction,steps):
    j,b,x,y=.82,-.59,.85,.61
    z,w=roots_legendre(19)
    phi=2*pi*np.arange(40)/40
    z=np.repeat(z,40)
    w=np.repeat(w/80,40)
    p=np.tile(phi,19)
    r=np.sqrt(1-z*z)
    n=np.stack((r*cos(p),r*sin(p),z))
    def read(n):
        a,b,c=n
        return c*4*a*b*(a*a-b*b)
    a0,b0,c0=n
    q0=b*(j*c0+eta*(a0*a0-b0*b0)*(x+y*(7*c0*c0-1 if mixed else 1)))
    def rhs(t,n):
        a,b,c=n
        u=cos(2*speed*t)
        v=sin(2*speed*t)
        shape=7*c*c-1 if mixed else 1
        da=2*(-x*(a*u+b*v)+y*shape*(a*u-b*v))
        db=2*(-x*(-b*u+a*v)+y*shape*(-b*u-a*v))
        dc=y*14*c*((a*a-b*b)*u-2*a*b*v) if mixed else 0*c
        if correction:
            # An additional even potential of size eta^2, with a different phase.
            p=eta*.53*cos(3*t)
            da+=p*(c+2*a)
            dc+=p*a
        return (eta*speed/j)*np.stack((db*c-dc*b,dc*a-da*c,da*b-db*a))
    norm=w@read(n)**2
    dt=T/steps
    for i in range(steps):
        t=i*dt
        k1=rhs(t,n)
        k2=rhs(t+dt/2,n+dt*k1/2)
        k3=rhs(t+dt/2,n+dt*k2/2)
        k4=rhs(t+dt,n+dt*k3)
        n+=dt*(k1+2*k2+2*k3+k4)/6
    assert np.max(np.abs((n*n).sum(axis=0)-1))<1.e-10
    measured=(w*q0)@read(n)/norm/eta**2
    predicted=28*speed*b*x*y*T/j
    return measured,predicted

if __name__=="__main__":
    for T in [pi/(4*1.23),1.4]:
        for correction in [False,True]:
            errors=[]
            for eta in [.008,.002]:
                val,law=integrate(eta,1.23,T,True,correction,120)
                errors.append(abs(val/law-1))
                assert abs(val/law+1)>1.8
            ctrl=integrate(.002,1.23,T,False,correction,120)[0]
            assert abs(ctrl/law)<.005
            assert errors[1]<.005 and errors[1]<.4*errors[0]
            check=integrate(.002,1.23,T,True,correction,240)[0]
            assert abs((check-val)/law)<1.e-7
            print(f"T={T:.6f} extra={correction} measured={val:+.7f} law={law:+.7f} rel={errors[1]:.3e} equal-degree={ctrl:+.3e}")
    print("PASS transported moment, sign, equal-degree and time-step controls")

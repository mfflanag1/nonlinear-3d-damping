"""Two prescribed radial pulses. Integrate the physical kicks at finite delay.
Use the independent phase average in the large-T formula, not an assertion
that the phases of a finite-time individual orbit are independent.
"""
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from chart import chart
pi=np.pi
a=np.sqrt(2)/8
b=np.sqrt(3)/4
width=.36
v,w=leggauss(150)
def shape(x):
    # normalized C-infinity time pulse
    return np.exp(-1./np.maximum(1.-x*x,1.e-10))
Z=width*(shape(v)@w)
def experiment(k):
    M,E,j,oe,om,oval,inverse,xx,rr=chart(k)
    x=om(E)
    # Potential V(r)=r^2/2 and b=r on the sampled annulus.
    j1=x*np.mean(.5*rr**2*np.cos(xx))*(width/Z)*(w@(shape(v)*np.cos(width*x*v)))
    prediction=.5*(1-b)**2*oe**2*j1**2
    def step(T,eps,n,feedback):
        p=2*pi*(np.arange(n)+.237)/n
        def pulse(e,t):
            r,w=oval(e,t-width*om(e))
            def rhs(u,z):
                r,w=z.reshape(2,-1)
                force=M.B(r*r)/r**3-M.P(r*r)/r
                return np.r_[w, j/r**3+force+eps/T*r*shape(u/width)/Z]
            temp=solve_ivp(rhs,(-width,width),np.r_[r.ravel(),w.ravel()],
                    rtol=3.e-12,atol=1.e-14,method="DOP853",max_step=.04)
            assert temp.success
            r,w=temp.y[:,-1].reshape(2,*t.shape)
            h,z=inverse(r,w)
            shift=np.angle(np.exp(1j*(z-t-width*om(h))))
            return h,shift
        e1,d1=pulse(E+0*p,p)
        u1=d1+(b-a)*T*(om(e1)-x)
        ph=p[None,:]+(u1[:,None] if feedback else 0*u1[:,None])
        e2,d2=pulse(e1[:,None]+0*ph,ph)
        # Accumulate the first flight even if feedback into kick 2 is removed.
        shift=u1[:,None]+d2+(1-b)*T*(om(e2)-x)
        phase=p[:,None]+p[None,:]
        return .5*np.mean(np.cos(phase+shift)-np.cos(phase))/eps**2
    coarse=step(256.,.18,32,True)
    fine=step(1024.,.075,56,True)
    bad=step(1024.,.075,56,False)
    print(f"k={k:.2f} coeff={prediction:.7g} ratios={coarse/prediction:.6f},{fine/prediction:.6f} "
          f"frozen_second_phase={bad/prediction:.6f} limit_frozen={(1-a)/(1-b):.6f}")
    assert abs(fine/prediction-1)<.015 and abs(coarse/prediction-1)<.04
    assert abs(bad/prediction-(1-a)/(1-b))<.02 and abs(bad/prediction-1)>.35
for k in (1.16,2.25,3.32):
    experiment(k)
print("PASS stellar pulse integration versus signed quadratic coefficient and omitted phase feedback")


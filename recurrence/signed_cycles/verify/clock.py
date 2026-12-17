"""One uninterrupted diameter in a prescribed field made of two velocity spheres.
Integration in Cartesian position rather than a period update of the energy.
There is no numerical evolution of the background Vlasov distribution.
"""
import numpy as np
from star import Star
from impulse import radavg,work
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre,dawsn
s=Star(1.5)
rr=np.linspace(1.e-5,s.R*1.25,16001)
m=s.values(rr)[1]
g=CubicSpline(np.r_[0.,rr],np.r_[0.,m/rr**2])
pot=g.antiderivative()
z,w=roots_legendre(110)
def interval(energy):
    R=brentq(lambda x:pot(x)-energy,0.,rr[-1])
    return R*np.dot(w,(z+1)/np.sqrt(2*(energy-pot(R*(1-(z+1)**2/4)))))
def radial(x,a):
    # Removable spherical-average singularities.
    c=np.sqrt(2/np.pi)
    if x<2.e-4:
        if a<1.e-5:return c*8.*x/3.
        f=np.sqrt(2.)*dawsn(a/np.sqrt(2.))
        return c*x*((a**4-6*a*a+3)*f-a**3+5*a)/(3*a)
    if a<1.e-7:
        f=np.sqrt(2.)*dawsn(x/np.sqrt(2.))
        return c*(((-x**3+3*x)*f+x*x-2)/x-((x*x-1)*f-x)/x**2)
    return float(radavg(x,a))
def integ(init,d,end,pulse,start=0.):
    def ode(t,Y):
        y,v=Y
        a=-np.sign(y)*g(abs(y))
        if pulse:
            x=abs(y)/d
            a+=np.sign(y)*eps*d*(radial(x,abs(t)/d)-radial(x,.72*abs(t)/d))
        return v,a
    o=solve_ivp(ode,[start,end],init,method="DOP853",max_step=.65*d if pulse else .38,
                rtol=1.e-12,atol=1.e-14)
    assert o.success
    return o.y[:,-1]
def E(Y):
    return pot(abs(Y[0]))+Y[1]**2/2
def phase(Y):
    # Signed stellar time to/from the last crossing on this local arc.
    return np.sign(Y[1])*Y[0]*np.dot(w/2,1/np.sqrt(2*(E(Y)-pot(abs(Y[0])*(1+z)/2))))
eps=.085
def run(d,beta,retime,n):
    e0=.995
    Y=integ([0.,np.sqrt(2*e0)],d,beta*d,False)
    T0=interval(e0)
    ratios=[]; shifts=[]
    for i in range(n):
        e=E(Y)
        shifts.append(phase(Y)/d)
        S=interval(e)-phase(Y)+beta*d if retime else T0
        U=integ(Y,d,24*d,True)
        W=integ(U,d,S-48*d,False)
        # Integrate straight through the incoming half, with its own time origin.
        Y=integ(W,d,0.,True,-24*d)
        ratios.append((E(Y)-e)/(eps*d*d))
    return np.array(ratios),np.array(shifts)
ref=work(np.sqrt(1.99),.25,0.,[(.72,-1.),(1.,1.)],100)
for d in [.02,.01,.005]:
    inc,q=run(d,.25,True,6)
    print("d %.3g retimed gain units [%.6f, %.6f] target %.6f max shift error %.4f"%
          (d,inc.min(),inc.max(),ref,max(abs(q-.25))))
    assert np.all(inc>.85*ref) and abs(inc.mean()-ref)<.08*ref
bad,phasebad=run(.02,.25,False,10)
neg,_=run(.01,-.25,True,3)
print("unchanged spacing last shift %.5f min gain %.5f  opposite phase gain %.6f"%
      (phasebad[-1],bad.min(),neg.mean()))
assert min(phasebad)<-.16 and bad.min()<-.7*ref and np.all(neg<-.8*ref)
print("PASS direct Newton flight, retimed half pulses, fixed-clock and opposite-phase controls")

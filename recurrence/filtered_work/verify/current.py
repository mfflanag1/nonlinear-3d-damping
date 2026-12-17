"""The signed work pairing on Lane-Emden orbits via three separate quadratures.
Integrate enclosed mass in angle, radial current in energy, and transported
angular derivative against the field in physical radius. Times are measured
from the pulse center. Include a deliberately cut-off pulse.
"""
import numpy as np
from scipy.special import roots_legendre
from orbits import Orbit

def rule(a,b,n):
    t,w=roots_legendre(n)
    return (a+b+(b-a)*t)/2,(b-a)*w/2

def primitives(s):
    width=2.6
    q=np.maximum(0.,1-(s/width)**2)
    return -width**2*q**7/14, s*q**6, q**5*(q-12*(s/width)**2)

def prepare(k,d,n):
    st=Orbit(k)
    E,we=rule(st.u0+.45,st.u0+.54,n)
    z,wz=rule(.21,.32,n-2)
    r,wr=rule(.91*d,1.31*d,n+3)
    E,z,wt=[v.ravel() for v in (*np.meshgrid(E,z),wz[:,None]*we)]
    x=np.array([st.freq(e,d*d*l) for e,l in zip(E,z)])
    th=np.array([st.phase(e,d*d*l,f,r) for e,l,f in zip(E,z,x)])
    vc2=2*(E-st.u0)
    ball=x[:,None]*np.sqrt(vc2[:,None]*(r/d)**2-z[:,None])/vc2[:,None]
    err=np.max(abs(th/d-ball))
    assert np.min(st.V(r,E[:,None],d*d*z[:,None]))>.4
    # The test misses all repeated copies of the pulse in the selected time range.
    assert th.max()+x.max()*d*13+2.6*d<np.pi
    assert th.max()/d+2.6 < x.min()*13
    return x,th,wt,r,wr,err

def compare(chart,d,stop,nt):
    x,th,wt,r,wr,_=chart
    part,wq=rule(-13.,stop,nt)
    times=np.append(part,stop)
    inside=np.zeros((len(times),len(r)))
    current=np.zeros_like(inside)
    pairing=np.zeros_like(inside)
    # Evaluate the two radial legs independently. f_* drops out in the signed test.
    for sign in [-1,1]:
        arg=sign*th[:,None,:]/d-x[:,None,None]*times[None,:,None]
        G,g,gp=primitives(arg)
        def integrate(t,y): return np.tensordot(t,y,axes=1)
        inside+=sign*d*integrate(wt/x,G)
        current+=sign*integrate(wt,g)
        pairing+=sign*integrate(wt*x,gp)
    factor=4*np.pi**2*d**2/(r*r)
    b=-factor*inside
    bt=factor*current
    wrong_bt=factor*abs(inside)/d
    w=d*wq[:,None]*wr[None,:]
    lhs=np.sum(w*(b*pairing)[:-1])
    pos=np.sum(w*(bt**2)[:-1]*r**2)/(4*np.pi**2*d)
    end=np.sum(wr*b[-1]*bt[-1]*r**2)/(4*np.pi**2*d)
    wrong=np.sum(w*(wrong_bt**2)[:-1]*r**2)/(4*np.pi**2*d)
    assert pos>0 and abs(wrong/pos-1)>1.e-3
    return lhs,pos,end,abs(lhs+end-pos)/pos,abs(lhs-pos)/pos,wrong/pos

for k in (1.25,2.65):
    prev=None
    for d in (.04,.02,.01):
        c=prepare(k,d,9)
        fine=prepare(k,d,12)
        if prev is not None: assert fine[-1]<.28*prev
        prev=fine[-1]
        for stop in (13.,.93):
            a=compare(c,d,stop,288)
            l,p,b,err,noend,wrong=compare(fine,d,stop,458)
            delta=abs(l-a[0])/p
            print(f"k {k:.2f} d {d:.2f} stop {stop:.2f} ballistic {prev:.3g}",
                  f"pair/d^3 {l/d**3:+.7f} square/d^3 {p/d**3:.7f}",
                  f"end/d^3 {b/d**3:+.7f} rel {err:.2e} refine {delta:.2e} wrong {wrong:.6f}")
            assert err<3.e-6 and delta<1.e-5
            if stop<2: assert noend>.05
            else: assert l>0 and b==0 and abs(-l-p)/p>1.9
print("PASS stellar signed work, enclosed mass, radial current, cut pulse and failing controls")

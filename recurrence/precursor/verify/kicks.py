"""Two separated radial velocity kicks on stellar tori.
Independent incoming phases implement the surviving mixed resonance.
For W=cos(phi) the average over phi leaves half a cosine.
"""
import numpy as np
from chart import chart

def compute(k):
    M,E,L,oe,om,oval,inverse,x,rr=chart(k)
    s=1+np.sqrt(2)/10
    u=1+3*np.sqrt(2)/10
    t=2.
    n=92
    p=2*np.pi*(np.arange(n)+.217)/n
    r,w=oval(E,p)
    def field(r): return np.exp(-((r-.69)/.134)**2)
    b=field(r)
    # Prediction via an independent Fourier transform of the orbital primitive.
    from scipy.special import erf
    primitive=.134*np.sqrt(np.pi)*erf((rr-.69)/.134)/2
    freq=om(E)
    j=lambda m:1j*m*freq*np.mean(primitive*np.exp(-1j*m*x))
    prod=(j(-3)*j(1)).real
    prediction=-.5*s*(t-u)*oe**2*prod
    assert abs(prediction)>1.e-5
    def read(T,h,feedback):
        # Both impulses are literal additions to the radial velocity.
        vals=[]
        for a in (h,-h):
            w1=w+a/T*b
            y=E+(w1**2-w**2)/2
            d=np.angle(np.exp(1j*(inverse(r,w1)[1]-inverse(r,w)[1])))
            d+=(u-s)*T*(om(y)-freq)
            phase=p[None,:]+(d[:,None] if feedback else 0*d[:,None])
            r1,v1=oval(y[:,None],phase)
            for c in (h,-h):
                v2=v1+c/T*field(r1)
                y2=y[:,None]+(v2**2-v1**2)/2
                d2=np.angle(np.exp(1j*(inverse(r1,v2)[1]-inverse(r1,v1)[1])))
                d2+=d[:,None]+(t-u)*T*(om(y2)-freq)
                obs=np.mean(np.cos(3*p[:,None]-p[None,:]+d2))/2
                vals.append(np.sign(a*c)*obs)
        return sum(vals)/(4*h*h)
    q=read(320,.09,True)/prediction
    v=read(2200,.032,True)/prediction
    ctrl=read(2200,.032,False)/prediction
    print(f"k={k:.2f} coeff={prediction:.9f} total={q:.6f},{v:.6f} "
          f"frozen={ctrl:.6f} frozen_limit={(t-s)/s:.6f}")
    assert abs(v-1)<.025 and abs(q-1)<.08
    assert abs(ctrl-(t-s)/s)<.02 and abs(ctrl-1)>.18
for k in (1.21,2.15,3.2):
    compute(k)
print("PASS resonant mixed work on stellar ovals and control without phase feedback")

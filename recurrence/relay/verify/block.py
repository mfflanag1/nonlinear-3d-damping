"""Free block estimate on a stellar action slice.

Use raw time quadrature on repeated periods against an L2-normalized
Gaussian burst. The limiting constant is calculated independently from
the Fourier coefficient of the potential, by the localization formula.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from orb import Model,torus
pi=np.pi
def trial(k):
    M=Model(k,.008)
    m=2
    n=256
    a=.11
    c0=1.35
    # b(r)=r^3 on the annulus, with an irrelevant cutoff outside.
    def read(c):
        _,o,_,th,r,_,_=torus(M,a,c,n)
        E,_=M.Eder(a,c)
        j=2*a*E-M.B(a)
        w=np.sqrt(np.maximum(2*E-M.B(r*r)/(r*r)-j/(r*r),0.))*np.sign(np.sin(th))
        w[[0,n//2]]=0.
        return o,r**3*w,abs(np.mean(.25*r**4*np.exp(-1j*m*th)))
    x0,_,V=read(c0)
    table=[read(c) for c in np.linspace(.92,1.78,21)]
    q=np.array([a[0] for a in table])[::-1]
    sample=CubicSpline(q,np.array([a[1] for a in table])[::-1])
    goal=pi*np.sqrt(pi)/m*(m*x0*V)**2
    angle=np.arange(n)*2*pi/n
    def step(T,points):
        # Restrict the x integral to a fixed neighborhood. Evaluate
        # the angular autocorrelation by a circular discrete convolution.
        x=np.linspace(x0-.026,x0+.026,points)
        assert min(x)>min(q) and max(x)<max(q)
        B=sample(x)
        offsets=np.arange(-int(7*T*x0/(2*pi))-7,int(7*T*x0/(2*pi))+8)
        hits=[]
        for freq in [x0,x]:
            total=np.zeros((len(x),n))
            for z in offsets:
                t=(angle+2*pi*z)/x[:,None]
                total+=np.cos(m*np.asarray(freq).reshape(-1,1)*t)*np.exp(-.5*(t/T)**2)
            total*=2*pi/n/(x[:,None]*np.sqrt(T))
            # Direct sum of shifts implemented by FFT. No mode is discarded.
            val=np.fft.ifft(np.fft.fft(B)*np.fft.fft(total).conj()).real
            hits.append(np.trapezoid(np.mean(val*val,axis=1),x))
        return np.array(hits)/goal
    a1,a2=step(48.,103)
    b1,b2=step(192.,157)
    print(f"k={k:.2f} x={x0:.6f} ratio_48={a1:.6f} ratio_192={b1:.6f} "
          f"adaptive_frequency_48={a2:.4f} adaptive_frequency_192={b2:.4f}")
    assert abs(b1-1)<.012 and b2>8 and abs(b2/a2-4)<.01
for k in (1.2,2.,3.2):
    trial(k)
print("PASS full-period quadrature against a fixed time input, coherent orbit-dependent control grows")


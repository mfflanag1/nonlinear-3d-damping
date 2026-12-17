"""A resonantly driven rotor in the variables y=T*(frequency-x0), u=t/T.
Model for a concentrating family. Direct kinetic time stepping is compared
to the integrated, ordered quadratic expression, including its diagonal.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
pi=np.pi

def run(points,ny,nphi,amp,print_values=False):
    # A(u)=amp*shape(u)*sin(theta - t*x0) in the scaled dynamics.
    # The imposed force here is a model, not the stellar Poisson law.
    ts=np.linspace(.5,1.55,points+1)
    dt=ts[1]-ts[0]
    z=(ts-1.)/.34
    h=np.exp(1.-1./np.maximum(1.-z*z,1.e-8))
    h*=amp/np.trapezoid(h,ts)
    y=np.linspace(-110.,110.,ny)[:,None]
    phi=2*pi*(np.arange(nphi)+.17)[None,:]/nphi
    drift=y+0*phi
    th=phi+ts[0]*y
    # Streaming and instantaneous kicks. Both steps preserve area.
    U,R,L=0.,0.,0.
    for i,t in enumerate(ts):
        A=dt*h[i]*np.sin(phi+t*y)
        R+=A*(U+.5*t*A)
        L+=t*A*(U+.5*t*A)
        U+=t*A
        drift+=dt*h[i]*np.sin(th)
        if i<points:
            th+=dt*drift
    # Positive spatial harmonic tested on a later smooth window.
    t=np.linspace(1.65,2.35,129)
    win=np.exp(1.-1./np.maximum(1.-((t-2)/.35)**2,1.e-8))
    out=np.empty(len(t),complex)
    val=np.empty(len(t),complex)
    for i,u in enumerate(t):
        free=np.exp(1j*(phi+y*u))
        true=np.exp(1j*(th+(u-ts[-1])*drift))
        out[i]=np.trapezoid(np.mean(np.cos(phi)*(true-free),axis=1),y[:,0])
        val[i]=np.trapezoid(np.mean(-np.sin(phi)*1j*free*(u*R-L),axis=1),y[:,0])
    def spec(s):
        return abs(np.fft.fft(win*s,n=1024))*(t[1]-t[0])
    err=spec(out-val)
    model=spec(val)
    ratio=np.linalg.norm(err)/np.linalg.norm(model)
    if print_values:
        # Fixed scaled spectral variable q=T*(lambda-x0). On lambda the
        # normalized height is T and the mesh is dq/T.
        dq=2*pi/(1024*(t[1]-t[0]))
        sizes=[(T,(T*err>.05).sum()*dq/T) for T in (1000,16000,256000,4096000)]
        print(f"normalized_integral={dq*err.sum():.7f} level_lengths="
              +" ".join(f"{T}:{m:.6f}" for T,m in sizes))
        assert sizes[-1][1]<.02*sizes[0][1] and dq*err.sum()>.01
    return ratio
a=run(400,801,20,.65)
b=run(800,1601,24,.65,True)
c=run(800,1601,24,.16)
d=run(800,1601,24,.04)
print(f"relative_residual={a:.6f},{b:.6f} smaller_kicks={c:.6f},{d:.6f}")
assert abs(a/b-1)<.03 and b>10*c and c>10*d and d<.01
print("PASS forced rotor, concentrated normalized remainder and small-kick control")

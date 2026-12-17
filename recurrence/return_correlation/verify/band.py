"""Shift a genuinely noninteger angular carrier. Compare a lifted real-space integral against
Fourier analysis on the cylinder, with two deliberately wrong signed selections.
"""
import numpy as np
from scipy.special import roots_legendre
ns=256
x=2*np.pi*np.arange(ns)/ns
X=x[:,None]
T=x[None,:]
k=3.643    # k'/d
lag=8.8
a=2.1
carrier=k*lag+a
def phase(y,r):
    return np.exp(1j*(1.09*np.sin(34*y+5*r)+.61*np.sin(8*y-4*r)+.57*np.cos(11*y+3*r)))
# Unit-integral normal windows and a modulated (nonzero angular mean response subtracted) window.
wx=.83
wt=.58
def mul(z):
    return np.exp(-.5*(.23*z)**2)-np.exp(-.5*(wt*z)**2)
f=np.fft.fftfreq(ns,1/ns)
def spectral(cx,ct):
    return np.fft.ifft2(np.fft.fft2(phase(X,T))*np.exp(-.5*(wx*(f[:,None]+cx))**2)*mul(f[None,:]+ct))
p=spectral(carrier,k)
op=spectral(-carrier,k)
miss=spectral(carrier,0.)
modes=np.abs(np.fft.fft2(p)/ns**2)**2
i,j=np.unravel_index(np.argmax(modes),modes.shape)
print("leading pair",int(f[i]),int(f[j]),"output residual %.6f %.6f"%(f[i]+carrier,f[j]+k))
print("selected %.7f reverse %.7f dropped-angle %.7f"%(np.linalg.norm(p)/ns,np.linalg.norm(op)/ns,np.linalg.norm(miss)/ns))
# Direct evaluation of the translated integral, through many angular wraps. No Fourier interpolation here.
def evaluate(n):
    r,w=roots_legendre(n)
    r=8.25*r
    w=8.25*w*np.exp(-r*r/2)/np.sqrt(2*np.pi)
    h=wx*r
    lhs=w*np.exp(1j*carrier*h)
    vals=[]
    for i,j in [(0,0),(12,17),(244,251),(99,109)]:
        v=np.zeros_like(h,dtype=complex)
        for scale,sign in [(.23,1.),(wt,-1.)]:
            u=r*scale
            rhs=w*np.exp(1j*k*u)*sign
            # Batch in the integration variable.
            for b in range(0,n,100):
                v[b:b+100]+=phase(x[i]+h[b:b+100,None],x[j]+u[None,:])@rhs
        value=lhs@v
        vals.append([abs(value-y[i,j]) for y in [p,op,miss]])
    return np.max(vals,axis=0)
for n in [480,840,1440]:
    correct,rev,zero=evaluate(n)
    print("order",n,"real integral errors %.2e reversed %.3e omitted %.3e"%(correct,rev,zero))
assert correct<2.e-8 and min(rev,zero)>1.e-2
assert f[i]<0 and abs(f[i]+carrier)<1 and abs(f[j]+k)>1
print("PASS real lifted integration, noninteger carrier and both projection controls")

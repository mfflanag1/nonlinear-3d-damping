"""Finite Fourier check of the physical measurement and the common compact-cutoff test."""
import numpy as np
m=8192
t=np.arange(m)*.04
u=t-t[-1]*.5
om=2*np.pi*np.fft.fftfreq(m,.04)
rng=np.random.default_rng(14177)
def mult(x,a):
    return np.fft.ifft(np.fft.fft(x,axis=0)*a[:,None],axis=0).real
# A nonsymmetric 2-component causal convolution so transposition and sign matter.
K=.04*np.exp(-.11*t[:,None,None])*np.array([[.15,-.6],[.28,.24]])[None,:,:]*np.sin(3.1*t[:,None,None])
def conv(B,adj=False):
    k=np.fft.fft(K,axis=0)
    if adj:
        k=k.conj().transpose(0,2,1)
    return np.fft.ifft((k@np.fft.fft(B,axis=0)[...,None])[:,:,0],axis=0).real
rhat=.5+.5*np.cos(.52*om)
def Q(x):
    return mult(x,1-rhat)
def diff(x):
    return mult(x,1j*om)
B=mult(rng.normal(size=(m,2)),np.exp(-((abs(om)-3)/1.2)**4))+[55.,-37.]
B+=np.cos(2.9*u[:,None])*np.exp(-.02*u[:,None]**2)*[1.,-.4]
J=diff(B)
gamma=mult((np.cos(3*u)*np.exp(-.02*u*u))[:,None]*np.array([1.,-.6]),(abs(om)>2.1)&(abs(om)<3.9))
psi=gamma-conv(gamma,True)
def dot(x,y):
    return .04*np.sum(x*y)
truth=dot(B-conv(B),gamma)
active=(abs(om)>2)&(abs(om)<4)
v=np.zeros(m,dtype=complex)
# numpy uses the opposite sign convention from the manuscript.
v[active]=1/(-1j*om[active]*(1-rhat[active]))
w=mult(psi,v)
test=np.array([dot(B,psi),dot(Q(J),w),dot(J,Q(w)),dot(Q(B),-diff(w))])
cut=np.maximum(1-(u/48)**2,0.)**6
wc=w*cut[:,None]
compact=np.array([dot(Q(J),wc),dot(J,Q(wc)),dot(Q(B),-diff(wc))])
bad=dot(B,gamma-conv(gamma))
err=max(abs(test-truth).max(),np.ptp(compact))
print(f"direct={truth:.6f} wrong_adjoint={bad:.6f} compact={compact[0]:.6f} spread={err:.2e}")
cut_loss=abs(dot(Q(B),-diff(w)*cut[:,None])-compact[0])
print(f"relative transpose error={abs(bad/truth-1):.3f} cutoff derivative loss={cut_loss:.5g}")
assert abs(bad/truth-1)>.1 and err<2.e-10 and abs(compact[0])>1.
assert cut_loss>.005
print("PASS scalar readout and three common-cutoff measurements, transpose and dropped cutoff derivative controls")


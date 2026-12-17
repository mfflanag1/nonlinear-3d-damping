"""Separate nonlinear contour calculation in a scalar mean-field model.
This has a continuum of actions, two spatial harmonics and a self-consistent
kick. It is a diagnostic, not a simulation of a Lane--Emden star.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.signal import fftconvolve
pi=np.pi
v2=.85
sig=.19
L=42.
def filters(s):
    return (2/pi)**.5*sig*np.exp(-.5*(sig*s)**2)*np.cos(2*s)
def grid(M):
    z,w=leggauss(M)
    y=.5*z
    W=w*(1-z*z)**8
    W*=.36/W.sum()
    return 2-y, W
def response(s,om,W):
    p=s[:,None]*om
    X=np.exp(-.5*((om-2)/sig)**2)
    K=(.5*np.sin(p)+v2**2*np.sin(2*p))@W
    Y=-.5*v2*np.sin(2*p)@(W*X**2)
    return K,Y
# Solve the continuum linear experiment independently, on a long time grid.
def coefficient():
    dt=.0125
    s=np.arange(-8192,8192)*dt
    K,Y=response(s,*grid(220))
    K[s<0]=0.
    z=np.fft.ifft(np.fft.fft(Y)/(1-dt*np.fft.fft(np.fft.ifftshift(K)))).real
    assert np.max(abs(z[abs(s)>92]))<5.e-6
    return dt*(Y@z),dt*(Y@Y)
def experiment(T,delta,dt,M,n):
    om,W=grid(M)
    xi=np.exp(-.5*((om-2)/sig)**2)
    a=2*pi*np.arange(n)/n
    mode=np.fft.fftfreq(n,1./n)
    mode[n//2]=0.
    deriv=np.fft.ifft(1j*mode*np.fft.fft(np.eye(n),axis=1),axis=1).real
    d=2*T+L
    tm=dt*np.arange(round((d+33.)/dt)+1)
    eps=delta/T
    # Represent superlevels by I=y+z, theta=theta0+t*omega(y)+phase.
    # The scalar field is the contour integral int V(theta)*z*dtheta.
    def solve(x,b):
        z=eps*(-x*xi[:,None]*np.sin(a-L*om[:,None])
            +b*(xi*xi)[:,None]*np.sin(2*(a+T*om[:,None])))
        phase=np.zeros_like(z)
        out=np.empty(len(tm))
        for i,t in enumerate(tm):
            th=a+t*om[:,None]+phase
            jac=1+phase@deriv
            val=np.cos(th)+v2*np.cos(2*th)
            out[i]=(W@(val*z*jac)).mean()
            kick=dt*out[i]*(-np.sin(th)-2*v2*np.sin(2*th))
            z+=kick if i else .5*kick
            phase-=dt*z
        return out
    B11=solve(1,1)
    B01=solve(0,1)
    B10=solve(1,0)
    mix=B11-B01-B10
    K,_=response(tm,om,W)
    def measure(B,shift=0.):
        free=B-dt*(fftconvolve(K,B)[:len(B)]-.5*B[0]*K)
        return dt*(filters(tm-d-shift)@free)/(eps*delta)
    late=abs(tm-d)<10
    return (measure(mix),measure(B11),measure(mix,-53),
            np.max(abs(mix[late]))/(eps*delta),measure(B01))
if __name__=="__main__":
    target,bare=coefficient()
    print(f"linear feedback prediction={target:.9f} bare={bare:.9f}")
    for cfg in [(40.,.12,.08,128,16),(80.,.12,.08,180,16),
                (120.,.12,.08,230,16),(120.,.06,.04,265,24)]:
        v,s,w,b,one=experiment(*cfg)
        # The length of the post-focus interval is d-T=T+L, not T.
        finite=target*(1+L/cfg[0])
        print(f"T={cfg[0]:5.1f} delta={cfg[1]:.2f} dt={cfg[2]:.2f} "
              f"mixed={v:.8f} finite_prediction={finite:.8f} corrected={v*target/finite:.8f} "
              f"joint={s:.8f} mistimed={w:.8f} physical_peak={b:.8f} delayed_only={one:.8f}")
        assert abs(v/finite-1)<.04 and abs(v-s)<.04*target and abs(v/target-1)>.2
    assert abs(w)<.2*finite
    assert abs(bare/target-1)>.05 and b>.2*target
    print("PASS nonlinear continuum contour diagnostic, phase timing and linear feedback controls")

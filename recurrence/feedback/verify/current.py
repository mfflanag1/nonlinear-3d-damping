"""Radial cohomological equation and its missing current, in a degenerate harmonic flow.
The test uses a circulating stationary Gaussian and the imposed potential xy.
This is a kinematic check of the continuity calculation, without Poisson coupling."""
import numpy as np
from scipy.special import roots_hermite
node,w=roots_hermite(30)
vx,vy=np.meshgrid(np.sqrt(2)*node,np.sqrt(2)*node)
# Remove the quadrature weight, leaving integration against d^2v.
measure=2*np.outer(w,w)*np.exp(.5*(vx**2+vy**2))
a,b,tau=1.22,1.81,.31
def inspect(x,y):
    g=np.exp(-.5*a*(x*x+vx**2)-.5*b*(y*y+vy**2)+tau*(x*vy-y*vx))
    T=2*np.pi*np.arange(32)/32
    cos,sin=np.cos(T)[:,None,None],np.sin(T)[:,None,None]
    X,Y=x*cos+vx*sin,y*cos+vy*sin
    V,U=vx*cos-x*sin,vy*cos-y*sin
    source=g*(a*Y*V+b*X*U+tau*(Y**2-X**2))
    A=source.mean(axis=0)
    harmonic=np.fft.fft(source,axis=0)
    F=np.fft.fftfreq(len(T),1/len(T))
    harmonic[0]=0
    F[0]=1
    chi=np.fft.ifft(-harmonic/(1j*F[:,None,None]),axis=0)[0].real
    return np.array([np.sum(measure*z) for z in (vx*chi,vy*chi,A,source[0])])
for x,y in ((.25,.92),(-.9,.33),(.2,-1.1)):
    h=2.e-5
    true=inspect(x,y)
    div=((inspect(x+h,y)-inspect(x-h,y))[0]+(inspect(x,y+h)-inspect(x,y-h))[1])/(2*h)
    mismatch=abs(div-true[2])
    print(f'point {x:5.2f} {y:5.2f} source {abs(true[3]):.2g} corrected {mismatch:.2g} omitted {abs(true[2]):.4f}')
    assert mismatch<5.e-8 and abs(true[3])<1.e-9 and abs(true[2])>.03
print('PASS numerical velocity integration of the corrected current, omission fails')

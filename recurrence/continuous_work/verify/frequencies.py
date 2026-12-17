"""Theorem 16 shear in squared turning radii and block scaling.
Use a direct travel-time integral, with the order of the two root
variables fixed by the sample rather than by the derivative formula.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline
from star import Star

t,w=roots_legendre(80)
a=np.pi*(1+t)/2
nu=np.sin(a/2)**2
weights=w*np.sin(a)*(np.pi/4)

def frequency(U,x,y):
    u=U(x)
    v=U(y)
    E=(y*v-x*u)/(y-x)
    l=2*x*(E-u)
    S=x+nu*(y-x)
    V=2*S*(E-U(S))-l
    return 2*np.pi/((y-x)*np.dot(weights,1./np.sqrt(V)))

for k in (1.025,1.5,2.75,3.49):
    ref=Star(k)
    r=np.linspace(1e-6,3.,48001)
    U=CubicSpline(r*r,ref.values(r)[0])
    def harmonic(X):
        return -1.+X/6
    slopes=[]
    controls=[]
    for x in (.005,.13,1.,2.1):
        for d in (.06,.55,1.8):
            step=1.e-3
            def drop(P):
                return (frequency(P,x-step,x+d-step)-frequency(P,x+step,x+d+step))/(2*step)
            slopes.append(drop(U))
            controls.append(abs(drop(harmonic)))
    print(f'k={k:.3f} min decrease={min(slopes):.6f} max decrease={max(slopes):.6f} harmonic max={max(controls):.3g}')
    assert min(slopes)>.005 and max(controls)<.0001
for p in (.625,.75,.875):
    print(f'log_2 P / log_2 N = {p:.3f} power of window average = {max(-p,3*p-3):.3f}')
    assert (max(-p,3*p-3)<=-.75)==(p==.75)
print('PASS 48 directional frequency derivatives, harmonic and block-size controls')

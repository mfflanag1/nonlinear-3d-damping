"""Two-window controls. A flat kinetic model tests spatial compactness.
The strip example is analytic and need not be an orbital average.
"""
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import eigh

# Free straight motion on a torus, standard normal velocity measure.
# Integrate (t-s) u(t,x+v(t-s)) for s <= t <= 1.
# The operator product can be computed by a Gaussian Fourier integral.
def gain(n,points,control=False):
    t=(np.arange(points)+.5)/points
    a,b=t[:,None],t[None,:]
    m=np.minimum(a,b)
    A=(m*a*b-.5*m*m*(a+b)+m**3/3.)/points
    if not control:
        A*=np.exp(-.5*n*n*(a-b)**2)
    val,vec=eigh(A,subset_by_index=(points-1,points-1))
    return val[0]**.5,vec[:,0]*points**.5
freq=np.array([16,32,64,128,256])
gains=np.array([gain(n,640)[0] for n in freq])
bad=gain(256,640,True)[0]
slope=np.polyfit(np.log(freq),np.log(gains),1)[0]
refine=abs(gain(256,1000)[0]/gains[-1]-1)
print("flat spatial modes "+" ".join(f"{x:.7f}" for x in gains))
print(f"slope={slope:.5f} refine={refine:.3g} single_velocity={bad:.7f}")
assert -.53<slope<-.33 and refine<.003 and bad>4*gains[-1]

# Cross-check the Gaussian calculation by direct evaluation of the
# adjoint on its optimal temporal input. Use suffix sums over t >= s.
def brute(n,p):
    val,q=gain(n,p)
    t=(np.arange(p)+.5)/p
    v=np.linspace(-8.,8.,901)
    f=np.exp(1j*n*v[:,None]*t)*q[None,:]/p
    def suffix(g):
        return np.cumsum(g[:,::-1],axis=1)[:,::-1]
    true=suffix(t*f)-t*suffix(f)
    weights=np.exp(-v*v/2)/np.sqrt(2*np.pi)
    obs=np.sqrt(np.trapezoid(weights*np.mean(abs(true)**2,axis=1),v))
    return abs(obs/val-1)
err=brute(64,800)
print(f"adjoint_grid_error={err:.3g}")
assert err<.0001

# Compute exponents with increasing input window. A positive cost
# exponent means this bound no longer tends to zero.
def power(u,cutoff=Q(1,1500)):
    h=Q(1,65)
    eta=Q(1,200)
    weak=-1+4*u
    strong=(weak+12*u/2)/13
    assert strong <= -Q(1,13)+u
    mixed=max(-h,4*h-Q(1,13))+Q(5,2)*eta
    rough=max(-cutoff,6*cutoff-eta)/2
    return max(rough,mixed)+22*u
exponents=(power(Q(1,100000)),power(Q(1,50000)),
           power(Q(1,100000),Q(1,1000)))
print("after inversion, enlarged window, unbalanced smoothing "+" ".join(map(str,exponents)))
assert exponents[0]<0<min(exponents[1:])

# exp(-log(T)*exp(-v)) is bounded in |Im v|<pi/2. It is tiny on
# [-1,0] and order one at log log T. Evaluate in log coordinates.
d=np.array([10.,20.,40.,80.])
def log_size(scale):
    return -np.exp(d-scale*d)
print("strip log amplitudes, half lag "+" ".join(f"{s:.4g}" for s in log_size(.5)))
print("at full lag "+" ".join(f"{s:.4g}" for s in log_size(1.)))
assert log_size(.5)[-1]<-1.e12 and min(log_size(1.))>-2
print("PASS kinetic spatial smoothing, velocity integral, window arithmetic and strip continuation controls")

"""Time cancellation for the velocity split on prescribed transported source models.
The kernel is a unit step minus its centered moving average.
"""
from scipy.integrate import quad
from scipy.special import roots_legendre
import numpy as np

def trial(h):
    # Relative motion d(t)=d0+(t-s)^2/2 with closest approach time s.
    # Lebesgue measure in (d0,s) pushes to Lebesgue area in (position,speed).
    # Initial support d0 in [0,.05], s in [1/4,3/4].
    # Integrate in d0 first at fixed t-s, using the actual unsmoothed minus smoothed mass.
    width=.05
    def force(t):
        D=t*t/2
        mass=quad(lambda y:0.5*max(0.,1-(D+y)/h),0,width,
                  points=[h-D],epsabs=1.e-16)[0] if D<h else 0.
        return mass
    fold=quad(force,0.,.25,points=[np.sqrt(2*h)],epsabs=1.e-16)[0]
    # For transverse crossings use ballistic trajectories a+v*t with
    # v uniform in [1,2] and a uniform in [-.4,-.3].
    # The factor exp(t) tests the first surviving signed moment.
    nodes,w=roots_legendre(20)
    a=-.35+.05*nodes[:,None]
    v=1.5+.5*nodes[None,:]
    def val(z):return (.5-.5*abs(z)/h)*(.025*w@(np.exp((z-a)/v)/v)@w)
    left=quad(val,-h,0.,epsabs=1.e-16)[0]
    right=quad(val,0.,h,epsabs=1.e-16)[0]
    return fold,right-left,right+left
hs=2.**(-np.arange(6.,16.))
A=np.array([trial(h) for h in hs])
powers=np.polyfit(np.log(hs),np.log(A),1)[0]
print('fold %.6f signed %.6f unsigned %.6f'%tuple(powers))
assert np.max(abs(powers-[1.5,2.,1.]))<.001
assert A[-1,2]/A[-1,1]>10000
print('PASS fold cost from direct mass integration and transport cancellation, unsigned kernel loses a power')

"""Stress the scaled double pole against narrow L2 dual inputs.
Integrate the absolute time-inversion majorant, including its supremum
over transverse coefficients within the proof bound. A wrong first
correction in the repeated shift is measured against the same norm."""
import numpy as np
from scipy.signal import fftconvolve
def calculate(e,order,broken=False):
    d=e**3
    L=e**order
    N=int(np.ceil(2/e))*24
    mesh=1/24
    n=np.arange(-N,N+1)*mesh
    # The scaled detuning n uses physical units d*n. A packet of
    # width eps^2 in physical frequency has scaled width 1/eps.
    g=np.exp(-.5*(e*n)**2)
    g/=np.sqrt(mesh*(g@g))
    peak=e if broken else L
    t=d*n
    pole=d**1.5*(peak+abs(t))/L/(t*t+d*d/4)
    out=mesh*fftconvolve(g,pole)
    norm=np.sqrt(d*mesh*(out@out))
    derivative=d**2.5*(peak+abs(t))/L*2/(t*t+d*d/4)**1.5
    grad=mesh*fftconvolve(g,derivative)
    return norm,np.sqrt(d*mesh*(grad@grad))
for order in [0,1,2]:
    vals=np.array([calculate(e,order) for e in [.04,.01,.0025,.000625]])
    print("order %d max norm %.4f max scaled derivative %.4f final norm %.4f"%
          (order,max(vals[:,0]),max(vals[:,1]),vals[-1,0]))
    assert max(vals[:,0])<7 and max(vals[:,1])<18
    assert abs(vals[-1,0]-2*np.pi)<.02
bad=[calculate(e,2,True)[0] for e in [.01,.0025,.000625]]
print("incorrect trace at order two, growth %.4f"%(bad[-1]/bad[0]))
assert bad[-1]>14*bad[0]
print("PASS three normalized double poles and uncancelled first-order trace control")

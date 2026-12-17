"""Two-time action comparison on a pulse with either time orientation.
Near one endpoint the wrong weight can vanish despite a finite angle change.
"""
import numpy as np
from scipy.integrate import quad
def bump(x):return np.exp(-1/(x*(1-x))) if 0<x<1 else 0.
for T in (32.,128.,512.,2048.):
    impulse=quad(bump,0.,1.,epsabs=1.e-13)[0]
    # H(I)=I^2/2. A positive action kick of size 1/T during the first unit.
    def action(t):
        return quad(bump,0.,min(1.,t),epsabs=1.e-13)[0]/(impulse*T)
    angle=quad(action,0,T,points=[1.])[0]
    right=quad(lambda x:(T-x)*bump(x)/T,0.,1.)[0]/impulse
    left=quad(lambda x:x*bump(x)/T,0.,1.)[0]/impulse
    back=action(T)*T-angle
    print('T %4d forward %.8f backward %.8f'%(T,angle,back))
    assert abs(angle-right)<1.e-9 and abs(back-left)<1.e-9 and angle/left>T
# A mode on a compact frequency interval loses its compact modulus even on an exact phase sequence.
for n in [13,421,4301]:
    t=2*np.pi*n
    I=.55
    step=np.pi/t
    jump=abs(np.exp(1j*t*I)-np.exp(1j*t*(I+step)))
    def plateau(u):return .55+max(0.,abs(u-.55)-.07)**2
    flat=abs(np.exp(1j*t*plateau(I))-np.exp(1j*t*plateau(I+step)))
    assert abs(jump-2)<1.e-10 and flat==0
print('PASS endpoint weights by orbit integration and phase separation, wrong endpoint and flat controls fail')

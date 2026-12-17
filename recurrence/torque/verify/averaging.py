"""Time-angle cancellation under exact resonance, including deliberately bad models."""
import numpy as np
from scipy.special import roots_legendre
x,w=roots_legendre(820)
E=-.31+.045*x
f=(-2*E)**1.5
def moment(T,om):
    # concentration about the middle observation with arbitrary temporal carrier
    y=np.arange(1800)/1800-.5
    A=np.exp(1j*T*y[:,None]*(om[None,:]-.41))@(w*.5)
    return np.sqrt(np.mean(abs(A)**2)),max(abs(A))
length=[]
for T in (128,512,2048,8192):
    value,peak=moment(T,f)
    bad,_=moment(T,np.full_like(f,.41))
    narrow,_=moment(T,(-2*(-.31+x/T))**1.5)
    print(f'T {T:4d} rms {value:.5f} peak {peak:.5f} flat {bad:.5f} collapsing width {narrow:.5f}')
    assert abs(peak-1)<1.e-10 and abs(bad-1)<1.e-10 and narrow>.8
    length.append(value)
assert 7.5<length[0]/length[-1]<8.1
print('PASS strong time averages with nondecaying focus and two failed mixing controls')

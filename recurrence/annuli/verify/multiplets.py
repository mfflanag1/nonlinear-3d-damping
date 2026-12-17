"""Recover plane frequency weights from rotations of actual spherical harmonics."""
import numpy as np
from scipy.special import sph_harm_y, eval_legendre, roots_legendre
pi=np.pi
for h in (2,7,16,39,64):
    mu,w=roots_legendre(2*h+6)
    grid=4*h+8
    t=2*pi*np.arange(grid)[None,:]/grid
    x=mu[:,None]*np.cos(t)
    y=np.broadcast_to(np.sin(t),x.shape)
    z=-np.sqrt(1-mu[:,None]**2)*np.cos(t)
    theta,phi=np.arccos(z),np.arctan2(y,x)
    # Last Euler angle multiplies the answer by a unit phase for fixed m.
    target=np.fft.fft(eval_legendre(h,np.cos(t[0]))).real/grid
    mx=0.
    for m in (0,1,h//2,h):
        f=np.sqrt(4*pi)*sph_harm_y(h,m,theta,phi)
        c=np.fft.fft(f,axis=1)/grid
        calc=(w/2)@abs(c)**2
        mx=max(mx,np.max(abs(calc-target)))
        assert abs(sum(calc)-1)<2.e-11
    # Equal weights even on the permitted parity indices are incorrect.
    p=np.rint(np.fft.fftfreq(grid)*grid).astype(int)
    uniform=((abs(p)<=h)&((p-h)%2==0))/(h+1)
    control=sum(abs(calc-uniform))
    print(f"degree {h:2d} m-test error {mx:.2e} endpoint {calc[h]:.7f} false uniform L1 {control:.5f}")
    assert mx<3.e-11 and control>.15
print("PASS spherical averages, plane coefficient normalization and nonuniform weights")

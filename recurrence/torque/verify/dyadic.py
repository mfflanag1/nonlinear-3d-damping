"""Torque symbol with physical weights, and dyadic halo estimates."""
import numpy as np
from scipy.special import gammaln
def u(d):
    return np.exp(gammaln(2*d+1)-2*gammaln(d+1)-d*np.log(4.))
for e in (.21,.62):
    tab=[]
    for l in (16,64,256,1024,4096):
        p=np.arange(0,l+1,2)
        phi=np.arange(8*l)*2*np.pi/(8*l)
        r=(1+e)/(1+e*np.cos(phi))
        # Integrate on the physical clock. Normalization is the mean of r^2.
        s=np.fft.rfft(r**(-l-1)*r**2).real[p]/np.sum(r**2)
        Ysq=(2*l+1)*u((l+p)//2)*u((l-p)//2)
        sym=2*np.sum(Ysq*(p*s)**2)
        lower=np.sqrt(Ysq[1])*2*s[1]
        assert abs(s[-1])<1.e-12 and lower>0.
        tab.append((sym/l**.5,lower*l**.5,sym))
    print(f'e {e:.2f} scaled sum and scaled p=2 lower coefficient',
          *(f'{a:.5f}/{b:.5f}' for a,b,_ in tab))
    assert abs(tab[-1][0]/tab[-2][0]-1)<.02
    assert abs(tab[-1][1]/tab[-2][1]-1)<.04
    assert tab[-1][2]>10*tab[0][2]  # an O(1) surrogate misses the growth
# Evaluate the dyadic sum with the tail probability saturated in each shell.
# Keep one copy per threshold, not an assumed probability law.
control=[]
for m in (2,5,10,20,35):
    A=2.**m
    K=2.**np.arange(0.,6*m)
    mass=np.minimum(1.,A*A/K)
    right=sum(K**(1/3)*mass**(2/3))/A**(2/3)
    loose=sum(K**(1/3))/A**(2/3)
    control.append(loose)
    print(f'log2(A) {m} normalized geometric sum {right:.5f} discarded tail bound {loose:.2g}')
    assert 4<right<10
assert control[-1]>1.e10*control[0]
print('PASS physical symbol, harmonic scaling and dyadic mass control')

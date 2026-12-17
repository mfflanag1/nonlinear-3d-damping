"""Test the equatorial fraction using real rotations and direct Fourier
coefficients of a zonal harmonic. Check the power balance with rationals."""
import numpy as np
from fractions import Fraction as Q
from scipy.special import eval_legendre
from math import comb
for N in [4,8,16,32]:
    l=2*N
    x,w=np.polynomial.legendre.leggauss(l+3)
    t=np.arange(4*l+4)*2*np.pi/(4*l+4)
    sig=eval_legendre(l,np.sqrt(1-x*x)[:,None]*np.cos(t))
    p=(w/2)@abs(np.fft.fft(sig,axis=1)/len(t))**2*(2*l+1)
    orders=np.arange(-2,3)
    val=sum(p[m] for m in orders)
    exact=sum(comb(l-m,(l-m)//2)*comb(l+m,(l+m)//2)/4**l
              for m in range(-2,3,2))
    print("N %d fraction %.8f  N*f %.5f   err %.3g   drop fraction %.4f" %
          (N,val,N*val,abs(val-exact),abs(1-val)))
    assert abs(val-exact)<1.e-12 and .8<N*val<1.1 and abs(1-val)>.5
theta=Q(1,4)
freq=Q(3,10)
eps=Q(1,3)
def margin(tail):
    b=Q(1,2)+theta
    # Terms after absorbing N Z^2 and taking Young on the mixed term.
    squared=min(2,eps+2*b-freq,eps+tail+b,2*(eps+tail),eps+1+theta)
    size=min(squared/2,eps+min(b,squared/2)-freq,eps+tail)
    return 1+theta+size-2
print("margin",margin(freq*Q(3,2)),"without equatorial gain",margin(freq))
assert margin(freq*Q(3,2))==Q(1,60) and margin(freq)<0
print("PASS spherical restriction and exact gain, crude angular tail misses target")

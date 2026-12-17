"""Resolve sub-pulse timing shifts at a cusp in the allowed frequency modulus."""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=100
q=mp.mpf(2)/3
def clock_extent(n, exponent):
    N=mp.mpf(2)**n
    width=N**(-mp.mpf(49)/100)
    block=2**(n//20)
    # Frequency is 1 + .2 (s/N)^exponent with time from entry s.
    # Use the first block after the cusp and an interior integer.
    i=block//2
    def offset(s):
        return s*(s/N)**exponent/(5*(1+exponent))
    root=mp.findroot(lambda s:s-i+offset(s),(i-1,i))
    shift=i-root
    assert 0<shift<1
    # Test a smooth reading of size width^2 and derivative at most width.
    timing=N*width**2*abs(mp.sin(shift/width))
    return shift,timing
rows=[]
for n in (80,120,160,200):
    shift,reading=clock_extent(n,q)
    _,rough=clock_extent(n,mp.mpf('.58'))
    rows.append((shift,reading,rough))
    print(f"N=2^{n:3d}  time shift={mp.nstr(shift,6)}  N times reading loss={mp.nstr(reading,7)}"
          f"  rougher clock={mp.nstr(rough,6)}")
rates=[-mp.log(v/u,2)/40 for u,v in zip(rows[-2],rows[-1])]
assert abs(rates[0]-mp.mpf(7)/12)<1e-25
assert abs(rates[1]-mp.mpf(11)/150)<1e-8
assert rates[2]<0
# Normalization removes the leading speed factor. Taylor errors sum quadratically.
def G(E):
    return (2*(1+E))**mp.mpf('1.5')/6
def transformed(n):
    # Unit macroscopic energy displacement, changing speed across the traversal.
    e=mp.mpf("-.6")
    step=mp.mpf(".55")/n
    weighted=0
    for _ in range(n):
        weighted+=mp.sqrt(2*(1+e))*step/2
        e+=step
    actual=G(e)-G(mp.mpf("-.6"))
    return abs(weighted-actual),abs(mp.mpf(".55")-actual)
first,bad=transformed(200)
second,_=transformed(400)
assert 1.99<first/second<2.01 and bad>.1
assert 1-2*F(49,100)-F(1,20)<0
print("PASS continuous phase sampling, rough-clock control, speed primitive and endpoint power")

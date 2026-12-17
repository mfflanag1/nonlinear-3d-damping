"""Direct evaluation of train size in time and in angle, including wrong sign choices."""
import numpy as np
from scipy.signal import fftconvolve

p=q=np.ones(1)
x,y=np.sqrt(.75),.5
z=np.exp(1j*(np.linspace(-np.pi,np.pi,4099)+.00018))
dt=1./40.
def pulse(t):
    return np.exp(-.077*t*t)*np.cos(4.15*t)
t=np.arange(-28.,28.,dt)
f=pulse(t)
for j in range(11):
    n=2**j
    if j in (2,5,8,10):
        signals=[]
        values=[]
        for a in (p,q):
            comb=np.zeros(80*(n-1)+1)
            comb[::80]=a
            signals.append(fftconvolve(f,comb))
            values.append(np.polynomial.polynomial.polyval(z,a))
        vals=np.abs(np.array(values))**2
        norms=np.sum(np.array(signals)**2,axis=1)/(f@f)
        mx=np.max(np.abs(signals))/(x**j)
        # A changed coefficient and an unsigned sum should both be detectable.
        wrong=p.copy()
        wrong[np.argmax(abs(wrong))]*=-1
        alt=np.abs(np.polynomial.polynomial.polyval(z,wrong))**2
        defect=np.max(np.abs(vals.sum(axis=0)-2))
        assert defect<5e-12 and np.max(np.abs(alt+vals[1]-2))>.020
        assert vals.max()<=2+1e-11 and sum(abs(p))>1.2
        assert abs(norms.sum()-2)<1e-12 and max(norms)>.99999 and mx<4
        print(f"n={n:4d} circle defect={defect:.1e} better L2^2={max(norms):.6f} peak/maxcoeff={mx:.4f} unsigned at 1={sum(abs(p)):.2f}")
    p,q=np.r_[x*p,y*q],np.r_[y*p,-x*q]
# Compare sorted coefficient norms to an equal-amplitude control at large depths.
from math import comb, log, exp
for depth in (10,100,1000,2000):
    count=0
    size=0.
    for k in range(depth,-1,-1):
        count+=comb(depth,k)
        size=max(size,exp(.5*log(count)+k*log(x)+(depth-k)*log(y)))
    assert size*depth**.25<1.5
    if depth>=100:
        assert size<.5
    print(f"levels={depth} scaled weak norm={size*depth**.25:.4f} equal-weight control={depth**.25:.4f}")
print("PASS direct train measurements, complementary energy and changed-coefficient and unsigned controls")

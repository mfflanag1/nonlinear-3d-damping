"""Continuous frequency integral including the saturation of the imaginary
part. Integrate each half-cell on a sinh mesh centered at the true pole."""
import numpy as np
from osc import Model
from numpy.polynomial.legendre import leggauss
x,w=leggauss(56)
m=Model(1.5)
def test(S,j,p,bad=False):
    width=lambda l:np.minimum(1.,(1+abs(l))**1.5/(S*(1 if bad else j)))
    total=0.
    for n in range(int(np.ceil(np.sqrt(S)*p/(2*np.pi)))+1):
        l0=2*np.pi*n/p
        scale=width(l0)/p
        for sign in [-1,1]:
            if sign<0 and not n: continue
            beg=max(0.,(l0-np.sqrt(S)) if sign<0 else 0.)
            end=min(np.pi/p,(np.sqrt(S)-l0) if sign>0 else np.pi/p)
            if end<=beg: continue
            l,r=np.arcsinh(np.array([beg,end])/scale)
            a=(l+r)/2+(r-l)*x/2
            shift=scale*np.sinh(a)
            d=width(l0+sign*shift)+p*shift
            total+=np.dot(w,scale*np.cosh(a)/d**2)*(r-l)/2
    return total/(np.pi*S*j)
print(" S      j         p(a,c)    adapted   unweighted")
ratios=[]
for h in (3,5,7,9):
    S=4**h
    for j in (1/np.sqrt(S),S**(-.25),.45):
        c=8.5
        from scipy.optimize import brentq
        a=brentq(lambda a:2*m.Eder(a,c)[0]*a-m.B(a)-j*j,0.,2.)
        p=m.period(a,c)[0]
        v,f=test(S,j,p),test(S,j,p,True)
        ratios.append([v,f])
        print(f"{S:6d} {j:.7f} {p:.6f}  {v:.6f}  {f:.6f}")
good,bad=np.asarray(ratios).T
assert max(good)/min(good)<5 and bad[-3]>100*good[-3]
print("PASS angular weight compensates the radial edge, uniform-width control diverges on this sample")

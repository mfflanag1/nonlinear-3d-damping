"""Short block diagnostic. A single x Fourier mode on a periodic box
for two free shear maps gives a matrix from time to particle velocity.
Vary time samples and test operator norms over a frequency grid."""
import numpy as np
from numpy.linalg import norm
n=192
t=(np.arange(n)+.5)/n
v=((np.arange(384)+.5)/384-.5)*2
fqs=[1,4,16,32,64,128,256,384]
def mat(k,h):
    return np.exp(1j*k*(v[:,None]*t[None,:]*(1+h)+h*t[None,:]**2))/np.sqrt(n*len(v))
base={k:mat(k,0.) for k in fqs}
s=[norm(b,2) for b in base.values()]
print("free averaging norms",*(("%.5f"%p) for p in s))
# The continuous Fourier bound is sqrt(pi/k), check all large modes.
assert max(abs(s[i]*np.sqrt(k/np.pi)-1.) for i,k in enumerate(fqs) if k>=16)<.02
assert s[-1]<.12 and s[0]>.9
def defect(h):
    return max(norm(mat(k,h)-base[k],2) for k in fqs)
data=[defect(h) for h in [.04,.01,.0025,.000625]]
print("mixed operator errors",*(("%.5f"%p) for p in data))
assert all(a>b for a,b in zip(data,data[1:])) and data[-1]<.1
# Without velocity separation, a short average can preserve a translated
# high frequency input even as displacement goes to zero.
for h in [.1,.05,.025,.0125]:
    k=round(np.pi/h)
    bad=norm((np.exp(1j*k*h)-1)*np.ones_like(t))/np.sqrt(n)
    assert bad>1.99
print("no shear control %.6f"%bad)
print("PASS mixed short averages on a finite Fourier grid and no-shear control")

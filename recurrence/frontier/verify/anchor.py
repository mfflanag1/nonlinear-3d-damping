"""A temporal endpoint leakage test with Fourier data disjoint from the window.
The fixed-time primitive and the averaged primitive scale differently.
"""
import numpy as np
from scipy.special import sici
from numpy.polynomial.legendre import leggauss
q,w=leggauss(88)
# F supported in [3D,4D], normalized in L2. The time domain input is
# (exp(-i3Dt)-exp(-i4Dt))/(2 pi i sqrt(D)t). The band is [-D,D].
def norms(D):
    a,b=(3-q)*D,(4-q)*D
    # The time-zero primitive and the full time norm of the primitive.
    fixed=np.sqrt(w@np.log(b/a)**2)/(2*np.pi)
    whole=np.sqrt(w@(1/a-1/b)/(2*np.pi))
    # Independent finite-anchor quadrature of the inverse frequency kernel.
    t=np.linspace(0,1,int(36*D)+1)[1:]
    def mag(x):
        si,ci=sici(np.outer(x,t))
        return ci-1j*si
    powers=w@abs(mag(b)-mag(a))**2/(2*np.pi)**2
    avg=np.sqrt((powers.sum()-.5*powers[-1]+.5*fixed**2)*2/len(t))
    return np.array([fixed,avg,whole])
rows=[]
for D in (8,16,32,64,128):
    z=norms(D)
    print('radius %3d sharp-anchor %.7f averaged %.7f Plancherel %.7f'%(D,*z))
    rows.append(z)
tail=np.log2(rows[-2]/rows[-1])
assert abs(tail[0])<1.e-12 and abs(tail[1]-.5)<.02 and abs(tail[2]-.5)<1.e-10
assert max(r[1]/r[2] for r in rows)<=1. and rows[-1][1]/rows[-1][2]>.995
print('PASS averaged anchor has the half-power gain, a fixed sharp anchor fails')

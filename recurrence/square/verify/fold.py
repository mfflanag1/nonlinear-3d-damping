"""Compare derivative resolvent estimates at simple and degenerate levels.
Dropping the actual frequency gradient yields a spurious loss at folds."""
import numpy as np
from scipy.integrate import quad

def norms(k,y):
    def average(m):
        def f(u):
            return (k*u**(k-1))**m/(u**(2*k)+y*y)**2
        z=quad(f,0,1,points=[y**(1/k)],epsrel=2e-11)[0]
        return 2*y**3*z
    full=average(2)
    wrong=average(0)
    def P(v):
        return .5*(y*v/(y*y+v*v)+np.arctan(v/y))
    corr=0. if k==1 else 2*quad(lambda u:k*(k-1)*u**(k-2)*P(u**k),0,1,
                                 epsabs=1e-12,epsrel=2e-13)[0]
    return full,wrong,abs(full-2*k*P(1)+corr)
for k in [1,2,3,6]:
    data=np.array([norms(k,10.**(-i)) for i in range(1,6)])
    print("order %d  largest normalized cost %.6f  unweighted last %.6g  IBP error %.3g" %
          (k,max(data[:,0]),data[-1,1],max(data[:,2])))
    assert data[:,0].max()<5 and data[:,2].max()<1.e-9
    if k>1:
        assert data[-1,1]>40*data[0,1] and data[-1,0]<.1*data[0,0]
print("PASS derivative gain at regular and stationary frequencies")

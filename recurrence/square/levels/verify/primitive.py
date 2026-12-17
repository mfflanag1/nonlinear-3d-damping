"""Weighted restriction at a degenerate level. Compare the integral
with the divergence identity including the fixed-frequency derivative."""
from scipy.integrate import quad
from scipy.special import erf
import numpy as np
def run(p,d):
    # Transform of exp(-s^2/2) times a spatial bump and exp(i*2*I*s).
    def parts(r):
        g=(1-r*r)**3
        gp=-6*r*(1-r*r)**2
        freq=r**p
        first=p*r**(p-1)
        second=p*(p-1)*r**(p-2)
        t=freq/d+2*r
        H=np.sqrt(np.pi)*.5*(1+erf(t))
        w=np.exp(-t*t)
        return (first**2*w*g*g,-d*second*H*g*g,
                -d*first*(2*g*gp*H+g*g*w*2),g*g*w)
    points=[q*d**(1/p) for q in [-6,-3,-2,-1,0,1,2,3,6] if abs(q)*d**(1/p)<1]
    a,b,c,u=[quad(lambda r:parts(r)[i],-1,1,points=points,epsabs=1.e-15,epsrel=2.e-13)[0] for i in range(4)]
    assert abs(a-b-c)<2.e-13*max(1.,a) and a>0,(p,d,a,b,c)
    return a/d,abs(c)/a,u/d
for p in [2,3,6]:
    m=np.array([run(p,d) for d in [1.e-2,1.e-3,1.e-4,1.e-5,1.e-6]])
    print("power %d weighted/d %.5g to %.5g missing partial max %.4g unweighted growth %.2f"%
          (p,m[0,0],m[-1,0],max(m[:,1]),m[-1,2]/m[0,2]))
    assert max(m[:,1])>.1 and m[-1,2]>20*m[0,2] and m[0,0]>8*m[-1,0]
print("PASS critical levels through order six, dropping the frequency gradient loses the bound")

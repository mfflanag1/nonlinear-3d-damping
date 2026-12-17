"""Central model in normalized angular units. The reference table fixes
the initial coefficients, independently of the optimizer used to find it.
"""
import numpy as np
from scipy.special import eval_legendre
from maps import Trial, Map, eta, T
from adjust import Adjust, diag
from scipy.optimize import brentq
from functools import lru_cache


def central(L=12.):
    r=np.array([1.,2.,L])
    j=r**2
    @lru_cache(None)
    def K(l):
        a,d=r[:,None],r[None,:]
        return (eval_legendre(l,0.)**2/(2*l+1)*
                np.minimum(a,d)**l/np.maximum(a,d)**(l+1))
    def weights(a):
        return np.array([-1.,2*a,(1-32*a)/L**4])
    def mismatch(a):
        t=np.linalg.eigvals(K(2)*weights(a))
        return t.min()+t.max()
    b=weights(brentq(mismatch,.9,1.1))
    e,v=np.linalg.eig(K(2)*b)
    x,y=v[:,e.argmax()],v[:,e.argmin()]
    return K,b,j,e.max(),x/x[1],y/y[0],np.eye(3)


def two(c):
    # Methods shared with the finite-width test. Set the two active
    # populations to q_i=j_i |b_i| u_i in units j_1=|b_1|=1.
    K,b,j,lam,x,y,_=central()
    c.lam=np.sqrt(31/32)/20
    c.j=np.array([1.,4.])
    c.b=np.array([-1.,2.])
    c.denom=1/c.j[None,:]
    c.kernels=np.array([-K(l)[:2,:2]/c.lam if l%2==0 else np.zeros((2,2)) for l in c.l])
    c.c=0
    c.seed=np.zeros((len(c.l),2))
    return c

if __name__=="__main__":
    c=Trial(6,data=central())
    q,h,r,s=Adjust(c).fit(steps=20)
    print('fit',diag(c,h))
    print('seed',diag(c,c.integrate(c.seed)))
    print([(m,l,a[:2]/[1,8]) for (m,l),a in zip(c.basis,q) if m>=0])
    for N in [8,12,16,20,24]:
        A=two(Trial(N,data=central()))
        A.seed[:len(q)]=q[:,:2]
        h=A.integrate(A.seed,rtol=3.e-13)
        print('full',N,diag(A,h))
        print('tail',np.linalg.norm(h.y[:,-1].reshape(A.seed.shape)[A.l>=N-1]/[1,8]))
        A.status(h,A.seed)

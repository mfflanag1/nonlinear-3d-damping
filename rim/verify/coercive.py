"""Test radial flux identity and virial normalization on actual stars.
The LHS uses the transport derivative. The RHS uses the radial mass
and the local Lane-Emden density. No period integral is used.
"""
from scipy.special import roots_jacobi,roots_legendre
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.interpolate import CubicHermiteSpline
def run(k):
    def rhs(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**(k+1.5)]
    a=1.e-6
    def zero(r,y):return y[0]
    zero.terminal=True
    sol=solve_ivp(rhs,[a,3000],[1-a*a/6,-a/3],events=zero,dense_output=True,
                  rtol=3.e-14,atol=3.e-16,method="DOP853")
    R=sol.t_events[0][0]
    M=-sol.sol(R)[1]*R**2
    x=R*np.linspace(0,1,18001)**1.35
    value,grad=sol.sol(np.maximum(a,x))
    value[0],grad[0],value[-1]=1.,0.,0.
    Y=CubicHermiteSpline(x/R,value*R/M,grad*R**2/M)
    dY=Y.derivative()

    r,wr=roots_legendre(780)
    t,wt=roots_jacobi(120,k-1,.5)
    c,wc=roots_legendre(10)
    r=(r[:,None,None]+1)/2
    t=(t[None,:,None]+1)/2
    c=c[None,None,:]
    y=Y(r)
    mass=-r*r*dY(r)
    dens=R**2*(M/R)**(k+.5)*y**(k+1.5)
    speed2=2*y*t
    ell=r**2*speed2*(1-c*c)
    # compact regular invariant multiplier is unnecessary for this identity
    B=(.3+ell)*(1+y*(1-t))**(-1)
    W=wr[:,None,None]*wt[None,:,None]*wc[None,None,:]*r**2*y**(k+.5)*B**2
    A2=r**2*speed2*c**2
    left=np.sum(W*(speed2-mass/r)**2)
    right=np.sum(W*A2*(dens+mass/r**3))
    dropped=np.sum(W*A2*dens)
    J=(1+np.dot(wr,(mass/r).ravel()**2)/2)/2
    print("k %.3f flux error %+.3g ratio %.7f virial error %+.3g"%
          (k,left/right-1,left/dropped,J*(3.5-k)/3-1))
    assert abs(left/right-1)<3.e-7 and left/dropped>4/3
    assert abs(J*(3.5-k)/3-1)<3.e-7
for k in (1.01,1.5,2,2.75,3.25,3.46):run(k)
print("PASS invariant flux identity, omitted term control and stellar energies.")

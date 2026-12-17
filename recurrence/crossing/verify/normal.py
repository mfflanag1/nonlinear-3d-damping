"""Split a double unit pair by a symplectic coupling, then test the finite-order divisors."""
import numpy as np
from scipy.linalg import block_diag, expm

alpha=.067
def rot(t):
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
J=block_diag(rot(-np.pi/2),rot(-np.pi/2))
J[np.abs(J)<1.e-12]=0.
D=np.diag([1.,-1.])
C=np.block([[np.zeros((2,2)),D],[D,np.zeros((2,2))]])
def check(A):
    assert np.linalg.norm(A.T@J@A-J)<1.e-12
    Q=J@(A-np.linalg.inv(A))
    assert np.linalg.norm(Q-Q.T)<1.e-12
    assert np.linalg.norm(A.T@Q@A-Q)<1.e-12
    return np.linalg.eigvalsh(Q),np.linalg.eigvals(A)


perturb=expm(.0004*J@C)
Q,w=check(perturb@block_diag(rot(alpha+.0001),rot(alpha-.0001)))
assert min(Q)>.1 and np.max(abs(abs(w)-1.))<1.e-13
angles=np.sort(np.angle(w)[np.angle(w)>0])
ctrl,cv=check(perturb@block_diag(rot(alpha),rot(-alpha)))
assert ctrl[0]<0<ctrl[-1] and max(abs(cv))>1.0003
print(f"definite form minimum {min(Q):.5f}, split angles {angles[0]:.7f} and {angles[1]:.7f}, "
      f"opposite pair spectral radius {max(abs(cv)):.7f}")

# Enumerate monomials of total degree 3 through 8.
def exponents(degree,n):
    if n==1:
        yield (degree,)
    else:
        for j in range(degree+1):
            for xs in exponents(degree-j,n-1):
                yield (j,)+xs


def divisors(phi):
    keep=[]
    div=[]
    for d in range(3,9):
        for a,b,c,e,f,g in exponents(d,6):
            m=np.exp(.17*(b-a)+1j*((c-f)*phi[0]+(e-g)*phi[1]))
            if a==b and c+e==f+g: keep.append(abs(m-1))
            else: div.append(abs(m-1))
    return keep,div


keep,div=divisors(angles)
assert min(div)>.06 and 0.<max(keep)<.002
assert min(divisors([alpha,-alpha])[1])<1.e-13
print(f"{len(div)} eliminated monomials, min divisor {min(div):.6f}, {len(keep)} retained")
# Exact nonlinear Hamiltonian kick conjugated against a quadratic normalizing map.
# Use a cubic Hamiltonian on the full six-dimensional real space.
from scipy.integrate import solve_ivp
from math import factorial
L=block_diag(np.diag([np.exp(-.17),np.exp(.17)]),rot(angles[0]),rot(angles[1]))
J=block_diag(J[:2,:2],J)
b=np.array([.2,.31,.21,-.42,.25,.37])
# Real cubic P=(b.X)^3/3 in complex coordinates z=q+ip.
bc=np.r_[b[:2],(b[2::2]-1j*b[3::2])/2,(b[2::2]+1j*b[3::2])/2]
powers=np.asarray(list(exponents(3,6)))
coeff=[]
for a0,b0,c0,e0,f0,g0 in powers:
    m=np.exp(.17*(b0-a0)+1j*((c0-f0)*angles[0]+(e0-g0)*angles[1]))
    ind=(a0,b0,c0,e0,f0,g0)
    coeff.append(2*np.prod([x**n/factorial(n) for x,n in zip(bc,ind)])/(m-1))
coeff=np.asarray(coeff)
def field(t,X):
    z=X[2::2]+1j*X[3::2]
    y=np.r_[X[:2],z,z.conj()]
    d=[]
    for i in range(6):
        r=powers[:,i]>0
        p=powers[r].copy()
        p[:,i]-=1
        d.append(np.sum(coeff[r]*powers[r,i]*np.prod(y**p,axis=1)))
    d=np.array(d)
    grad=np.r_[d[:2],d[2]+d[4],1j*(d[2]-d[4]),d[3]+d[5],1j*(d[3]-d[5])]
    assert max(abs(grad.imag))<1.e-10
    return J@grad.real


def change(x,t):
    step=solve_ivp(field,(0,t),x,method="DOP853",rtol=1.e-12,atol=1.e-15)
    assert step.success
    return step.y[:,-1]


def gap(h,sg):
    x=h*np.array([.7,.3,.2,-.6,.9,.4])
    y=change(x,sg)
    new=L@(y+J@b*(b@y)**2)
    return np.linalg.norm(change(new,-sg)-L@x)
orders=[np.log2(gap(.004,s)/gap(.002,s)) for s in (1.,-1.)]
assert abs(orders[0]-3)<.05 and abs(orders[1]-2)<.05
print(f"empirical order after conjugacy {orders[0]:.5f}, reversed generator {orders[1]:.5f}")
print("PASS definite pair splitting, finite-order divisors and a full cubic Hamiltonian")

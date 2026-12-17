"""Independent action-angle transport differentiation. Exact time derivative
of the perturbed density on the left. Strip quadrature of the tests on the
right. The polynomial oscillator is a manufactured Hamiltonian, not a star."""
import numpy as np
from numpy.polynomial.legendre import leggauss

eps=.04
clock=1.093
m=2
z=2.98+.14j
def evaluate(nx,na,ny):
    x,q=leggauss(nx)
    u,v=leggauss(ny)
    I=.48+.36*x[:,None]
    th=(2*np.pi/na)*np.arange(na)[None,:]
    weight=.36*q[:,None]/na
    # E=I+.5*I**2, f*=e0-E and e(y)=e0-y
    O=1+I
    E=I+.5*I**2
    fs=2-E
    shape=(1-x[:,None]**2)**4
    da=-8*x[:,None]*(1-x[:,None]**2)**3/.36
    phase=m*th+.7*I
    g=shape*np.sin(phase)
    dg=da*np.sin(phase)+.7*shape*np.cos(phase)
    gt=m*shape*np.cos(phase)
    f=fs+eps*g
    # total Hamiltonian E+eps L, angular derivative w.r.t. theta
    Lt=-.69*I*np.sin(th-.7)-.6*np.sin(3*th)-.58*np.sin(2*th+.9)
    LI=.69*np.cos(th-.7)
    # direct Eulerian time derivative of f at t=0
    df=-clock*((O+eps*LI)*eps*gt-eps*Lt*(-O+eps*dg))
    V=(1+.5*I**2)*np.exp(1j*m*th)
    def test(y,material):
        if material:
            oy=np.sqrt(1+2*(2-y))
            nu=O/oy
            nuI=1/oy
        else:
            nu=1.
            nuI=0.
        den=m*O-z.conjugate()*nu
        A=V/den
        AI=A*(I/(1+.5*I**2)-(m-z.conjugate()*nuI)/den)
        BA=(1j*m*A*LI-AI*Lt)
        return A.conjugate(),BA.conjugate(),nu
    A0,B0,_=test(f,False)
    def avg(Y):
        return np.sum(Y*weight)
    left=avg(df*(test(f,True)[0]-A0))/eps
    J=K=Q=0j
    for a,b in zip(u,v):
        y=fs+.5*(1+a)*eps*g
        A,B,nu=test(y,True)
        factor=.5*b*g
        J+=avg(factor*(A-A0))
        K+=avg(factor*(nu-1)*A)
        Q+=avg(eps*factor*(B-B0))
    rhs=clock*(-1j*z*(J+K)+Q)
    return left,rhs,np.abs([1j*clock*z*K,clock*Q,clock*(z-z.conjugate())*(J+K)])/abs(left)
for N in (36,66,96):
    lhs,rhs,controls=evaluate(N,2*N,16)
    print(f"n={N} lhs={lhs:.8g} rhs={rhs:.8g} relative error={abs(lhs-rhs)/abs(lhs):.3g}")
print("relative error dropping detuning, dropping acceleration, or conjugating z")
print(*(f"{x:.6f}" for x in controls))
assert abs(lhs-rhs)<1e-9*abs(lhs) and min(controls)>.005
print("PASS oriented material integral with a changing clock and nonzero forcing")

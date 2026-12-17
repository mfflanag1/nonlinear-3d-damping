"""Crossing matrix in a reversible Hamiltonian with a known orbit.
The planar coordinates have rotation symmetry, the third a tunable
coupling. This is a test of the method, not a discretized star."""
import numpy as np
from scipy.integrate import solve_ivp

# V = -|x|^2/2 + (x1^2+x2^2)^2/4 + x3^4/4 + c*(x1^2+x2^2)*x3^2/2.
# Central orbit is x1=sqrt(2) sech(t), other coordinates zero.
def test(c,L):
    W=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
    R=np.diag([1.]*3+[-1.]*3)
    basis=np.array([[1.,-.4,.1],[.3,.8,-.3],[-.5,.4,1.2]])
    y0=np.vstack([basis,basis])*np.exp(-L)
    def rhs(t,y):
        z=y.reshape(6,3)
        f=1.-2.*np.array([3.,1.,c])/np.cosh(t)**2
        return np.vstack([z[3:],f[:,None]*z[:3]]).ravel()
    sol=solve_ivp(rhs,[-L,L],y0.ravel(),t_eval=[0.,L],method='DOP853',
                  rtol=2e-12,atol=2e-16,max_step=.16)
    assert sol.success
    mid,end=sol.y.T.reshape(2,6,3)
    mat=mid.T@W@R@mid
    outgoing=.5*np.exp(-L)*(end[:3]+end[3:])
    pred=np.linalg.solve(basis.T,-.5*mat.T)
    defect=np.linalg.norm(pred-outgoing)
    bad=np.linalg.norm(outgoing-np.linalg.solve(basis.T,-.5*(mid.T@W@mid).T))
    sig=np.linalg.svd(mat,compute_uv=False)
    print('coupling %.2f horizon %d singular values'% (c,L),
          ' '.join('%.3g'%s for s in sig),
          'future error %.2g no reflection %.3g'%(defect,bad))
    assert defect<5.e-10 and np.linalg.norm(mat-mat.T)<1.e-12
    if c==.35:
        assert bad>.12 and sig[0]>.1 and sig[1]<1.e-7
    else:
        assert sig[0]<1e-7 and np.linalg.norm(outgoing)<1.e-7

for c in [.35,1.]:
    for L in [7.,11.]:
        test(c,L)

# Independent nonlinear check. Launch from a remote past point
# and record the transverse exit after the first turning point.
def second(eta):
    L=8.
    a=np.sqrt(2)/np.cosh(L)
    u=eta*np.exp(-L)
    def rhs(t,y):
        x,z,v,w=y
        return [v,w,x*(1-x*x-.35*z*z),z*(1-z*z-.35*x*x)]
    def stop(t,y): return y[1]-.25
    stop.direction=1
    stop.terminal=True
    sol=solve_ivp(rhs,[-L,25],[a,u,a*np.tanh(L),u],events=stop,dense_output=True,
                  method='DOP853',rtol=1e-12,atol=1e-16,max_step=.08)
    assert sol.status==1
    T=sol.t_events[0][0]
    trough=np.linalg.norm(sol.sol(T/2)[:2])
    print('seed %.1e exit %.5f shifted time %.5f midpoint %.4g'%
          (eta,T,T+np.log(eta),trough))
    assert sol.sol(0)[0]>1.4
    return T+np.log(eta),trough
out=np.array([second(h) for h in [1e-2,1e-3,1e-4,1e-5]])
assert np.ptp(out[:,0])<.01 and out[-1,1]<.02 and out[0,1]>10*out[-1,1]
print('PASS transverse rank, extra kernel control and delayed second departure in the model.')

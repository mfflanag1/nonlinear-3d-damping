"""Subcontinuum mode normalization and dilation derivative.
Quadrature adapted from Forward XII. All test results are floating point."""
import numpy as np
from star import Star,gauss
from scipy.special import gamma
from scipy.optimize import brentq

def run(k,N,nb,nH):
    s=Star(k)
    norm=s.rho(0.)*gamma(k+2.5)/((2*np.pi)**1.5*gamma(k+1)*(-1-s.U(0))**(k+1.5))
    # Coordinates a=y*b, b=apocenter squared. Resolve both edge corners.
    u,q=gauss(N)
    u,q=(u+1)/2,q/2
    omega0=2*np.pi/s.period(0,1,256)
    edges=np.linspace(0,1,nb+1)
    size=np.sqrt(np.diff(edges**3)/3)
    phi=(np.arange(180)+.5)*np.pi/180
    n=np.arange(1,nH+1)
    cs=[]
    ws=[]
    for j in range(N):
        y=u[j]**2
        def energy(b):
            return (s.U(np.sqrt(b))-y*s.U(np.sqrt(b*y)))/(1-y)
        end=brentq(lambda b:energy(b)+1,0,1)
        b=end*(1-u*u)
        a=y*b
        e,l=s.constants(a,b)
        assert (e< -1).all()
        slope=lambda t: 2*(e-s.U(np.sqrt(t)))-s.mass(np.sqrt(t))/np.sqrt(t)
        jac=-slope(a)*slope(b)/(2*(1-y))
        r2=a[:,None]+(b-a)[:,None]*np.sin(phi/2)**2
        U=s.U(np.sqrt(r2.ravel())).reshape(r2.shape)
        D=2*r2*(e[:,None]-U)-l[:,None]
        assert D.min()>0
        dt=np.pi/len(phi)/4*(b-a)[:,None]*np.sin(phi)/np.sqrt(D)
        T=2*dt.sum(axis=1)
        omega=2*np.pi/T
        theta=(dt.cumsum(axis=1)-.5*dt)*omega[:,None]
        p=k*norm*(-1-e)**(k-1)
        wt=4*np.pi**2*T*p*jac*2*end*u*q*2*u[j]*q[j]
        V=np.clip(edges[1:]-np.sqrt(r2[:,:,None]),0,1/nb)/size
        F=2*np.cos(n[None,:,None]*theta[:,None,:])*(dt/T[:,None])[:,None,:]
        C=(F@V)*np.sqrt(wt[:,None,None])
        cs.append(C.reshape(-1,nb))
        ws.append((omega[:,None]*n).ravel())
    c=np.vstack(cs)
    w=np.hstack(ws)
    assert w.min()>omega0*.9999
    def matrix(tau):
        return c.T@((2*w**2/(w**2-tau**2))[:,None]*c)
    def largest(tau):
        return np.linalg.eigvalsh(matrix(tau))[-1]
    hi=min(omega0,w.min())*.99999
    print("k %.2f N %d static %.6f near edge %.6f"%(k,N,largest(0),largest(hi)))
    assert largest(0)<1
    if k>1.4:
        assert largest(hi)<1
        return
    tau=brentq(lambda x:largest(x)-1,0,hi,xtol=3e-14)
    v=np.linalg.eigh(matrix(tau))[1][:,-1]
    # Generate a dual-mode normalization from sensitivity of the response curve.
    ds=5.e-5*(omega0-tau)
    slope=(largest(tau+ds)-largest(tau-ds))/(2*ds)
    C=np.vstack((c,c))
    w=np.r_[w,-w]
    V=C@v
    e=w/(w+tau)*V
    Q=V/(1j*(tau+w))
    N=Q@e
    assert np.linalg.norm(C.T@e-v)<1e-9 and N.imag>0
    assert abs(N.imag/slope-1)<1e-5
    # Conjugate the generator by a changing orthogonal chart on each phase pair.
    # This finite model checks cancellation of coordinate derivatives. It does
    # not discretize the physical nonlinear velocity derivative.
    def rotate(y,h):
        l,r=np.split(y,2)
        return np.r_[l*np.cos(h)+r*np.sin(h),r*np.cos(h)-l*np.sin(h)]
    def A(lam):
        h=lam-1
        y=rotate(e,-h)
        return lam**1.5*rotate(-1j*w*(y-C@(C.T@y)),h)
    dh=2e-5
    diff=(A(1+dh)-A(1-dh))/(2*dh)
    rate=Q@diff/N
    ctl=e@diff/(e@e)
    print(" tau/edge %.8f norm %.6f slope %.6f rate/tau %.8f wrong %.6f"%
          (tau/omega0,N.imag,slope,rate.imag/tau,ctl.imag/tau))
    assert abs(rate/tau-1.5j)<1e-7 and abs(ctl/tau-1.5j)>.0001
    return tau/omega0
a=run(1.05,16,28,8)
b=run(1.05,31,52,12)
assert abs(a-b)<.003
run(1.5,24,36,10)
print("PASS mode normalization, response derivative and changing-coordinate test.")

"""Stellar quadrupole response by P1 Galerkin elements and an angular kick.
The torque prediction is compared to transported particles on the sphere.
Each grid is finite. No analytic bound is inferred from convergence."""
import numpy as np
from star import Star,gauss
from scipy.special import gamma
from scipy.optimize import brentq
from scipy.linalg import eigvalsh

def angular():
    # Independent quadrature for the orientation transport.
    z,w=gauss(10)
    theta=np.arange(24)*np.pi/12
    x=np.sqrt(1-z[:,None]**2)*np.exp(1j*theta)
    n=np.stack([x.real,x.imag,z[:,None]+np.zeros_like(x.real)],axis=-1)
    coeff=2*n*np.array([1.,-1.,0.])
    B=np.array([-1.,-1.,2.])
    def kick(t):
        m=n+t*np.cross(coeff,n)
        m/=np.linalg.norm(m,axis=-1,keepdims=True)
        return ((m*m)*B).sum(axis=-1)
    h=2.e-5
    slope=(kick(h)-kick(-h))/(2*h)
    test=lambda q:.5*w@(slope*q).mean(axis=1)
    tr=test(n.prod(axis=-1))
    control=test(n[:,:,0]**2-n[:,:,1]**2)
    assert abs(control)<1e-9 and abs(tr-24/105)<1.e-8
    print("angular kick %.10f predicted %.10f even-only control %.3g"%(tr,24/105,control))
    return tr
tr=angular()

def run(k,N,nb):
    # Orbit quadrature in turning roots as in the phase test.
    s=Star(k)
    norm=s.rho(0.)*gamma(k+2.5)/((2*np.pi)**1.5*gamma(k+1)*(-1-s.U(0))**(k+1.5))
    # Coordinates a=y*b, b=apocenter squared. Resolve both edge corners.
    u,q=gauss(N)
    u,q=(u+1)/2,q/2
    omega0=2*np.pi/s.period(0,1,256)
    edges=np.linspace(0,1,nb+1)

    phi=(np.arange(180)+.5)*np.pi/180
    K=np.zeros((nb+1,nb+1))
    for i,r in enumerate(edges[:-1]):
        dr=1/nb
        d2=(r*r+dr*r+dr*dr/3)/dr
        K[i:i+2,i:i+2]+=d2*np.array([[1.,-1.],[-1.,1.]])+dr*np.array([[2.,1.],[1.,2.]])
    K[-1,-1]+=3 # decaying exterior quadrupole
    K=K[1:,1:]
    C=np.zeros_like(K)
    b0=np.zeros(nb)
    orbits=[]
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
        V=np.maximum(0,1-np.abs(np.sqrt(r2[:,:,None])*nb-np.arange(1,nb+1)))
        av=2*dt/T[:,None]
        P=-.5*(av[:,None,:]@V)[:,0,:]
        # Full spatial energy minus the orbit-averaged component.
        M=(V*np.sqrt((wt[:,None]*av)[:,:,None])).reshape(-1,nb)
        C+=M.T@M-P.T@(wt[:,None]*P)
        xi=np.exp(-((a-.042)/.033)**2-((b-.46)/.17)**2)*l
        b0-=P.T@(wt*xi)
        orbits.append((wt,xi,P,np.sqrt(l)))
    resp=eigvalsh(C,K)[-1]
    assert 0<resp<1
    sol=np.linalg.solve(K-C,b0)
    bare=np.linalg.solve(K,b0)
    pred=actual=ctl=0.
    for wt,xi,P,j in orbits:
        h=P@sol
        actual+=tr*np.dot(wt*xi/j,h*h)
        pred+=(24/105)*np.dot(wt*xi/j,h*h)
        ctl+=(24/105)*np.dot(wt*xi/j,(P@bare)**2)
    assert abs(actual/pred-1)<1e-7 and pred>0 and ctl<.99*pred
    print("k %.2f N %d basis %d top %.6f torque %.8g bare %.8g"%(k,N,nb,resp,actual,ctl))
    return actual
for k in (1.05,1.5,2.4):
    a=run(k,24,28)
    b=run(k,46,52)
    assert abs(a/b-1)<.04
print("PASS three self-consistent quadrupole responses, sphere transport and controls.")

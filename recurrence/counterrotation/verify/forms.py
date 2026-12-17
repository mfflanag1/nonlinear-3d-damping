"""Finite-element check of the static and threshold forms. The action
integration for B0 follows the earlier Forward XV diagnostic. Two disjoint
populations are sampled with opposite signs. No continuum certification."""
import numpy as np
from scipy.linalg import eigh
from edge import diameter
from scipy.special import gamma
from scipy.optimize import brentq
from star import Star,gauss

def grid(k,N,return_basis=False):
    s=Star(k)
    scale=.45/s.rc
    r=np.r_[scale,.78/s.rc]
    nodes=np.unique(np.r_[0,np.geomspace(r[0]*.2,1.,5*N),r,r*.98,r*1.02])
    nb=len(nodes)-1
    def hats(x):
        x=np.asarray(x).ravel()
        ix=np.searchsorted(nodes,x).clip(1,nb)
        a=(x-nodes[ix-1])/(nodes[ix]-nodes[ix-1])
        row=np.arange(len(x))
        v=np.zeros((len(x),nb+1))
        v[row,ix]=a
        v[row,ix-1]=1-a
        return v[:,1:]
    dr=np.diff(nodes)
    q,g=gauss(6)
    x=(nodes[:-1,None]+.5*(q+1)*dr[:,None]).ravel()
    wt=(.5*g*dr[:,None]).ravel()
    M=hats(x)
    dpot=(s.n*4*np.pi*x*x*s.rho(x)/(-1-s.U(x)))
    C=M.T@((wt*dpot)[:,None]*M)
    B=M.T@(wt[:,None]*M)
    D=np.zeros((nb+1,nb+1))
    for i,r0 in enumerate(nodes[:-1]):
        D[i:i+2,i:i+2]+=np.array([[1.,-1.],[-1.,1.]])*(r0*r0/dr[i]+r0+dr[i]/3)
    D[-1,-1]+=1
    D=D[1:,1:]
    t,h=gauss(N)
    t,h=.5*(1+t),h/2
    norm=s.rho(0.)*gamma(k+2.5)/((2*np.pi)**1.5*gamma(k+1)*(-1-s.U(0))**(k+1.5))
    def sample(a,b,nphi):
        e,j2=s.constants(a,b)
        theta=(np.arange(nphi)+.5)*np.pi/nphi
        u=a[:,None]+(b-a)[:,None]*np.sin(theta/2)**2
        rad=np.sqrt(u)
        DD=2*u*(e[:,None]-s.U(rad.ravel()).reshape(u.shape))-j2[:,None]
        assert DD.min()>0
        dt=(np.pi/nphi)*(b-a)[:,None]*np.sin(theta)/(4*np.sqrt(DD))
        T=2*dt.sum(axis=1)
        avg=(2*dt/T[:,None])[:,None,:]@hats(rad).reshape(len(a),nphi,nb)
        return avg[:,0,:],T,e
    P=np.zeros_like(C)
    for y,weight in zip(t*t,2*t*h):
        end=brentq(lambda b:s.constants(y*b,b)[0]+1,1e-13,1)
        b=end*(1-t*t)**2
        a=y*b
        avg,T,e=sample(a,b,92)
        slope=lambda z:2*(e-s.U(np.sqrt(z)))-s.mass(np.sqrt(z))/np.sqrt(z)
        jac=-slope(a)*slope(b)/(2*(1-y))
        wt=4*np.pi**2*T*jac*weight*4*end*t*(1-t*t)*h*k*norm*(-1-e)**(k-1)
        P+=avg.T@(wt[:,None]*avg)
    # Comparing the two integration methods for the constant spatial test.
    print('integral check %.6f'%(P.sum()/C.sum()))
    assert abs(P.sum()/C.sum()-1)<.007
    radii=np.repeat(r,4)
    ecc=np.tile([.03,.045,.06,.075],2)
    A,T,e=sample((radii*(1-ecc))**2,(radii*(1+ecc))**2,92)
    assert (e< -1).all()
    _,j2=s.constants((radii*(1-ecc))**2,(radii*(1+ecc))**2)
    mass=radii/4
    mass[4:]*=-(mass[:4]@j2[:4])/(mass[4:]@j2[4:])
    assert abs(mass@j2)<1.e-12*(abs(mass)@j2)
    K=.25*A.T@(mass[:,None]*A)
    U=D+6*B
    U[-1,-1]+=2
    B0=U-C+.25*P
    lam,V=eigh(K,B0)
    assert lam[-2]>0>lam[1] and np.linalg.norm(V.T@B0@V-np.eye(nb))<1e-8
    # Resolve the zero-slope form using an independent radial integration.
    q,g=gauss(2*N)
    rad=.5*(q+1)
    M0=np.zeros_like(K)
    for R,dr in zip(rad,g/2):
        E=s.U(R)
        T0,g0,w,u=diameter(s,E,94)
        assert g0>0
        mean=w@hats(np.sqrt(u))
        fac=3*np.pi**2*norm*k*(-1-E)**(k-1)*T0*dr*s.mass(R)/(R**2*g0**2)
        M0+=fac*np.outer(mean,mean)
    pair=np.array([-lam[0],lam[-1]])
    pairV=V[:,[0,-1]]
    slope=pairV.T@M0@pairV
    coef=np.pi*(2*pair)**3*np.diag(slope)
    print("k %.2f N %d pair %.8g %.8g cubic %.8g %.8g"%(k,N,*pair,*coef))
    assert min(np.linalg.eigvalsh(slope))>0 and min(coef)>0
    if return_basis:
        return s,nodes,np.vstack((np.zeros(2),pairV)),norm,2*pair*np.array([-1,1])
    return 2*pair,slope
if __name__=='__main__':
    for k in (1.05,1.5,2.4,3.25):
        n=22 if k<3 else 38
        a,A=grid(k,n)
        b,B=grid(k,n+12)
        assert max(abs(a/b-1))<.02
        assert max(abs(np.diag(A)/np.diag(B)-1))<.06
    print("PASS zero spin, two signed spectral branches and both positive radial slopes.")

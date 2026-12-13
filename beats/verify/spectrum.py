"""Independent P1 response, with the local term integrated in radius.
Finite samples test the sign, range and size of the spectral selection claims."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.special import gamma,eval_legendre
from scipy.optimize import brentq
from star import Star,gauss

def grid(k,N,model=False):
    s=Star(k)
    scale=.25/s.rc
    r=np.r_[scale*.13,scale,.97/s.rc]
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
    radii=np.repeat(r,3)
    ecc=np.tile([.003,.006,.009],3)
    A,T,e=sample((radii*(1-ecc))**2,(radii*(1+ecc))**2,72)
    assert (e< -1).all()
    _,j2=s.constants((radii*(1-ecc))**2,(radii*(1+ecc))**2)
    weight=radii*np.repeat([1.,.98,1.],3)/3
    weight[6:]*=(weight[:6]@j2[:6])/(weight[6:]@j2[6:])
    sig=np.r_[np.ones(6),-np.ones(3)]
    assert abs((weight*sig)@j2)<1e-12*(weight@j2)
    A*=np.sqrt(weight)[:,None]
    top=[]
    blocks={}
    for l in (2,4,6,8,10):
        U=D+l*(l+1)*B
        U[-1,-1]+=l
        pl=eval_legendre(l,0)**2
        F=cho_factor(U-C+pl*P)
        K=pl*A@cho_solve(F,A.T)
        blocks[l]=K
        eig=np.linalg.eigvals(sig[:,None]*K)
        assert max(abs(eig.imag))<1.e-10 and eig.real.min()<0.
        eig=np.sort(eig.real)[::-1]
        assert abs(eig[-1])<.001
        if l==2:
            pair=eig[:2]
            assert eig[2]<.002
            single_sign=np.linalg.eigvalsh(K)[0]
            assert single_sign>-1.e-11 and abs(single_sign-eig[-1])>1e-7
            bare=pl*A@np.linalg.solve(U,A.T)
            assert np.linalg.norm(K-bare)>1.e-6
        else:
            top.append(l*eig[0])
    print("k %.2f N %d pair %.8f %.8f high %.8f separation %.8f"%
          (k,N,*pair,max(top),2*pair[1]-max(top)))
    assert pair[0]>pair[1]+.0001 and pair[0]<2*pair[1] and max(top)<2*pair[1]
    assert 2*(2*pair[1]-pair[0])>max(pair[0],max(top))
    if model:
        return blocks,np.sqrt(weight*j2),sig
    return pair
if __name__=="__main__":
    for k in (1.05,1.5,2.4,3.25):
        a=grid(k,18 if k<3 else 36)
        b=grid(k,30 if k<3 else 50)
        assert max(abs(a-b))<.001
    print("PASS zero total spin, signed and prograde comparison, four stellar response tests, two resolutions, degrees 2 through 10.")

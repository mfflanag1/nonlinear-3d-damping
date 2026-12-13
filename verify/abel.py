"""Off-diagonal response on a box of squared turning nodes. A signed,
spin-neutral packet is observed on a radial mesh. Construct the kernel from
direct radial speeds. Invert the independent Abel product quadrature. The
observable in this test omits 1/4 and uses the weight in coordinates da db
after absorbing the action Jacobian and both inverse periods."""
import numpy as np
from star import Star,gauss
from scipy.linalg import solve,svdvals
def check(s,n):
    a0,a1=.20**2,.54**2
    b0,b1=.79**2,1.1**2
    a=np.linspace(a0,a1,n+1)/s.rc**2
    b=np.linspace(b0,b1,n+1)[::-1]/s.rc**2
    def matrix(order,physical):
        q,w=gauss(order)
        q=(1+q)/2
        w=w/2
        mat=np.zeros((n*n,n*n))
        spin=np.zeros(n*n)
        # x=a[i+1], y=b[j+1]. Reverse the direction of the upper turns.
        for i,x in enumerate(a[1:]):
            for j,y in enumerate(b[1:]):
                u,v=np.meshgrid(np.arange(i+1),np.arange(j+1),indexing='ij')
                u=u.ravel()
                v=v.ravel()
                def rule(l,r):
                    return l[:,None]+(r-l)[:,None]*q,(r-l)[:,None]*w
                X,wx=rule(np.sqrt(x-a[u+1]),np.sqrt(x-a[u]))
                Y,wy=rule(np.sqrt(b[v+1]-y),np.sqrt(b[v]-y))
                A=x-X[:,:,None]**2
                B=y+Y[:,None,:]**2
                A,B=np.broadcast_arrays(A,B)
                W=wx[:,:,None]*wy[:,None,:]
                E,J=s.constants(A.ravel(),B.ravel())
                E=E.reshape(-1,order,order)
                J=J.reshape(E.shape)
                assert np.max(E)<-1 and np.min(J)>0
                def D(t):
                    return 2*t*(E-s.U(np.sqrt(t)))-J
                if physical:
                    r=4*X[:,:,None]*Y[:,None,:]/np.sqrt(D(x)*D(y))
                else:
                    def sec(t):
                        # Independent divided difference for the regular factors.
                        return 2*((B*s.U(np.sqrt(B.ravel())).reshape(B.shape)-t*s.U(np.sqrt(t)))/(B-t)
                                 -(t*s.U(np.sqrt(t))-A*s.U(np.sqrt(A.ravel())).reshape(A.shape))/(t-A))/(B-A)
                    r=4/np.sqrt((B-x)*(y-A)*sec(x)*sec(y))
                mat[n*i+j,n*u+v]=(r*W).sum(axis=(1,2))
                if physical and i==j==n-1:
                    # Integrate J*T^2 against the packet for zero total spin.
                    P=np.zeros_like(E)
                    for phi in (np.arange(32)+.5)*np.pi/32:
                        z=A+(B-A)*np.sin(.5*phi)**2
                        D0=2*z*(E-s.U(np.sqrt(z.ravel())).reshape(E.shape))-J
                        P+=np.pi/32*np.sqrt((z-A)*(B-z)/D0)
                    spin[n*u+v]=(4*X[:,:,None]*Y[:,None,:]*W*J*P**2).sum(axis=(1,2))
        return mat,spin
    M,spin=matrix(12,True)
    A,_=matrix(8,False)
    u,v=np.indices((n,n))
    h=(np.cos(2.28*u+1.67*v)+.35*np.sin(.87*v)).ravel()
    h-=h@spin/sum(spin)
    assert abs(h@spin)<1e-13*(abs(h)@spin)
    d=M@h
    sv=svdvals(A)
    recon=solve(A,d)
    err=np.linalg.norm(recon-h)/np.linalg.norm(h)
    only=np.arange(n)*(n+1)
    reduced=np.linalg.lstsq(A[only],d[only],rcond=None)[0]
    miss=np.linalg.norm(reduced-h)/np.linalg.norm(h)
    print("k %.2f cells %d condition %.4f recovery %.2g restricted %.5f"%
          (s.k,n*n,sv[0]/sv[-1],err,miss))
    assert sv[-1]>0 and err<5e-7 and miss>.3
for k in (1.05,1.5,2.4,3.25):
    for n in (4,7):
        check(Star(k),n)
print("PASS double Abel recovery for signed spin-neutral packets. Restricted observations lose information.")

"""Solve the projected H0 -> Halpha reflection problem at one fixed eta.
Amplitudes are fixed by dual projections in degree two. Only a zero-spin
dipole is allowed among variable zonal coefficients in this calculation.
"""
import numpy as np
from scipy.linalg import solve,svdvals
from scipy.sparse import csr_matrix
from maps import Trial, Map, eta, T, alpha

class Adjust:
    def __init__(self,c):
        self.c=c
        self.n=n=len(c.j)
        self.qscale=w=c.j*abs(c.b)
        self.ix=i=c.basis.index((2,2))
        self.sz=d=len(c.pos)*n
        self.zz=c.basis.index((0,1))
        self.dip=c.j[:,None]*c.dirs/np.sqrt(3.)
        self.M=len(c.m)
        self.K=c.kernels*w[None,None,:]
        self.targets=np.zeros((3,d+3))
        self.targets[:2,c.pos.searchsorted(i)*n:(c.pos.searchsorted(i)+1)*n]=np.array([c.x,c.y])*w
        self.targets[-1,d:]=c.j@self.dip
        self.targets/=np.linalg.norm(self.targets,axis=1)[:,None]
        self.y0=np.zeros((self.M,n,d+3),dtype=complex)
        self.y0[c.pos,:,:d]=self.y0[c.neg,:,:d]=np.eye(d).reshape(len(c.pos),n,d)
        self.y0[self.zz,:,d:]=self.dip/w[:,None]
        self.phase=np.exp(1j*c.m[c.pos]*alpha)
        self.q0=c.seed
    def params(self,x):
        q=self.q0.copy()
        q[self.c.pos]+=x[:self.sz].reshape(-1,self.n)*self.qscale
        q[self.c.neg]=q[self.c.pos]
        q[self.zz]+=self.dip@x[-3:]
        return q
    def residual(self,x):
        c=self.c
        q=self.params(x)
        h=c.integrate(q,rtol=3.e-12)
        v=c.odd(h.y[:,-1].reshape(q.shape))/self.qscale
        return h,np.r_[v.ravel(),self.targets@x]
    def jac(self,h,steps=10):
        c=self.c
        scale=self.qscale
        r,s=c.r,c.s
        def linear(t):
            q=h.sol(t).reshape(self.M,self.n)
            a=c.potential(q)
            # angular multiplication at each action, then the signed
            # matrices of the response. Tensors [output, input, action].
            C=c.collect
            row=C.tocoo()
            dst=row.row
            col=row.col
            coeff=-1j*row.data[:,None]/c.j
            u=np.zeros((self.M,self.M,self.n),complex)
            v=np.zeros_like(u)
            np.add.at(u,(dst,r[col]),coeff*a[s[col]])
            np.add.at(v,(dst,s[col]),coeff*(q[r[col]]/scale))
            def apply(y):
                Y=y.reshape(self.M,self.n,-1)
                b=self.K@Y
                return (np.einsum('lkn,knd->lnd',u,Y)+np.einsum('lkn,knd->lnd',v,b))
            return apply
        h0=T/steps
        y=self.y0.copy()
        start=linear(0.)
        for t in range(steps):
            mid=linear(h0*(t+.5))
            end=linear(h0*(t+1))
            k1=start(y)
            k2=mid(y+.5*h0*k1)
            k3=mid(y+.5*h0*k2)
            k4=end(y+h0*k3)
            y+=h0/6*(k1+2*k2+2*k3+k4)
            start=end
        rows=(y[c.pos]*self.phase[:,None,None]).imag.reshape(self.sz,-1)
        return np.vstack([rows,self.targets])
    def fit(self,steps=10,loops=7,verbose=True):
        x=np.zeros(self.sz+3)
        h,res=self.residual(x)
        hist=[]
        for i in range(loops):
            if np.linalg.norm(res)<5.e-13:break
            mat=self.jac(h,steps)
            if not i:
                spectrum=svdvals(mat)
                norm=spectrum[-1]
                direction=np.cos(np.arange(len(x))+.4)
                direction/=np.linalg.norm(direction)
                fd=(self.residual(1.e-5*direction)[1]-self.residual(-1.e-5*direction)[1])/2.e-5
                diff=np.linalg.norm(fd-mat@direction)
                if verbose: print("  jac",len(x),f"smin {norm:.3e} check {diff:.2e}")
            dx=solve(mat,-res)
            for k in range(9):
                xx=x+dx*2.**(-k)
                hh,rr=self.residual(xx)
                if np.linalg.norm(rr)<np.linalg.norm(res):break
            else:break
            if verbose: print("  step",i,k,f"|r|={np.linalg.norm(rr):.3e} |x|={np.linalg.norm(xx):.3e}")
            x,h,res=xx,hh,rr
            hist.append((x,h))
        self.history=hist
        return self.params(x),h,np.linalg.norm(res),norm

def diag(c,h):
    p=np.array([0.,np.pi/12,np.pi/6,np.pi/2])
    z=np.array([.31,.373,.52,.80])
    zz,E,tr,B,det=Map(c,h).graph(p,z,tol=2.e-11)
    return f"z {zz[0]:.6f} E1 {E[1]:+.5e} E2 {E[2]:+.5e} trace {tr[0]:+.5e} {tr[-1]:+.5e}"
if __name__=='__main__':
    from stellar import assemble
    data=assemble(1.5,300,20,1)
    for N in (6,8,10,12,14):
        c=Trial(N,data=data)
        a=Adjust(c)
        q,h,res,smin=a.fit()
        print(N,"seed",diag(c,c.integrate(c.seed)))
        print(N,"fit",diag(c,h))

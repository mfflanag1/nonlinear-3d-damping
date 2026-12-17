"""Finite angular evolution with the polarized radial population quadrature.
Use units lambda*s, and no rotation during evolution. The exact characteristic
integrals for the resulting field are computed separately from Galerkin q.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln,lpmv
from scipy.sparse import csr_matrix
from stellar import assemble, test, gauss
from functools import lru_cache

eta=1/np.sqrt(18.)
T=np.pi/4
alpha=np.pi/3

@lru_cache(None)
def angular(L):
    z,w=gauss(58,-1.,1.)
    w/=2
    L=L-1
    basis=[(m,l) for l in range(1,L+2) for m in range(-l,l+1)
           if (2*l-m)%4==2]
    m,l=np.array(basis).T
    mm=np.abs(m)
    # Real latitude factors for both signs. Use the l+1
    # recurrence for the derivative, unlike the shooting setup.
    def lat(m,l):
        norm=np.exp(.5*(np.log(2*l+1)+gammaln(l-m+1)-gammaln(l+m+1)))
        a=lpmv(m,l,z[:,None])
        up=lpmv(m,l+1,z[:,None])
        return norm*a,norm*((l+1)*z[:,None]*a-(l-m+1)*up)/(1-z[:,None]**2)
    H,D=lat(mm,l)
    assert np.max(np.abs((H.T@(w[:,None]*H)-np.eye(len(m)))*(m==m[:,None])))<1.e-11
    idx,r,s=np.where((m[:,None,None]==m[None,:,None]+m[None,None,:])&
                     (l[None,None,:]%2==0))
    coeff=(w[:,None]*H[:,idx]*(m[r]*H[:,r]*D[:,s]-m[s]*H[:,s]*D[:,r])).sum(axis=0)
    take=np.abs(coeff)>2.e-11
    idx,r,s,coeff=[a[take] for a in (idx,r,s,coeff)]
    collect=csr_matrix((coeff,(idx,np.arange(len(idx)))),shape=(len(m),len(idx)))
    return basis,m,l,r,s,collect


class Trial:
    def __init__(self,N=8,cells=220,order=18,nodes=3,base=5,data=None):
        assert N>=base+1
        self.N=N
        self.data=assemble(1.5,cells,order,nodes) if data is None else data
        K,b,j,lam,x,y,dirs=self.data
        self.j,self.b,self.x,self.y,self.dirs,self.lam=j,b,x,y,dirs,lam
        self.c=len(j)//6
        self.basis,self.m,self.l,self.r,self.s,self.collect=angular(N)
        self.kernels=np.array([-K(t)/lam if t%2==0 else np.zeros((len(j),len(j))) for t in self.l])
        self.denom=1/j[None,:]
        a=test(self.data,base,6.,launches=True)
        self.seed=self.start(a[0])
        self.zonal=self.start(a[1])
        self.pos=np.where(self.m>0)[0]
        self.neg=np.array([self.basis.index((-self.m[k],self.l[k])) for k in self.pos])

    def start(self,launch):
        u,v=launch
        q=np.zeros((len(self.m),len(self.j)))
        q[self.basis.index((0,1))]=self.b*self.j/np.sqrt(3.)
        for k,(p,t) in enumerate(self.basis):
            if t==2:
                q[k]+=eta*self.b*(self.x+self.y)*np.sqrt(8/15)/2
            q[k]+=eta**2*u.get((abs(p),t),0.)+eta**3*v.get((abs(p),t),0.)
        assert abs(q[self.basis.index((0,1))]@self.j)<1.e-12
        return q

    def potential(self,q):
        return np.einsum('mab,mb->ma',self.kernels,q)
    def fun(self,t,state):
        q=state.reshape(self.seed.shape)
        a=self.potential(q)
        return (-1j*(self.collect@(q[self.r]*a[self.s]))*self.denom).ravel()
    def integrate(self,q,tend=T,rtol=2.e-12):
        out=solve_ivp(self.fun,(0.,tend),q.ravel().astype(complex),method='DOP853',
                      atol=rtol*2.e-5/len(self.b),rtol=rtol,dense_output=True)
        assert out.success
        return out
    def odd(self,q):
        return (q[self.pos]*np.exp(1j*alpha*self.m[self.pos,None])).imag
    def status(self,flow,initial):
        end=flow.sol(T).reshape(initial.shape)
        print(f" N={self.N} half-shot: odd/total {np.sqrt(8)*np.linalg.norm(self.odd(end))/np.linalg.norm(initial):.5e}"
              f" quadratic invariant drift {np.linalg.norm(end)/np.linalg.norm(initial)-1:.2e}")


class Map:
    def __init__(self,c,flow,obs=None):
        self.c=c
        self.obs=obs if obs is not None else c.c
        take=c.pos
        self.idx=take
        self.m=c.m[take]
        self.l=c.l[take]
        self.k=c.kernels[take,self.obs,:]/c.j[self.obs]
        self.flow=flow
        self.ys=np.exp(.5*(np.log(2*self.l+1)+gammaln(self.l-self.m+1)
                            -gammaln(self.l+self.m+1)))
    def coeff(self,t):
        return np.einsum("ma,ma->m",self.k,self.flow.sol(t).reshape(self.c.seed.shape)[self.idx])
    def vel(self,t,u):
        # Rows are longitude, latitude, optionally a row-major tangent matrix.
        phi,z=u.reshape(self.rows,-1)[:2]
        if np.max(abs(z))>=.99999: raise ValueError(('latitude exit',z))
        z=z[:,None]
        g=1-z*z
        H=self.ys*lpmv(self.m,self.l,z)
        dH=(self.ys*(self.l+self.m)*lpmv(self.m,self.l-1,z)-self.l*z*H)/g
        A=np.exp(1j*phi[:,None]*self.m)*self.coeff(t)
        p=2*(A.real*dH).sum(axis=1)
        v=2*(A.imag*self.m*H).sum(axis=1)
        if self.rows==2:
            return np.stack([p,v]).ravel()
        ddH=(2*z*dH+(self.m**2/g-self.l*(self.l+1))*H)/g
        pp=-2*(A.imag*self.m*dH).sum(axis=1)
        pz=2*(A.real*ddH).sum(axis=1)
        vp=2*(A.real*(self.m**2)*H).sum(axis=1)
        a,b,c,d=u.reshape(6,-1)[2:]
        return np.stack([p,v,pp*a+pz*c,pp*b+pz*d,vp*a-pp*c,vp*b-pp*d]).ravel()
    def path(self,u,lo,hi,tol=2.e-12):
        self.rows=len(u)
        out=solve_ivp(self.vel,(lo,hi),u.ravel(),method='DOP853',atol=.02*tol,rtol=tol)
        assert out.success
        return out.y[:,-1].reshape(u.shape)
    def pair(self,u,tol):
        u=self.path(u,0.,T,tol)
        u[0]=2*alpha-u[0]
        if len(u)==6: u[2:4]*=-1
        u=self.path(u,T,0.,tol)
        u[0]*=-1
        if len(u)==6: u[2:4]*=-1
        return u
    def apply(self,p,z,kind='pair',tol=2.e-12,jet=True):
        p,z=np.broadcast_arrays(np.atleast_1d(p).astype(float),np.atleast_1d(z).astype(float))
        u=np.stack([p,z,np.ones_like(p),0*p,0*p,np.ones_like(p)]) if jet else np.stack([p,z])
        if kind=='pair' or kind=='sewn':
            for _ in range(3 if kind=='pair' else 12):
                u=self.pair(u,tol)
            u[0]+=2*np.pi if kind=='pair' else 8*np.pi
        elif kind=='eight':
            for _ in range(3):
                u=self.path(u,0.,8*T,tol)
                u[0]-=8*(alpha-np.pi/4)
            u[0]+=2*np.pi
        else:
            raise ValueError(kind)
        return u
    def graph(self,p,z,kind='pair',tol=2.e-12,steps=7):
        for k in range(steps):
            v=self.apply(p,z,kind,tol)
            err=v[0]-p
            if max(abs(err))<max(2.e-12,tol*30):
                return z,v[1]-z,v[2]+v[5]-2,v[3],v[2]*v[5]-v[3]*v[4]-1
            z=z-np.clip(err/v[3],-.10,.10)
        raise RuntimeError('longitude iteration')

if __name__=='__main__':
    c=Trial()
    flow=c.integrate(c.seed,8*T)
    c.status(flow,c.seed)
    H=Map(c,flow)
    print('c, j, b, x, y:',H.obs,*[y[H.obs] for y in (c.j,c.b,c.x,c.y)])
    z=np.arange(.1,.91,.1)
    for p in [0.,np.pi/12,np.pi/6]:
        v=H.apply(p,z)
        print(np.stack([z,v[0]-p,v[1]-z,v[3]],axis=-1))
    p=np.linspace(0.,np.pi/2,7)
    for kind in ('pair','eight'):
        res=H.graph(p,.45-.14*np.cos(2*p),kind,tol=3.e-11)
        print(kind,'z E trace twist det',[(np.min(y),np.max(y)) for y in res])

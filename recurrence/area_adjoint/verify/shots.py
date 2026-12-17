"""Polarized field, coupled observation grid, lifted paired action and derivatives."""
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
from functools import lru_cache
import sys
import numpy as np
from scipy.special import lpmv, gammaln, roots_legendre
from scipy.integrate import solve_ivp
from radial import assemble
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'fixed_angle'/'verify'))
from maps import Trial,T,alpha

def gaussgrid(n):
    t=roots_legendre(n)[0]
    return np.stack(np.meshgrid(t,t,indexing="ij"),axis=-1).reshape(-1,2)

def model(L=12,n=3,cells=440,occ=32,panels=None,**kwargs):
    from refined import local
    with redirect_stdout(StringIO()):
        data=assemble(1.5,cells,occ,n) if panels is None else local(1.5,panels,occ,n,coarse=cells,**kwargs)
        c=Trial(L,data=data)
    c.n=n
    c.first=n*n
    c.rho=c.dirs.sum(axis=1)
    c.unit=c.j*np.abs(c.b)
    c.scale=c.unit/np.sqrt(c.rho)
    c.six=[c.basis.index((m,6)) for m in [-6,6]]
    return c

def launch(c,delta):
    u=c.seed.copy()
    u[c.six,:c.first]+=np.asarray(delta)*c.unit[:c.first]
    assert np.max(abs(u[c.l<=2]-c.seed[c.l<=2]))==0
    return u

def norm6(c,a):
    return float(np.sqrt(2*np.sum(c.rho[:c.first]*np.asarray(a)**2)))

def defect(c,flow):
    q=flow.sol(T).reshape(c.seed.shape)
    v=c.odd(q)/c.scale
    return np.sqrt(8)*np.linalg.norm(v,axis=1)

class Rows:
    def __init__(self,c,points=None):
        self.c=c
        self.points=gaussgrid(c.n) if points is None else np.array(points)
        self.o=len(self.points)
        raw,j=c.data[0].observers(self.points)
        self.j=j
        @lru_cache(None)
        def kernel(l):
            if l%2:return np.zeros((self.o,len(c.j)))
            return -raw(l)/(j[:,None]*c.lam)
        self.kernel=kernel
        if points is None:
            for l in range(2,c.N+1,2):
                direct=-c.data[0](l)[:self.o]/(c.j[:self.o,None]*c.lam)
                assert np.max(abs(direct-kernel(l)))<1.e-12
        self.ix=ix=c.pos[c.l[c.pos]%2==0]
        self.D=np.stack([kernel(int(x)) for x in c.l[ix]])
        self.m=m=c.m[ix]
        self.l=l=c.l[ix]
        self.norm=np.exp(.5*(np.log(2*l+1)+gammaln(l-m+1)-gammaln(l+m+1)))

    def shoot(self,flow,phases=(0.,np.pi/2),rtol=1.e-12,z0=None):
        self.flow=flow
        self.phases=np.asarray(phases)
        self.rtol=rtol
        self.k=k=len(phases)
        p=np.broadcast_to(self.phases,(self.o,k))
        z=.45-.14*np.cos(2*p) if z0 is None else z0.copy()
        # Newton for the longitude at each observed phase. The evolving field is common.
        for it in range(10):
            v=np.stack([p,z,0*p+1,0*p,0*p,0*p+1,0*p])
            legs=[]
            for leg in range(6):
                lo,hi=(0,T) if leg%2==0 else (T,0)
                orient=1 if leg%2==0 else -1
                sol=solve_ivp(self.rhs,(lo,hi),v.ravel(),method='DOP853',rtol=rtol,
                              atol=.01*rtol,dense_output=True,args=(orient,))
                assert sol.success
                legs.append(sol.sol)
                v=sol.y[:,-1].reshape(v.shape).copy()
                v[0]=(2*alpha if orient>0 else 0)-v[0]
                v[2:4]*=-1
            gap=v[0]-p+2*np.pi
            if abs(gap).max()<max(4.e-12,rtol*25):break
            if abs(v[3]).min()<.08:raise ArithmeticError('weak twist')
            z=z-np.clip(gap/v[3],-.1,.1)
        else:raise ArithmeticError('graph iteration')
        self.legs=legs
        self.p=p
        self.z=z
        self.A=v[6]
        self.E=v[1]-z
        self.trace=v[2]+v[5]-2
        self.twist=v[3]
        self.det=v[2]*v[5]-v[3]*v[4]
        assert np.max(abs(self.det-1))<3.e-8 and np.max(self.twist)<-.1
        self.gaps=self.A[:,1:]-self.A[:,:1]
        return self

    def rhs(self,t,x,orient):
        p,z,a,b,c,d,action=x.reshape(7,self.o,self.k)
        if abs(z).max()>.998:raise ArithmeticError('pole')
        q=self.flow.sol(t).reshape(self.c.seed.shape)[self.ix]
        h=np.einsum('mij,mj->im',self.D,q)
        p,z=p[...,None],z[...,None]
        m,l=self.m,self.l
        lat=self.norm*lpmv(m,l,z)
        up=self.norm*lpmv(m,l+1,z)
        den=1-z*z
        dz=((l+1)*z*lat-(l+1-m)*up)/den
        dd=(2*z*dz+(m*m/den-l*(l+1))*lat)/den
        v=2*h[:,None,:]*np.exp(1j*p*m)
        r,i=v.real,v.imag*m
        P=(r*dz).sum(axis=-1)
        Z=(i*lat).sum(axis=-1)
        pp=-(i*dz).sum(axis=-1)
        pz=(r*dd).sum(axis=-1)
        zp=(r*m**2*lat).sum(axis=-1)
        act=orient*(z[...,0]*P-(r*lat).sum(axis=-1))
        return np.stack([P,Z,pp*a+pz*c,pp*b+pz*d,zp*a-pp*c,zp*b-pp*d,act]).ravel()

    def tracks(self,t):
        return np.stack([sol(t).reshape(7,self.o,self.k)[:2] for sol in self.legs],axis=1)

def shot(c,delta,rows=None,phases=(0.,np.pi/2),z0=None,rtol=1.e-12):
    if rows is None:rows=Rows(c)
    flow=c.integrate(launch(c,delta),rtol=rtol*.3)
    return rows.shoot(flow,phases,rtol=rtol,z0=z0)

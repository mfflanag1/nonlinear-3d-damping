"""Backward solve for the derivative of the signed action gap D.
The source below has the opposite sign to the field-response term of (4).
Keep the full signed complex basis. Launch corrections are real H0-even.
"""
from shots import np, lpmv, gammaln, roots_legendre, T, lru_cache
from scipy.sparse import csr_matrix

def fac(l,m):
    return np.exp(.5*(np.log(2*l+1)+gammaln(l-m+1)-gammaln(l+m+1)))

@lru_cache(None)
def operator(L,full):
    base=[(m,l) for l in range(1,L+1) for m in range(-l,l+1) if (2*l-m)%4==2]
    modes=[(m,l) for l in range(1,L+1) for m in range(-l,l+1) if full or (2*l-m)%4==2]
    mb=len(base)
    M=len(modes)
    ib=np.array([modes.index(s) for s in base])
    m,l=np.array(modes).T
    mm=abs(m)
    # Independent quadrature and lower-degree formula for the angular products.
    z,w=roots_legendre(max(43,2*L+3))
    z=z[:,None]
    y=fac(l,mm)*lpmv(mm,l,z)
    d=(fac(l,mm)*(l+mm)*lpmv(mm,l-1,z)-z*l*y)/(1-z*z)
    assert np.isfinite(d).all()
    a,b=[],[]
    for col,j in enumerate(ib):
        # r = varied population, s = fixed field j. For field variation use
        # the negative of the interchanged bracket, since r is then the field.
        i,r=np.where(m[:,None]==m[None,:]+m[j])
        v=(w[:,None]/2*y[:,i]*(m[r]*y[:,r]*d[:,j,None]-m[j]*y[:,j,None]*d[:,r])).sum(axis=0)
        valid=abs(v)>2.e-10
        if l[j]%2==0:
            a.extend(zip(r[valid]*M+i[valid],np.full(valid.sum(),col),v[valid]))
        mask=valid & (l[r]%2==0)
        b.extend(zip(r[mask]*M+i[mask],np.full(mask.sum(),col),-v[mask]))
    def mat(rows):
        i,j,v=zip(*rows)
        return csr_matrix((np.array(v),(i,j)),shape=(M*M,mb))
    return modes,base,mat(a),mat(b)

def weights(rows):
    # columns of observations, all differences phase[k] - phase[0].
    eye=np.eye(rows.o*(rows.k-1)).reshape(rows.o,rows.k-1,-1)
    return np.concatenate([eye.sum(axis=1,keepdims=True),-eye],axis=1)

class Response:
    def __init__(self,rows,w=None,full=False):
        self.rows=rows
        c=self.c=rows.c
        modes,base,self.A,self.B=operator(c.N,full)
        assert c.basis==base
        self.modes=modes
        self.m,self.l=np.array(modes).T
        self.fld=k=np.where(self.l%2==0)[0]
        self.M=len(modes)
        self.n=len(c.j)
        self.Dt=np.stack([(-c.data[0](int(l))*c.scale[None,:]/(c.j[:,None]*c.lam)).T for l in self.l[k]]).astype(complex)
        self.Rt=np.stack([(rows.kernel(int(l))*c.scale[None,:]).T for l in self.l[k]]).astype(complex)
        self.norm=fac(self.l[k],abs(self.m[k]))
        self.w=weights(rows) if w is None else w
        assert self.w.shape[:2]==(rows.o,rows.k)
        self.cols=self.w.shape[2]
        self.b6=[modes.index((m,6)) for m in [-6,6]]

    def linear(self,t):
        c=self.c; rows=self.rows
        q=rows.flow.sol(t).reshape(c.seed.shape)
        H=c.potential(q)/c.j
        A=(self.A@(1j*H.conj())).T.reshape(self.n,self.M,self.M)
        B=(self.B@(1j*(q/c.scale).conj())).T.reshape(self.n,self.M,self.M)
        return A,B

    def matrices(self,t):
        A,B=self.linear(t)
        rows=self.rows
        p,z=rows.tracks(t)
        m,l=self.m[self.fld],self.l[self.fld]
        h=self.norm*lpmv(abs(m),l,z[...,None])*np.exp(-1j*m*p[...,None])
        # n_active x modes x n_response, conjugate Riesz source
        g=np.einsum('okm,okd->mod',h.sum(axis=0),self.w)
        G=(self.Rt@g).transpose(1,0,2)
        return A,B,G

    def backward(self,steps=32,feedback=True,transport=True):
        # Positive increments in tau-t. RHS = J^* p + G.
        k=self.fld
        def rhs(p,op):
            A,B,G=op
            out=A@p if transport else np.zeros_like(p)
            out[:,k]+=G
            if feedback:
                temp=(B@p)[:,k]
                out[:,k]+=(self.Dt@temp.transpose(1,0,2)).transpose(1,0,2)
            return out
        dt=T/steps
        y=np.zeros((self.n,self.M,self.cols),complex)
        end=self.matrices(T)
        for i in range(steps):
            mid=self.matrices(T*(1-(i+.5)/steps))
            start=self.matrices(T*(1-(i+1)/steps))
            a=rhs(y,end)
            b=rhs(y+a*dt/2,mid)
            d=rhs(y+b*dt/2,mid)
            e=rhs(y+d*dt,start)
            y+=dt/6*(a+2*b+2*d+e)
            end=start
        self.adj=y.transpose(2,1,0)
        rev=[self.modes.index((-m,l)) for m,l in self.modes]
        assert np.max(abs(self.adj[:,rev]-self.adj.conj()))<1.e-9
        self.even=self.adj.real
        # Map degree/order six coefficients u_i (per conjugate wave) to dD.
        self.six=self.even[:,self.b6,:self.c.first].sum(axis=1)*np.sqrt(self.c.rho[:self.c.first])
        return self

    def proj(self):
        # Simultaneous projection of the three dipole spin directions in
        # the even real basis (one of the three is automatically odd).
        c=self.c
        a=self.even.copy()
        direction=c.j*c.scale
        direction/=np.linalg.norm(direction)
        ix=self.l==1
        a[:,ix]-=(a[:,ix]@direction)[...,None]*direction
        return a

    def norm_table(self):
        p=self.proj()
        def n(x):return np.linalg.norm(x.reshape(self.cols,-1),axis=1)
        return np.stack([n(self.adj),n(self.even),n(p),n(p[:,self.l>2]),
                         n(self.six/np.sqrt(2*self.c.rho[:self.c.first]))],axis=1)

    def tangent(self,y,steps=32,feedback=True):
        # J times a tangent, in normalized units.
        k=self.fld
        D=self.Dt.transpose(0,2,1)
        def rhs(v,op):
            A,B=op
            out=A.conj().transpose(0,2,1)@v
            if feedback:
                dH=(D@v[:,k].transpose(1,0,2)).transpose(1,0,2)
                out+=B[:,k,:].conj().transpose(0,2,1)@dH
            return out
        dt=T/steps
        y=y.copy()
        start=self.linear(0.)
        for i in range(steps):
            mid=self.linear(T*(i+.5)/steps)
            end=self.linear(T*(i+1)/steps)
            a=rhs(y,start)
            b=rhs(y+a*dt/2,mid)
            d=rhs(y+b*dt/2,mid)
            e=rhs(y+d*dt,end)
            y+=dt/6*(a+2*b+2*d+e)
            start=end
        return y

    def terminal(self,steps=32,feedback=True):
        from shots import alpha
        c=self.c
        assert self.modes==c.basis
        a=c.first
        y=np.zeros((self.n,self.M,a),complex)
        for k in self.b6:
            # unit column wrt sqrt(2 rho) x
            y[np.arange(a),k,np.arange(a)]=1/np.sqrt(2)
        v=self.tangent(y,steps,feedback)
        R=np.exp(1j*alpha*c.m[c.pos])
        return np.sqrt(8)*(v[:,c.pos]*R[None,:,None]).imag.reshape(-1,a)

"""Static Newton eigenvalues and finite trial-space tests of the odd wave form.
All grids are floating point. Values are samples, never certified bounds.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre
from star import Star

def static(g,n):
    z,wt=roots_legendre(n)
    r=(z+1)*g.R/2
    wt*=g.R/2
    y,m=g.ym(r)
    rho=g.c*y**g.n
    n0=g.n*g.c*y**(g.n-1)
    U=m/r**2
    weight=4*np.pi*r*r*n0*wt
    ratio=np.minimum.outer(r,r)/np.maximum.outer(r,r)
    def green(l):
        return ratio**l/((2*l+1)*np.maximum.outer(r,r))
    vals=[]
    for l in [1,2,4,8]:
        K=green(l)*np.sqrt(np.outer(weight,weight))
        w,V=eigh(K,subset_by_index=(n-2,n-1))
        if l==1:
            a=U*np.sqrt(weight)
            defect=np.linalg.norm(a-K@a)/np.linalg.norm(a)
            alignment=abs(V[:,-1]@a)/np.linalg.norm(a)
            assert alignment>.99999 and w[0]<.9
            print('dipole mesh, second eigenvalue, defect',n,w[0],defect)
        else:
            assert w[-1]<min(3/(2*l+1),np.max(4*np.pi*r*r*n0)/(l*(l+1)))
        vals.append(float(w[-1]))
    # Odd trial g=p*(v.a(x)). Then Dg/p=v^T sym(grad a)v-grad U.a.
    # For a=grad(B(r)Y_l), compute the form by isotropic moment integration.
    # The projection below uses measured momentum, not removal of the first eigenvector.
    def trial(l):
        L=l*(l+1)
        terms=l+2*np.arange(5)
        B=(r[:,None]/g.R)**terms
        r1=r[:,None]
        b=B*terms/r1
        b2=b*(terms-1)/r1
        lap=b2+2*b/r1-L*B/r1**2
        force=U[:,None]*b
        src=rho[:,None]*lap-n0[:,None]*force
        vwt=r**2*wt
        def ip(f,h,w):
            return f.T@((w*vwt)[:,None]*h)
        # Angular integral of the squared spatial Hessian via the sphere Bochner identity.
        A=b/r1
        C=B/r1**2
        P=rho*y/(g.n+1)
        hess=(ip(b2,b2,P)+2*L*ip(A-C,A-C,P)+2*ip(A,A,P)
              -L*(ip(A,C,P)+ip(C,A,P))+L*(L-1)*ip(C,C,P))
        D2=ip(lap,lap,P)+2*hess-ip(force,lap,rho)-ip(lap,force,rho)+ip(force,force,n0)
        source=src*vwt[:,None]
        gravitational=4*np.pi*source.T@green(l)@source
        R=eigh(D2-gravitational,D2,eigvals_only=True)
        if l==1:
            # r Y_1 is a linear coordinate, so the first column is translation.
            # Momentum component = -integral of r Y_1 times the source.
            q=(vwt*r)@src
            T=np.eye(5)[:,1:]
            T[0,:]=-q[1:]/q[0]
            assert np.max(abs(q@T))<1e-12
            projected=eigh(T.T@(D2-gravitational)@T,T.T@D2@T,eigvals_only=True)
            assert abs(R[0])<.002 and projected[0]>.02
            print('translation, momentum-free Ritz min',R[0],projected[0])
        else:
            print('ell, odd Ritz min',l,R[0])
            assert R[0]>=1-3/(2*l+1)-.001
    if n==512:
        for l in [1,2,4]:trial(l)
    print('q1 q2 q4 q8',vals)
    return abs(vals[0]-1),defect
if __name__=='__main__':
    for k in [1.15,1.5,2.5,3.15]:
        g=Star(k)
        print('k R M',k,g.R,g.M)
        n=512 if k>3 else 256
        a=np.array(static(g,n))
        b=np.array(static(g,2*n))
        assert np.max(b/a)<.31 and max(b)<.0002
    print('PASS sampled Antonov checks. Finite trial quotients are not spectral lower bounds.')


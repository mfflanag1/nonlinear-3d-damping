"""Independent diagnostics for simultaneous action dilation.
Displace the turns of observing orbits, never the source or star.
"""
from shots import model, np, T, Rows, solve_ivp

def energy(c,d,flow):
    K=c.data[0]
    plus,jp=K.shifted(d)
    minus,jm=K.shifted(-d)
    e=np.where(c.l%2==0)[0]
    # X acts on the first variable only. Symmetrize after pairing.
    M=np.stack([K(l) for l in c.l[e]])
    A=np.stack([(plus(l)-minus(l))/(2*d) for l in c.l[e]])
    B=np.stack([(plus(l)/jp[:,None]-minus(l)/jm[:,None])/(2*d) for l in c.l[e]])
    defect=np.max(abs(A+A.transpose(0,2,1)+M))/np.max(abs(M))
    jdiff=np.max(abs((np.log(jp)-np.log(jm))/(2*d)-2))
    def qform(a,f):return np.einsum('mi,mij,mj',a.conj(),f,a).real
    P=[]
    for t in np.linspace(0,T,7):
        q=flow.sol(t).reshape(c.seed.shape)[e]
        h=qform(q,M)
        P.append([h,-qform(q,c.j[:,None]*B)/h,-qform(q,A)/h])
    h,v,bad=np.array(P).T
    assert max(abs(h/h[0]-1))<1.e-10
    print(f'  d {d:.1e} j_defect {jdiff:.4e} Green_defect {defect:.4e} '
          f'ratio {min(v):.8f} {max(v):.8f} frozen_j {bad[0]:.7f}')
    assert np.min(v)>1.5 and max(bad)<1
    return B

def identity(c,d,flow):
    # Test DC^{-1} X C = J grad int (XH)(s,C_s x) ds on fixed paths.
    r=Rows(c)
    r.flow=flow
    r.k=1
    z=np.linspace(.04,.53,r.o)[:,None]
    p=np.linspace(.09,.78,r.o)[:,None]
    def integrate(u,field,obs=None):
        def f(t,y):
            r.D=field
            a=r.rhs(t,y,1).reshape(u.shape)
            if obs is not None:
                r.D=obs
                dv=r.rhs(t,y,1).reshape(u.shape)
                # H= z p_dot - action_dot
                a[6]=y.reshape(u.shape)[1]*dv[0]-dv[6]
            return a.ravel()
        sol=solve_ivp(f,(0,T),u.ravel(),rtol=1.e-12,atol=1.e-14,method='DOP853')
        assert sol.success
        return sol.y[:,-1].reshape(u.shape)
    def init(p,z):return np.stack([p,z,0*p+1,0*p,0*p,0*p+1,0*p])
    def scaled(s):
        row,j=c.data[0].shifted(s)
        return np.stack([(-row(l)/(c.lam*j[:,None]))[:r.o] for l in r.l])
    plus,minus=scaled(d),scaled(-d)
    H=r.D.copy()
    XH=(plus-minus)/(2*d)
    u=init(p,z)
    _,_,a,b,k,e,_=integrate(u,H)
    P,Z=(integrate(u,plus)[:2]-integrate(u,minus)[:2])/(2*d)
    left=np.stack([e*P-b*Z,-k*P+a*Z])
    h=1.e-5
    def val(p,z):return integrate(init(p,z),H,XH)[6]
    right=np.stack([val(p,z+h)-val(p,z-h),val(p-h,z)-val(p+h,z)])/(2*h)
    err=np.max(abs(left-right))
    neg=np.max(abs(np.stack([P,Z])-right))
    print(f'  path d {d:.1e} size {np.max(abs(left)):.7e} error {err:.5e} missing_pullback {neg:.5e}')
    assert err<1.e-4 and neg>1.e-3

if __name__=='__main__':
    for r0 in [.265,.12,.06]:
        c=model(12,3,440,22,panels=512,r0=r0)
        flow=c.integrate(c.seed)
        print('R',r0)
        for d in (2.e-4,5.e-5):
            energy(c,d,flow)
            identity(c,d,flow)

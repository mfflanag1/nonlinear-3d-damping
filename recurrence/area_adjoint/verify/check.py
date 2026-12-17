"""Test early coupled backward responses including unrestricted signed modes."""
from shots import np, T, model, shot, roots_legendre, launch, Rows
from adjoint import Response

def check(n,L,panels):
    c=model(L,n,440,32 if panels is None else 22,panels=panels)
    a=c.first
    x=9.3426643098e-5
    s=shot(c,x)
    w=np.zeros((a,2,3))
    w[0,:,0]=w[-1,:,1]=[1,-1]
    w[:,:,2]=w[:,:,0]-w[:,:,1]
    print(f'n {n} L {L} panels {panels} contrast {s.gaps[0,0]-s.gaps[-1,0]:+.9e}')
    J=Response(s,w=w,full=True)
    z,u=roots_legendre(20)
    bounds=sum(v*T/2*np.linalg.norm(J.matrices(T*(1+t)/2)[2].reshape(-1,3),axis=0)
               for t,v in zip(z,u))
    print('instantaneous integral separate_sum, contrast',*(f'{b:.9e}' for b in [sum(bounds[:2]),bounds[2]]))
    prev=None
    for count in [16,32,64]:
        J.backward(count)
        diff=np.linalg.norm(J.adj-prev) if prev is not None else 0.
        print(f'  steps {count} change {diff:.5e} contrast norms all even spin_free above_2 first_six',
              *(f'{v:.9e}' for v in J.norm_table()[2]))
        prev=J.adj.copy()
    assert np.max(abs(J.adj[2]-J.adj[0]+J.adj[1]))<5.e-12
    print('  separate sum projected sixth',sum(J.norm_table()[:2,-1]))
    K=Response(s).backward(64)
    assert np.linalg.norm(K.six[[0,-1]]-J.six[:2])<1.e-11
    print(f'  sixth at center for common shift {K.six[a//2].sum():+.10e}')
    bad=Response(s).backward(40,feedback=False)
    dx=np.cos(np.arange(a))
    pred=K.six@dx
    for h in (1.e-4,2.e-5):
        fd=(shot(c,x+h*dx,z0=s.z).gaps-shot(c,x-h*dx,z0=s.z).gaps).ravel()/(2*h)
        err=np.max(abs(fd-pred))
        neg=np.max(abs(fd-bad.six@dx))
        print(f'  step {h:g} max error {err:.5e} drop feedback {neg:.5e}')
        assert err<1.e-6 and neg>1.e-5
    # Independent random real launch in every background mode, all patches.
    rng=np.random.default_rng(406)
    y=rng.normal(size=c.seed.shape)
    y[c.neg]=y[c.pos]
    y/=np.linalg.norm(y)
    h=1.e-5
    values=[]
    for sign in [-1,1]:
        v=launch(c,x)+sign*h*c.scale*y
        flow=c.integrate(v,rtol=3.e-13)
        values.append(Rows(c).shoot(flow,z0=s.z).gaps[:,0])
    d=(values[1]-values[0])/(2*h)
    err=np.max(abs(d-np.einsum('ijk,jk->i',K.even,y)))
    print(f'  all background modes error {err:.5e}')
    assert err<1.e-6

if __name__=='__main__':
    check(3,12,None)
    check(3,12,384)

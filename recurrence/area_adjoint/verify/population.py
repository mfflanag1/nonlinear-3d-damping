"""Least squares on the entire retained terminal population, for comparison."""
from shots import Rows, shot, launch, np, model, T, norm6
from adjoint import Response

def target(c,flow):
    return np.sqrt(8)*(c.odd(flow.sol(T).reshape(c.seed.shape))/c.scale).T.ravel()

def fit(n,L=12,panels=384):
    c=model(L,n,440,22,panels=panels)
    s=Rows(c)
    a=c.first
    w=np.sqrt(2*c.rho[:a])
    x=np.full(a,9.28e-5)
    print(f'n {n} L {L} panels {panels}')
    for j in range(3):
        s.flow=c.integrate(launch(c,x))
        F=target(c,s.flow)
        s.k=2
        p=Response(s,w=np.zeros((a,2,1)))
        M=p.terminal(48)
        V=np.linalg.svd(M,compute_uv=False)
        y=np.linalg.lstsq(M,-F,rcond=1.e-12)[0]
        print(f'{j} L2 {norm6(c,x):.7e} peak {max(abs(x)):.7e} terminal {np.linalg.norm(F):.9e} '
              f'smin {V[-1]:.7f} smax {V[0]:.7f} update {np.linalg.norm(y):.5e} predicted {np.linalg.norm(M@y+F):.9e}')
        if j==0:
            d=np.cos(np.arange(a))
            h=2.e-6
            fd=(target(c,c.integrate(launch(c,x+h*d)))-target(c,c.integrate(launch(c,x-h*d))))/(2*h)
            err=np.linalg.norm(fd-M@(w*d))
            neg=np.linalg.norm(fd-p.terminal(feedback=False)@(w*d))
            print(f'  derivative error {err:.5e} no feedback {neg:.5e}')
            assert err<1.e-6 and neg>.1
        x+=y/w
    assert np.linalg.norm(y)<1.e-9 and V[-1]>.8 and np.linalg.norm(F)>.001
    s=shot(c,x,s)
    final=target(c,s.flow).reshape(3,a,len(c.pos))
    print('  patch contributions',*(f'{np.linalg.norm(q):.8e}' for q in final))
    by=np.linalg.norm(final.reshape(-1,len(c.pos)),axis=0)
    print('  leading modes (l,m,norm)',*((c.basis[m][1],c.basis[m][0],f'{by[i]:.5e}')
                for i in np.argsort(-by)[:5] for m in [c.pos[i]]))
    print(f'  area max {np.max(abs(s.gaps)):.8e} normal equation error {np.linalg.norm(M.T@F):.5e}')

if __name__=='__main__':
    fit(3)
    fit(3,L=16,panels=768)
    fit(5)

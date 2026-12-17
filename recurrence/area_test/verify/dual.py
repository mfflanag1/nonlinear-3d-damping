"""Instantaneous response on the three-patch quadrature, all even orders.
Use (3) on a pair of observers. Excludes growth and remainder terms.
"""
from area import T,alpha,Trial,Map,solve_ivp,roots_legendre,np,redirect_stdout,StringIO
from scipy.special import eval_legendre
from pathlib import Path

def tracks(c,flow,i,times):
    m=Map(c,flow,obs=i)
    p=np.array([0.,np.pi/2])
    z,E,*_=m.graph(p,np.array([.31,.80]),tol=7.e-13,steps=10)
    assert max(abs(E))<1.e-8
    m.rows=2
    v=np.array([p,z])
    vec=[]
    for j in range(6):
        lo,hi=(0.,T) if j%2==0 else (T,0.)
        path=solve_ivp(m.vel,(lo,hi),v.ravel(),rtol=5.e-13,atol=1.e-14,method='DOP853',dense_output=True)
        assert path.success
        v=path.y[:,-1].reshape(2,2).copy()
        v[0]=(2*alpha if j%2==0 else 0.)-v[0]
        lon,h=path.sol(times).reshape(2,2,-1)
        R=np.sqrt(1-h*h)
        vec.append(np.stack([R*np.cos(lon),R*np.sin(lon),h],axis=-1))
    assert max(abs(v[0]-p+2*np.pi))<1.e-9 and max(abs(v[1]-z))<1.e-9
    return np.concatenate(vec).transpose(1,0,2)

def probe(n,L,cells,zero,quad):
    with redirect_stdout(StringIO()):
        c=Trial(L,cells,18 if cells==220 else 32,n)
    a=n*n
    q=c.seed.copy()
    for sig in (-1,1):
        q[c.basis.index((6*sig,6)),:a]+=zero*(c.j*abs(c.b))[:a]
    flow=c.integrate(q,T,rtol=3.e-13)
    x,w=roots_legendre(quad)
    times=(1+x)*(T/2)
    idx=np.array([0,a-1])
    paths=np.concatenate([tracks(c,flow,i,times) for i in idx],axis=1)
    dot=np.clip(paths@paths.transpose(0,2,1),-1,1)
    signs=np.tile([-1.,1.],6)
    # Each patch has mass one in the input norm, q_i=j_i |b_i| u_i.
    rho=c.dirs.sum(axis=1)
    assert np.allclose(rho.reshape(3,a).sum(axis=1),1.)
    scale=c.j*abs(c.b)/np.sqrt(rho)
    K=c.data[0]
    gram=np.zeros((quad,2,2))
    contrast=np.array([1.,-1.])
    result=[]
    for l in range(2,66,2):
        k=K(l)[idx]*scale/(c.j[idx,None]*c.lam)
        poly=eval_legendre(l,dot).reshape(quad,2,12,2,12)
        gram+=(2*l+1)*(k@k.T)*np.einsum('tiujv,u,v->tij',poly,signs,signs)
        assert np.min(np.linalg.eigvalsh(gram))>-1.e-9
        if l in (6,12,24,40,64):
            both=w@np.sqrt(contrast@gram@contrast)*T/2
            separate=w@np.sqrt(np.diagonal(gram,axis1=1,axis2=2)).sum(axis=1)*T/2
            result.append(both)
            print(f'n={n} L={L} mesh={cells} time={quad} dual_cut={l} signed {both:.8e} separate {separate:.8e} ratio {both/separate:.5f}')
    assert 0.02<both/separate<0.04 and min(np.diff(result))>0
    return np.array(result)

if __name__=='__main__':
    logs=Path(__file__).with_name('tune.log').read_text().splitlines()
    for row in logs:
        if not row.startswith('L='):continue
        pieces=row.split()
        a,b,n,s=int(pieces[0][2:]),int(pieces[1][6:]),int(pieces[3][0]),float(pieces[-1])
        values=probe(n,a,b,s,20)
        if a==12 and b==440 and n==3:
            finer=probe(n,a,b,s,40)
            assert max(abs(finer/values-1))<1.e-6
    assert len([r for r in logs if r.startswith('L=')])==4
    print("PASS shared-field contrast through degree 64 and time refinement")

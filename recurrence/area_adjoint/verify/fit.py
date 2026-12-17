"""Fit one area per training node, then recompute the same field on holdouts."""
from shots import model, Rows, gaussgrid, np, shot, norm6, defect
from adjoint import Response

def fit(n,L=12,panels=384):
    c=model(L,n,440,22,panels=panels)
    grid=Rows(c)
    a=c.first
    z=None
    W=np.sqrt(2*c.rho[:a])
    x=np.full(a,9.28e-5)
    print(f'n {n} L {L} panels {panels}')
    for j in range(5):
        s=shot(c,x,grid,z0=z)
        D=s.gaps[:,0]
        odd=np.linalg.norm(defect(c,s.flow))
        print(f'  step {j} area_inf {max(abs(D)):.5e} l2_raw {np.linalg.norm(D):.5e}'
              f' norm {norm6(c,x):.6e} peak {max(abs(x)):.6e} odd {odd:.8e}')
        if max(abs(D))<1.e-12 or j==4:break
        z=s.z
        g=Response(s).backward(36)
        u,f,v=np.linalg.svd(g.six/W)
        raw=-v.T@((u.T@D)/f)/W
        keep=f>1.e-5
        dx=-v[keep].T@((u[:,keep].T@D)/f[keep])/W
        print(f'  raw_L2 {norm6(c,raw):.5e} raw_peak {max(abs(raw)):.5e} retained {sum(keep)}')
        x+=dx
    print('  x per conjugate wave')
    for v in x.reshape(n,n):print('  '+' '.join(f'{x:+.9e}' for x in v))
    points=np.vstack([gaussgrid(n),gaussgrid(4)])
    s=shot(c,x,Rows(c,points),(0.,np.pi/2,np.pi/12,np.pi/4,np.pi/6),rtol=4.e-13)
    print('  order 0, pi/2, pi/12, pi/4, pi/6. areas relative to 0')
    for label,y in [('train',slice(a)),('unseen',slice(a,None))]:
        def mx(x):return ' '.join(f'{v:.4e}' for v in np.max(abs(x[y]),axis=0))
        print(f'  {label} area {mx(s.gaps)} height {mx(s.E)} trace-2 first_two {mx(s.trace[:,:2])}')
    print(f'  weakest sampled twist {min(abs(s.twist.ravel())):.5g}')
    if n==3:
        assert max(abs(s.gaps[:a,0]))<1.e-11
        assert max(abs(s.gaps[a:,0]))>1.e-7 and np.max(abs(s.E[:a,2:]))>1.e-8
        assert .007<odd<.009
    return x

if __name__=='__main__':
    fit(3)
    fit(3,L=16,panels=768)
    fit(5)

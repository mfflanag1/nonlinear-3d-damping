"""Assess stability before inverting the discrete area derivative."""
from shots import model, shot, np, norm6
from adjoint import Response

def row(n=3,p=384,L=12,o=22,cells=440,angles=144,sub=6):
    c=model(L,n,cells,o,panels=p,occ_angles=angles,sub=sub)
    s=shot(c,9.3426643098e-5)
    W=np.sqrt(2*c.rho[:c.first])
    M=Response(s).backward(40).six
    f=np.linalg.svd(M/W,compute_uv=False)
    d=np.linalg.solve(M,-s.gaps[:,0])
    assert np.max(abs(M@d+s.gaps[:,0]))<1.e-10
    print(f'{n} {L:2} {cells:4} {o:2} {angles:3} {sub:2} {str(p):>4} '
          f'{c.lam:.9f} {s.gaps[0,0]-s.gaps[-1,0]:.6e} {s.gaps[c.first//2,0]:+.5e} '
          f'{f[0]:.6g} {f[-1]:.5e} {norm6(c,d):.5e} {np.max(abs(d)):.5e}')

if __name__=='__main__':
    print('n L cells order angles sub band lambda contrast center s_max s_min raw_L2 raw_infty')
    for k in [440,880]:row(p=None,o=32,cells=k)
    for p in (16,64,192,384,768,1536):row(p=p)
    row(L=16)
    row(o=28,cells=720,angles=288,sub=10)
    for p in (192,384,768,1536):row(n=5,p=p)

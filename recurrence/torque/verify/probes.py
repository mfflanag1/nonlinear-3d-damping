"""Solve the three rows using physical-time orbit samples and direct frame torques."""
import numpy as np
from scipy.special import eval_legendre, roots_legendre
from turns import Star, kappa

eps=.60
star=Star(2.)
def bump(x):
    return np.exp(1-1/np.maximum(1.e-7,1-x*x))
def orbit(E,N):
    # Eccentric anomaly from the clock, not true angle quadrature.
    M=(np.arange(N)+.5)*2*np.pi/N
    e=1+2*E
    u=M.copy()
    for i in range(7): u-=(u-e*np.sin(u)-M)/(1-e*np.cos(u))
    assert np.max(abs(u-e*np.sin(u)-M))<1.e-12
    x,y=(np.cos(u)-e)/(-2*E),np.sqrt(1-e*e)*np.sin(u)/(-2*E)
    return np.hypot(x,y),np.arctan2(y,x)
def rows(E1,E2,width,order,N,wrong=False):
    g,w=roots_legendre(order)
    E=np.repeat([E1,E2],order)+width*np.tile(g,2)
    mass=np.tile(w*bump(g),2)
    mass/=sum(mass)
    z,weight=roots_legendre(12)
    beta=np.arange(32)*2*np.pi/32
    z,beta=np.broadcast_arrays(z[:,None],beta)
    area=np.broadcast_to(weight[:,None]/64,z.shape).ravel()
    A=np.sqrt(1-z.ravel()**2)
    b=beta.ravel()
    D=A*A*np.cos(2*b)
    wt=area*(1+eps*D)
    assert abs(wt.sum()-1)<1.e-13
    allr,allphi=map(np.array,zip(*(orbit(x,N) for x in E)))
    # Potential of the combined quadrupole via inner and outer shell moments.
    q=allr.ravel()
    index=q.argsort()
    x=q[index]
    density=(mass[:,None]*np.cos(2*allphi)/N).ravel()[index]
    left=np.cumsum(density*x*x)
    right=np.cumsum((density/x**3)[::-1])[::-1]-density/x**3
    potential=np.empty_like(q)
    potential[index]=-(left/x**3+right*x*x)/5
    U2=potential.reshape(allr.shape)
    mat=np.zeros((5,4))
    analytic=0.
    for E0,m,r,phi,v2 in zip(E,mass,allr,allphi,U2):
        t=b[:,None]-phi
        d=A[:,None]*np.cos(t)
        d1=A[:,None]*np.sin(t)
        weight=np.ones(N) if not wrong else 1/r**2
        weight/=weight.sum()
        def torque(l):
            return weight*d1*l*(eval_legendre(l-1,d)-d*eval_legendre(l,d))/(1-d*d)
        # Four compact radial bumps, last two beyond first band's apocenter.
        P=np.array([bump((r-c)/w0) for c,w0 in
                    [(1.25,.14),(1.795,.12),(2.055,.108),(2.37,.13)]])
        sample=torque(4)
        read=sample@P.T
        halo=torque(2)@(eps*v2)
        factors=[sample@r**-5,torque(6)@r**-7,halo,torque(8)@r**-9,torque(2)@r**-3]
        mat+=m*kappa(star,E0)*((np.array(factors)*wt)@read)
        # Separate sign and factor check by the signed wire energy and cos(4 phi).
        energy=(v2@np.cos(2*phi))/N/5
        assert energy<0
        analytic+=m*kappa(star,E0)*eps**2*(4/9)*(15/4)*energy*(P@np.cos(4*phi))/N
    if not wrong: assert np.linalg.norm(mat[2]-analytic)<1.e-14
    return mat
for width in (0.,.003):
    M=rows(-.35,-.29,width,6,360)
    norm=np.linalg.norm(M[:3],axis=1)
    B=M[:3]/norm[:,None]
    s=np.linalg.svd(B,compute_uv=False)
    x=np.linalg.lstsq(B,[0.,0.,-1.],rcond=None)[0]
    x/=np.max(abs(x))
    print(f'width {width:.3f} unit-row singular values',*(f'{v:.5f}' for v in s))
    print('  normalized radial weights',*(f'{v:.6f}' for v in x))
    print('  raw response norms',*(f'{v:.4e}' for v in norm))
    assert s[-1]>.005 and np.linalg.norm(M[3:])<2.e-13
    assert np.linalg.norm((M@x)[:2])<1.e-14 and (M@x)[2]<-1.e-8
    if width:
        B2=rows(-.35,-.29,width,10,720)
        err=abs((B2@x)[:2])/norm[:2]
        sig=(B2@x)[2]
        off=x.copy()
        off[0]+=.12
        print('  refined cancellation',*(f'{q:.4g}' for q in err),'signal',f'{sig:.8g}')
        print('  shifted coefficient errors',*(f'{v:.4g}' for v in abs((B@off)[:2])))
        assert max(err)<.003 and sig<0 and abs(sig/(M@x)[2]-1)<.02
        assert min(abs((B@off)[:2]))>.005
    else:
        wrong=rows(-.35,-.29,width,2,360,True)
        one=rows(-.35,-.35,width,2,360)
        s1=np.linalg.svd(one[:3]/norm[:,None],compute_uv=False)[-1]
        print(f'  one-energy sv_min {s1:.2e} false clock W2 residual {np.linalg.norm(wrong[-1]):.3g}')
        assert s1<1.e-10 and np.linalg.norm(wrong[-1])>1.e-5
print('PASS direct time and orientation integrals, rank, interior cancellation and mistuned controls')

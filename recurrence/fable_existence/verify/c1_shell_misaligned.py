"""Control: kink at Omega = om + sig*(L-0.85)/0.05 with sig = kappa*a*0.5, i.e. misaligned across L by an amount proportional to
the shell's own size (what happens if one ignores the shell's gravity). Claim: sup over z of the top eigenvalue is
~ kappa*(2a log(1/sig)+const) and tends to 0, so no growing mode for small kappa. Aligned shells: it always passes 1.
Panels are graded around BOTH the kink and Re z, for every L and z."""
import numpy as np, c1_shell_kepler as C
from numpy.polynomial.legendre import leggauss
om,Dl=C.om,C.Dl; xg,wg=leggauss(8)
def panels(points):
    ed={-Dl,Dl}
    for p,h in points:
        e=h
        ed.add(min(max(p,-Dl),Dl))
        while e<2*Dl:
            for q in (p-e,p+e):
                if -Dl<q<Dl: ed.add(q)
            e*=2
    ed=np.array(sorted(ed)); ed=ed[np.concatenate([[True],np.diff(ed)>1e-16])]
    return ((ed[:-1]+ed[1:])/2)[:,None]+(np.diff(ed)/2)[:,None]*xg, (np.diff(ed)/2)[:,None]*wg
def top(x,y,sig,w,nL=10,N=30,Mm=3):
    xl,wl=leggauss(nL); Ls=(C.L1+C.L2)/2+(C.L2-C.L1)/2*xl; K=0
    for L,wL in zip(Ls,(C.L2-C.L1)/2*wl):
        k=sig*(L-0.85)/0.05; s,ws=panels([(k,min(w,y)/2),(x,y/2)]); s,ws=s.ravel(),ws.ravel(); sg=s-k; P=np.sqrt(sg**2+w*w)
        dF=C.bump(np.array([(L-.85)/.05]))[0]*(C.dbump(s/Dl)/Dl*P+C.bump(s/Dl)*sg/P); S=C.Smat(om+s,0*s+L,N,Mm,nu=80); z=om+x+1j*y
        for m in range(1,Mm+1): K=K+np.einsum('oi,o,oj->ij',S[m-1],ws*wL*dF*32*np.pi*L*(om+s)/(m*m*(om+s)**2-z*z),S[m-1],optimize=True)
    return max(np.linalg.eigvals(K).real)
a=1.40995538; print(" kappa*a   sig      sup_x kappa*top at y=1e-3 sig, 1e-5 sig   kappa*(2a log(Dl/sig))   aligned value at y=1e-5 sig")
for ka in (0.30,0.15,0.08,0.04,0.02):
    kap=ka/a; sig=0.5*ka; xs=np.linspace(-1.2*sig,1.2*sig,13) if sig<Dl/1.3 else np.linspace(-Dl,Dl,13)
    v=[max(kap*top(x,f*sig,sig,1e-9) for x in xs) for f in (1e-3,1e-5)]
    print(f"{ka:7.2f} {sig:8.4f}   {v[0]:10.4f} {v[1]:10.4f}   {kap*2*a*np.log(Dl/sig):14.4f}   {kap*top(0.,1e-5*sig,0.,1e-12):18.4f}")

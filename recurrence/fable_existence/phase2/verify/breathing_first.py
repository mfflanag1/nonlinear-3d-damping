import numpy as np, time, sys; from breathing_shell import *
t=time.time(); nL,Np,Nf=map(int,sys.argv[1:4]); al=1+1/(30+G); s=Shell(nL=nL,Np=Np,Nf=Nf,alpha=al)
ks=brentq(lambda k:s.linear(k)-1,0.03,0.036,xtol=1e-9); lam,Re,X=s.linear(ks,True); X=X/np.sqrt(np.mean(X**2)); s.precond(Re,ks); k=ks; aold=0
print(f'grid {nL} {Np} {Nf}: kappa* {ks:.8f}',round(time.time()-t,1),'s',flush=True)
for a in map(float,sys.argv[4:]):
    R=s.full(Re)+(a*X if aold==0 else (R-s.full(Re))*a/aold); R,k,h=s.solve(a,X,R,k,Re); aold=a; c=abs(np.fft.fft2(R,axes=(1,2)))/(s.Np*s.Nf)
    f=s.mu(np.full_like(R[:,:1,:].repeat(s.Np,1),1.0),R)[0,0]   # enclosed shell mass fraction at radius 1 through the cycle
    print(f'  amplitude {a:6.4f} kappa {k:.8f} shift/a^2 {(k-ks)/a**2:9.4f} mass inside r=1 varies {f.min():.5f}..{f.max():.5f} residuals',' '.join('%.0e'%x for x in h),'last modes psi %.0e phi %.0e'%(c[:,Np//2].max(),c[:,:,Nf//2].max()),round(time.time()-t,1),'s',flush=True)

"""Several nested tori per angular momentum with different irrational frequency ratios (a discrete version of the Lipschitz law)."""
import numpy as np, time, sys; from breathing_shell import *
t=time.time(); nL,Np,Nf=map(int,sys.argv[1:4]); ratios=[1+1/(n+G) for n in (30,22,17)]; s=Shell(nL=nL,Np=Np,Nf=Nf,alpha=ratios[0],ratios=ratios)
ks=[0.01,0.02,0.03,0.035,0.04,0.045,0.05]; ev=[]
for k in ks:
    ev.append(s.linear(k)); print('kappa',k,'eigenvalue',round(ev[-1],5),'%.0e'%s.eqres,round(time.time()-t,1),'s',flush=True)
    if ev[-1]>1: break
i=len(ev)-1; kc=brentq(lambda k:s.linear(k)-1,ks[i-1],ks[i],xtol=1e-7); lam,Re,X=s.linear(kc,True); X=X/np.sqrt(np.mean(X**2)); s.precond(Re,kc); k=kc; a0=0; print(f'kappa* {kc:.7f}',round(time.time()-t,1),'s',flush=True)
for a in (0.0005,0.001,0.002,0.004):
    R=s.full(Re)+(a*X if a0==0 else (R-s.full(Re))*a/a0); R,k,h=s.solve(a,X,R,k,Re); a0=a; c=abs(np.fft.fft2(R,axes=(1,2)))/(s.Np*s.Nf); osc=np.max(abs(R-R.mean(2,keepdims=True)))
    gap=min((R[nL*(i):nL*(i+1)].max(1)-R[nL*(i+1):nL*(i+2)].max(1)).min() for i in range(2))
    print(f'  amplitude {a:6.4f} kappa {k:.7f} residuals',' '.join('%.0e'%x for x in h),f'| oscillation {osc:.4f}, smallest gap between nested tori at the outer edge {gap:.4f} | last modes %.0e %.0e'%(c[:,Np//2].max(),c[:,:,Nf//2].max()),round(time.time()-t,1),'s',flush=True)

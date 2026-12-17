"""How small is the growth rate at a given RELATIVE velocity-gradient size?  Star k=3/2, M=1, radius 0.30 (inside the shell of
c1_shell_kepler.py).  rel = sup|grad_v S| / sup|grad_v f0|.  gamma = exp(-1/(2 kappa a) - 2.862) (asymptotic law checked there)."""
import numpy as np, c1_shell_kepler as C
from scipy.integrate import solve_ivp
from scipy.special import beta as B
k=1.5; n=k+1.5; a0=1/(16*np.pi**2*np.sqrt(2)*B(k+1,1.5))
sol=solve_ivp(lambda x,y:[y[1],-max(y[0],0)**n-2*y[1]/x],[1e-6,20],[1-1e-12/6,-1e-6/3],events=lambda x,y:y[0],rtol=1e-11,atol=1e-13)
X=sol.t_events[0][0]; Mc=X*X*abs(sol.y_events[0][0][1]); lam=0.30/X; mu=1/Mc; V2=mu/lam; fs=mu**-.5*lam**-1.5
y=np.linspace(0,1,2001)[1:]; # at centre theta=1: f=a0 (theta-v^2/2)^k ; grad_v f = k a0 (..)^(k-1) v, sup over v for each theta<=1 is attained at theta=1
v=np.linspace(0,np.sqrt(2),20001); gv=(k*a0*np.maximum(1-v*v/2,0)**(k-1)*v).max()*fs/np.sqrt(V2)
# the same law check: 4 pi int f v^2 dv = theta^n/(4 pi)
m=4*np.pi*np.trapezoid(a0*np.maximum(1-v*v/2,0)**k*v*v,v) if hasattr(np,'trapezoid') else 4*np.pi*np.trapz(a0*np.maximum(1-v*v/2,0)**k*v*v,v)
print(f"normalisation check rho(0)*4pi = {4*np.pi*m:.8f} (should be 1)")
# sup of |grad_v S|/kappa over the shell (w->0)
s=np.linspace(-C.Dl,C.Dl,801)[1:-1]; L=np.linspace(C.L1,C.L2,81)[1:-1]; O,LL=np.meshgrid(1+s,L,indexing='ij'); E=-.5*O**(2/3); ss=O-1
bO,bL=C.bump(ss.ravel()/C.Dl).reshape(O.shape),C.bump((LL.ravel()-.85)/.05).reshape(O.shape)
dO=bL*(C.dbump(ss.ravel()/C.Dl).reshape(O.shape)/C.Dl*abs(ss)+bO*np.sign(ss)); SE=dO*(-3*O**(1/3)); SL=abs(ss)*bO*C.dbump((LL.ravel()-.85)/.05).reshape(O.shape)/.05
best=0
for r in np.linspace(.38,2.0,160):
    p2=2*(E+1/r)-LL**2/r**2; i=p2>0
    if i.any(): vt=LL[i]/r; best=max(best,np.sqrt(p2[i]*SE[i]**2+(vt*SE[i]+r*SL[i])**2).max())
a=1.40995538; print(f"sup|grad_v f0|={gv:.4f}   sup|grad_v S|/kappa={best:.4f}")
print("  rel     kappa      log10(gamma)")
for rel in (1,0.5,0.2,0.1,0.05,0.01): kap=rel*gv/best; print(f"{rel:6.2f} {kap:9.5f} {(-1/(2*kap*a)-2.862)/np.log(10):12.2f}")

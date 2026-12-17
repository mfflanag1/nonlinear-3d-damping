"""Controls for c1_shell_kepler.py.
(1) Zero count of det(1-K(z)) above Im z=eta by winding number: valley must give 2 (z and -conj z), the others 0.
(2) Independent check: time-domain linearised Vlasov-Poisson for the shell (no resolvent, no complex z), fitted growth rate.
(3) Same sup|F'| but Hoelder F' (|s|^(1/2)): K stays bounded up to the real axis, so small kappa has no mode at all."""
import numpy as np, c1_shell_kepler as C
from numpy.polynomial.legendre import leggauss
om=C.om
def uniform_nodes(npan,nL):
    xg,wg=leggauss(6); ed=np.linspace(-C.Dl,C.Dl,npan+1); h=ed[1]-ed[0]
    s=((ed[:-1]+ed[1:])/2)[:,None]+h/2*xg; x,wl=leggauss(nL)
    return s.ravel(),np.tile(h/2*wg,npan),(C.L1+C.L2)/2+(C.L2-C.L1)/2*x,(C.L2-C.L1)/2*wl
def make(shape,shift,npan=260,nL=8,N=24,Mm=3):
    keep=C.nodes; C.nodes=lambda w,nL_=14,**k: uniform_nodes(npan,nL)
    sh=C.Shell(1e-5,N=N,Mm=Mm,shape=shape,shift=shift); C.nodes=keep; return sh
def winding(sh,kap,eta):
    x=np.concatenate([np.linspace(0,0.7,40),np.linspace(0.7,1.3,900)[1:],np.linspace(1.3,12,160)[1:]])
    d=np.array([np.linalg.det(np.eye(sh.N)-sh.K(t+1j*eta,kap)) for t in x]); ph=np.unwrap(np.angle(d))
    return 2*(ph[-1]-ph[0])/(2*np.pi), abs(d).min()
val=make('valley',0.0); kap=0.30/val.a; eta=0.003
print(f"(1) kappa={kap:.5f}, eta={eta}")
for name,shape,shift in [('valley (aligned)','valley',0.),('hump (wrong sign)','hump',0.),('no kink','smooth',0.),('misaligned in L by 0.1','valley',0.1)]:
    n,m=winding(make(shape,shift),kap,eta); print(f"   {name:26s} zeros above eta: {n:8.4f}   min|det|={m:.3e}")
# (2) time domain
def timedomain(kap,w,npan,nL,N,Mm,T,dt,shape='valley'):
    keep=C.nodes; C.nodes=lambda w_,nL_=14,**k: uniform_nodes(npan,nL); sh=C.Shell(w,N=N,Mm=Mm,shape=shape); C.nodes=keep
    nb=sh.S.shape[1]; m=np.arange(1,Mm+1)[:,None]
    # f1=sum a_m e^{i m th}+cc ; a_m'=-i m Om a_m + i m Om F_E psi_m, psi_m=-(1/(m pi)) S_m.g ; G=r psi'
    # Poisson r^2 psi' = enclosed mass  <=> G = -sum_m int 8 pi^2 L T dL dE * (2/(m)) ... obtained variationally:
    # (1/4pi) <G,H> 4pi = -int f1 psi_H, so G_i = -2 Re sum_m int dGam a_m psi_m[phi_i], dGam=8 pi^2 L (2pi/Om) dL dE
    # with F_E dE dGam-weight: use variable c_m=a_m/(F_E) where F_E dE -> -(dF/dOm) dOm (E decreasing in Om).
    W=8*np.pi**2*sh.LL*(2*np.pi/sh.O)*sh.W*(-kap*sh.dF); Psi=-sh.S/(m[:,:,None]*np.pi)   # psi_m for basis phi_i
    ph=np.exp(-1j*m*sh.O*dt); c=np.zeros((Mm,nb),complex); c[0]=1.0
    def G(c): return -2*np.einsum('mo,o,moi->i',c.real,W,Psi,optimize=True)
    out=[]; g=G(c)
    for n in range(int(T/dt)):            # exponential trapezoid (predictor + 2 corrections)
        src=1j*m*sh.O*np.einsum('moi,i->mo',Psi,g); base=ph*(c+dt/2*src); gn=g
        for _ in range(3): cn=base+dt/2*1j*m*sh.O*np.einsum('moi,i->mo',Psi,gn); gn=G(cn)
        c,g=cn,gn; out.append(g)
    return np.array(out),sh
w=1e-3; kap=0.30/val.a
sh=C.Shell(w,N=16,Mm=3); ok,x=sh.solve(kap,0.011); gam=np.exp(x[0]); print(f"(2) resolvent (w={w}): gamma={gam:.6f}, Re z={om+x[1]*gam:.6f}")
for dt in (0.10,0.05):
    T=700; g,s2=timedomain(kap,w,120,6,16,3,T,dt); t=dt*np.arange(1,len(g)+1); e=np.sqrt((g**2).sum(1))
    # two-exponential-free fit: complex demodulation over late window
    i=t>350; z=g[i]@g[-1]; tt=t[i]; A=np.array([z[2:]+0,z[1:-1]]).T
    # linear recurrence z_{n+1}=p z_n - q z_{n-1}
    M=np.column_stack([z[1:-1],-z[:-2]]); p,q=np.linalg.lstsq(M,z[2:],rcond=None)[0]
    lam=np.log(np.roots([1,-p,q]).astype(complex))/dt; lam=lam[np.argmax(lam.imag)]
    print(f"   time domain dt={dt}: growth={lam.real:.6f}  frequency={lam.imag:.6f}   norm ratio e(700)/e(350)={e[-1]/e[len(e)//2]:.3f}")
g,s2=timedomain(kap,w,120,6,16,3,700,0.1,shape='hump'); e=np.sqrt((g**2).sum(1)); print(f"   control hump: max|G| on [600,700] / max on [0,20] = {e[6000:].max()/e[:200].max():.3e}")
# (3) Hoelder
ho=C.Shell(1e-12,shape='holder'); print("(3) Hoelder F'~|s|^(1/2): top real eigenvalue of K(1+iy) per unit kappa")
va=C.Shell(1e-12); 
for y in (1e-2,1e-4,1e-6,1e-8,1e-10): print(f"   y={y:.0e}  Hoelder {ho.eig(1+1j*y,1.).real:10.6f}    valley {va.eig(1+1j*y,1.).real:10.6f}   valley-2a log(1/y) {va.eig(1+1j*y,1.).real-2*va.a*np.log(1/y):10.6f}")

"""Independent check: take one time slice of the periodic solution, follow the boundary curves with a different method
(polygons with 600 markers per curve, RK4 in time), and compare with the periodic solution after many periods.
Controls: the same curves with 70 percent of the shell mass, and the same curves without gravity of the shell in the motion."""
import numpy as np, sys; from breathing_shell import *
nL,Np,Nf,amp=4,25,9,0.02; s=Shell(nL=nL,Np=Np,Nf=Nf,alpha=1+1/(30+G)); ks=brentq(lambda k:s.linear(k)-1,0.03,0.036,xtol=1e-9); _,Re,X=s.linear(ks,True); X=X/np.sqrt(np.mean(X**2)); s.precond(Re,ks); k=ks; a0=0
for a in (0.002,0.005,0.01,0.02): R=s.full(Re)+(a*X if a0==0 else (R-s.full(Re))*a/a0); R,k,h=s.solve(a,X,R,k,Re); a0=a
print('equilibrium radii per L:',' '.join(f'{Re[j].min():.3f}-{Re[j].max():.3f}' for j in range(nL)),'| residual %.0e'%h[-1])
nm=600; ps=2*np.pi*np.arange(nm)/nm; Rh=np.fft.fft2(R,axes=(1,2))/(Np*Nf); Ph=s.D*Rh; em=np.exp(1j*np.outer(ps,s.m))
def slice_(phi): en=np.exp(1j*phi*s.n); return (em@(Rh@en).T).real.T,(em@(Ph@en).T).real.T
def field(r,p,kap):
    M=np.zeros_like(r)
    for j in range(nL):                                                     # area left of r from the polygon, by its upper and lower branch
        i0,i1=np.argmin(r[j]),np.argmax(r[j]); up=np.arange(i0,i0+((i1-i0)%nm)+1)%nm; dn=np.arange(i1,i1+((i0-i1)%nm)+1)%nm; dn=dn[::-1]; tot=0
        for br,sg in ((up,1),(dn,-1)):
            x,y=np.maximum.accumulate(r[j,br]),p[j,br]; C=np.concatenate([[0],np.cumsum((y[1:]+y[:-1])/2*np.diff(x))]); q=np.clip(r.ravel(),x[0],x[-1]); i=np.clip(np.searchsorted(x,q)-1,0,len(x)-2)
            d=q-x[i]; sl=(y[i+1]-y[i])/np.maximum(x[i+1]-x[i],1e-300); M+=sg*s.c[j]*(C[i]+y[i]*d+sl*d*d/2).reshape(r.shape)
    return s.L[:,None]**2/r**3-(1+kap*M)/r**2
def dist(x,y,a,b):                                                           # largest distance of the points (x,y) to the closed polygon (a,b)
    a2,b2=np.roll(a,-1)-a,np.roll(b,-1)-b; i=np.argmin(np.hypot(x[:,None]-a,y[:,None]-b),axis=1); best=np.full(len(x),9.)
    for k_ in (i-1,i): t=np.clip(((x-a[k_])*a2[k_]+(y-b[k_])*b2[k_])/(a2[k_]**2+b2[k_]**2),0,1); best=np.minimum(best,np.hypot(x-a[k_]-t*a2[k_],y-b[k_]-t*b2[k_]))
    return best.max()
ps2=2*np.pi*np.arange(3000)/3000; em2=np.exp(1j*np.outer(ps2,s.m)); fr,fp=(em2@Rh.sum(2).T).real.T,(em2@Ph.sum(2).T).real.T
T=2*np.pi/s.om; nt=240; dt=T/nt; amp_r=np.max(abs(R-s.full(Re)))
for name,kap in (('periodic solution',k),('control 70% mass',0.7*k),('control no shell gravity',0.0)):
    r,p=slice_(0.); r0,p0=r.copy(),p.copy(); out=[]
    for n in range(1,41):
        for _ in range(nt):
            k1r,k1p=p,field(r,p,kap); r2,p2=r+dt/2*k1r,p+dt/2*k1p; k2p=field(r2,p2,kap); r3,p3=r+dt/2*p2,p+dt/2*k2p; k3p=field(r3,p3,kap); r4,p4=r+dt*p3,p+dt*k3p; k4p=field(r4,p4,kap)
            r,p=r+dt/6*(k1r+2*p2+2*p3+p4),p+dt/6*(k1p+2*k2p+2*k3p+k4p)
        if n in (1,5,10,20,40):                                             # distance of the curve (as a set) to the starting curve
            ds=max(dist(r[j],p[j],fr[j],fp[j]) for j in range(nL)); out.append(f'{n}:{ds:.1e}')
    print(f'{name:26s} distance of the boundary curves to the start after n periods  '+'  '.join(out),flush=True)
print('size of the oscillation of r in the periodic solution: %.3f'%amp_r)

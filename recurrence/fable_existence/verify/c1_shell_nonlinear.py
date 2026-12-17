"""Nonlinear spherical Vlasov-Poisson for the self-gravitating shell (star of mass 1 inside, inert by Newton's theorem).
Markers follow the exact characteristics; delta f along a marker is f(0,z0)-F0(E0(z),L), so the static state is exactly steady.
NUMERICAL EVIDENCE ONLY. Usage: python c1_shell_nonlinear.py kappa_times_a  w  T  amp  N  dt  sign(valley=1,hump=-1)  out.npz"""
import sys, numpy as np
import c1_shell_kepler as C, c1_shell_selfconsistent as S
x,w,T,amp,N,dt,sg,out=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),sys.argv[8]
a=1.40995538; kap=x/a; om,Dl=C.om,C.Dl; nL=6
p,s,ws,Lg,wL,hist=S.build(kap,w,nL=nL)                      # static potential of the valley shell
P=lambda q: np.sqrt(q*q+w*w) if sg>0 else np.sqrt(Dl**2+w*w)-np.sqrt(q*q+w*w)
if sg<0: p=S.Pot(0*S.R)                                     # control: hump law in the Kepler field (external static balance)
rg=np.linspace(S.R[0],S.R[-1],42001); Vg=p.V(rg); Mg=1+p.m(rg); h=rg[1]-rg[0]
def lin(tab,r): q=(r-rg[0])/h; i=q.astype(int); f=q-i; return tab[i]*(1-f)+tab[i+1]*f
per=N//nL; rng=np.random.default_rng(1)
g=0.7548776662466927; al=(g,g*g); k=np.arange(per)
R0=[];P0=[];LL=[];IX=[];W=[];FI=[];CO=[]
for i,(L,wl) in enumerate(zip(Lg,wL)):
    xc=np.cos(np.pi*(np.arange(16)+.5)/16); Ec=np.array([S.energy_of(p,om+Dl*q,L) for q in xc]); cE=np.polynomial.chebyshev.chebfit(xc,Ec,15)
    lo,hi=Ec.min()-1e-3,Ec.max()+1e-3; ee=(lo+hi)/2+(hi-lo)/2*xc; Oe=np.array([S.omega(p,e,L) for e in ee]); cO=np.polynomial.chebyshev.chebfit(xc,Oe,15); CO.append((cO,lo,hi))
    # markers: s=Dl*sinh(b xi)/sinh(b), xi,theta from the R2 sequence
    b=4.0; xi=2*((k*al[0]+.5+.1*i)%1)-1; th=2*np.pi*((k*al[1]+.5+.17*i)%1); sm=Dl*np.sinh(b*xi)/np.sinh(b); ds=Dl*b*np.cosh(b*xi)/np.sinh(b)*2/per
    E=np.polynomial.chebyshev.chebval(sm/Dl,cE); dE=np.polynomial.chebyshev.chebval(sm/Dl,np.polynomial.chebyshev.chebder(cE))/Dl
    # radius at angle theta: integrate from pericentre by tabulated orbits on a coarse s grid (interpolate in s)
    sgd=np.linspace(-1,1,41); u=np.linspace(0,np.pi,161); tabr=[];tabp=[]; thg=np.linspace(0,np.pi,401)
    for q in sgd:
        e=np.polynomial.chebyshev.chebval(q,cE); r,dtu,_,_=p.orbit(e,L,np.clip(u,1e-6,np.pi-1e-6)); tt=np.concatenate([[0],np.cumsum((dtu[1:]+dtu[:-1])/2*np.diff(u))]); tt*=np.pi/tt[-1]
        ri=np.interp(thg,tt,r); tabr.append(ri)
    tabr=np.array(tabr); tf=np.where(th<=np.pi,th,2*np.pi-th); qi=np.clip((sm/Dl+1)/2*40,0,39.999); i0=qi.astype(int); f=qi-i0; tj=tf/np.pi*400; j0=np.minimum(tj.astype(int),399); fj=tj-j0
    r=(1-f)*((1-fj)*tabr[i0,j0]+fj*tabr[i0,j0+1])+f*((1-fj)*tabr[i0+1,j0]+fj*tabr[i0+1,j0+1])
    pr=np.sqrt(np.maximum(2*(E-lin(Vg,r))-L*L/r**2,0))*np.where(th<=np.pi,1,-1)
    R0.append(r);P0.append(pr);LL.append(np.full(per,L));IX.append(np.full(per,i)); W.append(8*np.pi**2*L/(om+sm)*2*np.pi*wl*ds*abs(dE))
r=np.concatenate(R0);pr=np.concatenate(P0);L=np.concatenate(LL);ix=np.concatenate(IX);W=np.concatenate(W); sl=[slice(i*per,(i+1)*per) for i in range(nL)]
bL=C.bump((Lg-.85)/.05)
def F0(r,pr):
    E=0.5*pr*pr+0.5*L*L/r**2+lin(Vg,r); F=np.empty_like(E)
    for i in range(nL):
        c,lo,hi=CO[i]; e=E[sl[i]]; O=np.polynomial.chebyshev.chebval(np.clip((2*e-lo-hi)/(hi-lo),-1.2,1.2),c); F[sl[i]]=kap*bL[i]*C.bump((O-om)/Dl)*P(O-om)
    return F
Fz=F0(r,pr)                       # initial law on markers; perturb by a canonical kick  p -> p + amp*phi'(r)
f0=Fz.copy(); kick=amp*np.cos(np.pi*(r-0.36)/1.72); pr=pr+kick
nb=3000; hb=(rg[-1]-rg[0])/nb
def field(r,pr):
    d=(f0-F0(r,pr))*W; q=(r-rg[0])/hb; i=q.astype(int); f=q-i
    c=np.bincount(i,d*(1-f),nb+2)+np.bincount(i+1,d*f,nb+2); cum=np.cumsum(c); m=cum-0.5*c
    return m,m[i]*(1-f)+m[i+1]*f
def rhs(r,pr): m,mr=field(r,pr); return pr,L*L/r**3-(lin(Mg,r)+mr)/r**2,m
n=int(T/dt); rec=[]; rb=rg[0]+hb*np.arange(nb+2)
for it in range(n):
    k1r,k1p,m=rhs(r,pr)
    if it%4==0: rec.append(m[::30].copy())
    k2r,k2p,_=rhs(r+dt/2*k1r,pr+dt/2*k1p); k3r,k3p,_=rhs(r+dt/2*k2r,pr+dt/2*k2p); k4r,k4p,_=rhs(r+dt*k3r,pr+dt*k3p)
    r=r+dt/6*(k1r+2*k2r+2*k3r+k4r); pr=pr+dt/6*(k1p+2*k2p+2*k3p+k4p)
rec=np.array(rec); np.savez_compressed(out,rec=rec,r=rb[::30],dt=4*dt,kap=kap,w=w)
amp_t=np.sqrt((rec**2/rb[::30]**2).sum(1)*30*hb); tt=4*dt*np.arange(len(amp_t))
print(f"kappa a={x} w={w} N={per*nL} dt={dt} sign={sg} shell mass={p.mt:.5f} "); blk=max(1,int(50/(4*dt)))
print("t-window  rms field perturbation"); 
for i in range(0,len(tt)-blk+1,2*blk): print(f"{tt[i]:7.0f}  {np.sqrt((amp_t[i:i+blk]**2).mean()):.4e}")

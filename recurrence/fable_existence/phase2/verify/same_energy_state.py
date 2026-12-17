"""Falsifier for Proposition 1 of phase2/note. Star: polytrope k=2, radius 1, mass 1. Launch: f(r,w,L)=f0(r,w-d*r,L), a radial velocity kick of size d.
For dilution s the minimizer of H over the class K_s is found by repeated sorting by its own energy at each L (H is concave, so H decreases).
Tests: e(0) returns the star, e(s) increases, a root e(s*)=H(f) exists, the state there is majorized by f at each L, and it tends to the star as d->0.
Controls: s=0 must miss the energy of f. Sorting in the wrong order must not give a state of that energy near the star."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
k=2.0; n=k+1.5
sol=solve_ivp(lambda x,y:[y[1],-max(y[0],0)**n-2*y[1]/x],[1e-6,60],[1,0],events=[lambda x,y:y[0]],rtol=1e-11,atol=1e-13,dense_output=True)
x1=sol.t_events[0][0]; q=-x1**2*sol.sol(x1)[1]                       # radius and mass of the Lane-Emden solution
E0=-1.0; yc=x1/q                                                      # mass 1, radius 1: y=E0-U=yc*theta(x1 r), y'(1)=-1
nr,nw,nL=220,220,24; Rm,Wm,Lm=1.9,2.2,1.25
re=np.linspace(0,Rm,nr+1); r=(re[1:]+re[:-1])/2; w=(np.arange(nw)+.5)/nw*2*Wm-Wm; dr=re[1]; dw=w[1]-w[0]
xL,wL=np.polynomial.legendre.leggauss(nL); L=(xL+1)/2*Lm; wL=wL*Lm/2
y0=lambda s: yc*np.maximum(sol.sol(np.clip(s,1e-6,1)*x1)[0],0)
U0=np.where(r<1,E0-y0(r),-1/r); R,W=np.meshgrid(r,w,indexing='ij')
mass=lambda g: 8*np.pi**2*np.einsum('ijl,l,l->',g,L,wL)*dr*dw
def dens(g): return 8*np.pi**2*np.einsum('ijl,l,l->i',g,L,wL)*dw*dr       # mass per radial cell
def pot(g): m=dens(g); c=np.cumsum(m); return -(c-m/2)/r-(np.cumsum((m/r)[::-1])[::-1]-(m/r)/2)
def En(U): return W[:,:,None]**2/2+L**2/(2*R[:,:,None]**2)+U[:,None,None]
def H(g): U=pot(g); return 8*np.pi**2*np.einsum('ijl,ijl,l,l->',g,W[:,:,None]**2/2+L**2/(2*R[:,:,None]**2),L,wL)*dr*dw+0.5*np.sum(dens(g)*U)
f0=np.maximum(E0-En(U0),0)**k; a0=1/mass(f0); f0*=a0
def cum(f): v=-np.sort(-f.reshape(-1,nL),axis=0); return np.vstack([np.zeros(nL),np.cumsum(v,axis=0)])   # F*(a) in units of one cell
def sort_state(F,s,g,sign=1,it=400):
    N=nr*nw; a=np.arange(N+1)/(1+s); i=np.minimum(a.astype(int),N-1); t=a-i; Fs=F[i]*(1-t)[:,None]+F[i+1]*t[:,None]; val=np.diff(Fs,axis=0); h=None
    for _ in range(it):
        e=(sign*En(pot(g))).reshape(-1,nL); o=np.argsort(e,axis=0,kind='stable'); new=np.empty_like(e); np.put_along_axis(new,o,val,axis=0); g=new.reshape(nr,nw,nL); h2=H(g)
        if h is not None and abs(h2-h)<1e-12: break
        h=h2
    return g,h2
print("grid 220 x 220 x 24. The L1 distance of the undiluted state to the star is the grid error.")
print(f"star: mass {mass(f0):.6f}  H {H(f0):.6f}  virial defect {abs(1-(-2*H(f0))/(-np.sum(dens(f0)*pot(f0))/2)):.1e}")
for d in (0.30,0.15,0.075):
    f=np.maximum(E0-((W-d*R)[:,:,None]**2/2+L**2/(2*R[:,:,None]**2)+U0[:,None,None]),0)**k*a0; F=cum(f); Hf=H(f); g0,e0=sort_state(F,0,f)
    es=[sort_state(F,s,g0)[1] for s in (0,.02,.05,.1,.2,.4)]; up=all(b>a for a,b in zip(es,es[1:]))
    ss=brentq(lambda s:sort_state(F,s,g0)[1]-Hf,0,0.6,xtol=1e-6); g,hg=sort_state(F,ss,g0); G=cum(g)
    print(f"kick {d:5.3f}: H(f) {Hf:.6f}  e(0) {e0:.6f}  |state(0)-star|_1 {mass(abs(g0-f0)):.4f}  e increasing {up}  root s* {ss:.4f}  H(g)-H(f) {hg-Hf:+.1e}")
    print(f"             majorized at every L: {bool(np.all(G<=F+1e-9*F[-1]))}  mass at each L equal: {np.max(abs(G[-1]-F[-1])/F[-1].max()):.1e}  |g-star|_1 {mass(abs(g-f0)):.4f}  radius with all but 1e-9 of the mass {r[np.cumsum(dens(g))<1-1e-9].max():.3f}")
    print(f"             control s=0 misses H(f) by {e0-Hf:+.2e}   control wrong order: H {sort_state(F,ss,g0,-1,60)[1]:+.4f}")

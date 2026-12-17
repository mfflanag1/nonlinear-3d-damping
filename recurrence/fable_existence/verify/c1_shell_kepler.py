"""Growing radial mode of a C1-small exterior shell around a star of mass 1 (Kepler orbits, shell self-gravity in the
static field neglected; c1_shell_selfconsistent.py removes that).

Shell law  F = kappa * b(Omega,L) * Psi(Omega-om),  Psi = sqrt(s^2+w^2)  (valley: minimum at the resonance).
Mode exp(-i z t), Im z = growth rate.  In G=r psi' on L^2(dr) the mode condition is 1 in spec K(z),
 K(z)=sum_m int dL dOmega  (dF/dOmega) * 32 pi L Omega/(m^2 Omega^2-z^2) * S_m S_m^T,  S_m,i=int phi_i(r)/r sin(m theta(r)) dr.
Prediction: log(1/Im z) = 1/(2 kappa a) + O(1), a = top eigenvalue of A = int dL b(om,L) 16 pi L S_1 S_1^T /... (printed).
"""
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import root
om=1.0; Dl=0.25; L1,L2=0.80,0.90
def bump(x):
    y=np.zeros_like(x); i=abs(x)<1; y[i]=np.exp(1-1/(1-x[i]**2)); return y
def dbump(x):
    y=np.zeros_like(x); i=abs(x)<1; y[i]=np.exp(1-1/(1-x[i]**2))*(-2*x[i]/(1-x[i]**2)**2); return y
rmin,rmax=0.36,2.08
def basis(r,N):                       # orthonormal sines in log-free variable on [rmin,rmax]
    x=(r-rmin)/(rmax-rmin); j=np.arange(1,N+1)
    return np.sqrt(2/(rmax-rmin))*np.sin(np.pi*x[...,None]*j)
def nodes(w,nL=14,npan=9,ymin=1e-12):
    # graded Omega panels around om
    xg,wg=leggauss(npan); ed=[0.]; h=max(min(w,ymin)*0.5,1e-15)
    e=h
    while e<Dl: ed.append(e); e*=2.0
    ed.append(Dl); ed=np.array(ed)
    s=np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(ed[:-1],ed[1:])]); ws=np.concatenate([(b-a)/2*wg for a,b in zip(ed[:-1],ed[1:])])
    s=np.concatenate([-s[::-1],s]); ws=np.concatenate([ws[::-1],ws])
    x,wl=leggauss(nL); L=(L1+L2)/2+(L2-L1)/2*x; wL=(L2-L1)/2*wl
    return s,ws,L,wL
def Smat(Om,L,N,Mm,nu=160):           # S[m,orbit,i]
    a=Om**(-2/3); e=np.sqrt(1-L**2/a)
    x,wu=leggauss(nu); u=np.pi/2*(x+1); wu=np.pi/2*wu
    r=a[:,None]*(1-e[:,None]*np.cos(u)); th=u-e[:,None]*np.sin(u); dr=a[:,None]*e[:,None]*np.sin(u)
    B=basis(r,N)/r[...,None]
    return np.stack([np.einsum('ou,oui->oi',np.sin(m*th)*dr*wu,B) for m in range(1,Mm+1)])
class Shell:
    def __init__(s,w,N=40,Mm=6,shape='valley',shift=0.0,nL=14):
        s.s,s.ws,s.L,s.wL=nodes(w,nL); O,LL=np.meshgrid(om+s.s,s.L,indexing='ij'); s.O=O.ravel(); s.LL=LL.ravel()
        W=(s.ws[:,None]*s.wL[None,:]).ravel(); sg=s.O-om-shift*(s.LL-0.85)/0.05     # shift: L-dependent misalignment
        if shape=='valley': P,dP=np.sqrt(sg**2+w**2),sg/np.sqrt(sg**2+w**2)
        elif shape=='hump': P,dP=0.5-np.sqrt(sg**2+w**2),-sg/np.sqrt(sg**2+w**2)
        elif shape=='smooth': P,dP=0.1+0*sg,0*sg                                  # no kink
        elif shape=='holder': al=0.5; P,dP=abs(sg)**(1+al)/(1+al),np.sign(sg)*abs(sg)**al
        bO,bL=bump((s.O-om)/Dl),bump((s.LL-0.85)/0.05); dbO=dbump((s.O-om)/Dl)/Dl
        s.dF=(dbO*P+bO*dP)*bL; s.F=bO*bL*P; s.W=W; s.Mm=Mm; s.N=N
        s.S=Smat(s.O,s.LL,N,Mm)
        S1=Smat(np.full(len(s.L),om),s.L,N,1)[0]
        s.A=np.einsum('o,oi,oj->ij',s.wL*bump((s.L-0.85)/0.05)*16*np.pi*s.L,S1,S1); s.a=np.linalg.eigvalsh(s.A)[-1]
    def K(s,z,kap):
        K=0
        for m in range(1,s.Mm+1):
            c=kap*s.W*s.dF*32*np.pi*s.LL*s.O/(m*m*s.O**2-z*z); K=K+np.einsum('oi,o,oj->ij',s.S[m-1],c,s.S[m-1],optimize=True)
        return K
    def eig(s,z,kap):
        ev=np.linalg.eigvals(s.K(z,kap)); return ev[np.argmax(ev.real)]
    def solve(s,kap,y0):
        def fn(p): q=s.eig(om+p[1]*np.exp(p[0])+1j*np.exp(p[0]),kap)-1; return [q.real,q.imag]
        r=root(fn,[np.log(y0),0.0],tol=1e-11); return r.success and max(abs(np.array(fn(r.x))))<1e-8, r.x
if __name__=='__main__':
    sh=Shell(1e-9); print(f"top eigenvalue a={sh.a:.8f}"); pred0=None
    print(" kappa     1/(2 kappa a)   log(1/gamma)   difference   Re z-1 / gamma")
    for kap in [x/sh.a for x in (0.30,0.20,0.15,0.10,0.07,0.05)]:
        g0=np.exp(-1/(2*kap*sh.a)-(pred0 if pred0 is not None else -0.0)); ok,x=sh.solve(kap,g0)
        if ok: pred0=-x[0]-1/(2*kap*sh.a); print(f"{kap:9.5f} {1/(2*kap*sh.a):12.6f} {-x[0]:14.8f} {pred0:12.8f} {x[1]:12.3e}")
        else: print(f"{kap:9.5f}  no root found from guess {g0:.2e}")

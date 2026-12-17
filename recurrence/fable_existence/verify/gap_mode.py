"""Undamped radial mode of an exterior shell with its own gravity (linearized equation, real frequency z).

Shell law F = kappa beta(Omega,L) P(Omega-om): P rises linearly from zero at the aligned edge Omega=om (rounded at scale w), so all shell
matter has frequency >= om-w. Mode condition at real z < om-w, where no shell orbit is resonant: 1 in spec K(z), K(z) symmetric.
Prediction: log(1/(om-z)) = 1/(kappa a) + O(1).
Checks: mu(z) = top eigenvalue of K(z) is below 1 at z=om/2, above 1 at z=om-2w, root z0 in between; the constant in the prediction settles.
Controls (must give no root): quadratic edge P=s^2/Dl, and an edge placed at om + shift*(L-0.85)/0.05 with shift = 0.03."""
import numpy as np, c1_shell_kepler as C, c1_shell_selfconsistent as S
from scipy.optimize import brentq
om,Dl=C.om,C.Dl
def kink(s,w):                                     # zero below -w, s above w, convex
    x=np.clip(s/w,-1,1); return np.where(s>w,s,w*(x+1)**2/4),np.where(s>w,1.,(x+1)/2)
def quad(s,w): q=np.maximum(s,0); return q*q/Dl,2*q/Dl
def build(law,kap,w,shift,nL=10,it=14):
    s,ws,Lg,wL=C.nodes(w,nL,npan=6,ymin=w); p=S.Pot(0*S.R)
    for k in range(it):
        mass=np.zeros_like(S.R)
        for L,wl in zip(Lg,wL):
            xc=np.cos(np.pi*(np.arange(14)+.5)/14); Ec=np.array([S.energy_of(p,om+Dl*x,L) for x in xc])
            co=np.polynomial.chebyshev.chebfit(xc,Ec,13); dco=np.polynomial.chebyshev.chebder(co)/Dl
            # nodes graded at the edge of this L
            t=s+shift*(L-.85)/.05; ok=abs(t)<Dl
            E=np.polynomial.chebyshev.chebval(t/Dl,co); dE=np.polynomial.chebyshev.chebval(t/Dl,dco)
            F=kap*C.bump(t/Dl)*C.bump(np.array([(L-.85)/.05]))[0]*law(s,w)[0]
            for j in np.nonzero(ok&(F>0))[0]:
                o=p.orbit(E[j],L,S.U); T=np.sum(S.WU*o[1]); cum=np.interp(S.R,o[0],np.cumsum(S.WU*o[1])-S.WU*o[1]/2,left=0,right=T)/T
                mass+=8*np.pi**2*L*2*np.pi/(om+t[j])*wl*ws[j]*abs(dE[j])*F[j]*cum
        d=np.max(abs(mass-p.m(S.R))); p=S.Pot(mass)
        if d<1e-13: break
    return p,s,ws,Lg,wL,d
def operator(law,kap,w,shift,p,s,ws,Lg,wL,N=30,Mm=5):
    O,LL,W,dF,Sm=[],[],[],[],[]; xn,wn=S.leggauss(160); u=np.pi/2*(xn+1); wq=np.pi/2*wn
    for L,wl in zip(Lg,wL):
        xc=np.cos(np.pi*(np.arange(14)+.5)/14); Ec=np.array([S.energy_of(p,om+Dl*x,L) for x in xc]); co=np.polynomial.chebyshev.chebfit(xc,Ec,13)
        t=s+shift*(L-.85)/.05; P,dP=law(s,w); bL=C.bump(np.array([(L-.85)/.05]))[0]; ok=(abs(t)<Dl)&(P>0); t=t[ok]
        dF.append(bL*(C.dbump(t/Dl)/Dl*P[ok]+C.bump(t/Dl)*dP[ok])); O.append(om+t); LL.append(0*t+L); W.append(wl*ws[ok])
        for e in np.polynomial.chebyshev.chebval(t/Dl,co):
            r,dt,lo,hi=p.orbit(e,L,u); co2=np.polynomial.legendre.legfit(xn,dt*np.pi/2,60)
            th=np.polynomial.legendre.legval(xn,np.polynomial.legendre.legint(co2,lbnd=-1))*np.pi/np.sum(wq*dt)
            B=C.basis(r,N)/r[:,None]; dr=(hi-lo)/2*np.sin(u)*wq
            Sm.append(np.stack([(np.sin(m*th)*dr)@B for m in range(1,Mm+1)]))
    O,LL,W,dF=map(np.concatenate,(O,LL,W,dF)); Sm=np.array(Sm); low=O.min()
    K=lambda z: sum(np.einsum('oi,o,oj->ij',Sm[:,m-1],kap*W*dF*32*np.pi*LL*O/(m*m*O**2-z*z),Sm[:,m-1],optimize=True) for m in range(1,Mm+1))
    return (lambda z: np.linalg.eigvalsh(K(z))[-1]),low
if __name__=='__main__':
    a=1.40995538
    for name,law,shift,xs in (('aligned kink',kink,0.,(0.30,0.20,0.15,0.11)),('control: quadratic edge',quad,0.,(0.30,0.15)),('control: misaligned kink',kink,0.03,(0.15,0.11))):
        print(name)
        for x in xs:
            kap=x/a; w=1e-3*np.exp(-1/x); b=build(law,kap,w,shift); mu,low=operator(law,kap,w,shift,*b[:5]); zt=low-w
            m0,m1=mu(om/2),mu(zt); line=f"   kappa={kap:.4f} w={w:.1e} shell mass={b[0].mt:.5f} fixed point error={b[5]:.0e}  mu(om/2)={m0:.4f}  mu(edge)={m1:.4f}"
            if m1>1:
                y=brentq(lambda y:mu(low-np.exp(y))-1,np.log(w),np.log(low-om/2),xtol=1e-12); line+=f"  om-z0={np.exp(y)+om-low:.6e}  log(1/(om-z0))-1/(kappa a)={-np.log(np.exp(y)+om-low)-1/x:.4f}"
            print(line+('' if m1>1 else '  no root'))

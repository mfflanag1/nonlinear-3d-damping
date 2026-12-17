"""End to end check of the dipole instability at finite shell mass. Units M=1. Law S = kappa s(E-c,L), c = potential offset inside the shell.
The self-consistent potential is computed first. With psi0 = p(r) x1/|x|, p=m_S/r^2, we compare (all divided by |psi0|^2)
  RAW    <K psi0,psi0> - |psi0|^2  from the definition of K(lam): the source grad psi0 . grad_v S is followed along the true orbits with all radial
         harmonics, and |psi0|^2 = (16 pi^2/3) int rho_S^2 dx. Neither the identity of the paper nor averaging is used;
  IDENT  4 pi iint psi0 (lam int e^{-lam tau} T o Phi_{-tau});   LIMIT  -(4 pi/3) kappa^2 Lam^2 Q(Lam).
  SPAN   largest eigenvalue minus 1 of K(lam) compressed to the span of the dipole fields of the main and the light part, from the raw definition.
A positive RAW or SPAN value means a growing dipole mode with a real exponent > lam = Lam kappa (Lemma var of the paper).
Controls: main part alone (negative); light part moved inside, away from the inner edge of the main part (negative); wrong sign of e in T (IDENT must fail)."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
from scipy.optimize import brentq
import dipole_slow as D
def Lapo(b): return lambda I:I*np.sqrt(np.maximum(1-(b/I**2-1)**2,0))            # angular momentum of the orbit with a=I^2 and apocentre b
MAIN=(1.0,1.42,.03,lambda I:.98*I,.015); LIGHT=(1e-2,1.0,.01,Lapo(1.55),.02); INSIDE=(1e-2,1.0,.01,Lapo(1.30),.02)
R=np.linspace(.25,3.6,2681)
def law(part,E,L):
    amp,I0,dI,Lc,dL=part; I=1/np.sqrt(np.maximum(-2*E,1e-9)); return amp*D.bump((I-I0)/dI)*D.bump((L-Lc(np.clip(I,I0-dI,I0+dI)))/dL)
def dlaw(part,E,L):
    amp,I0,dI,Lc,dL=part; I=1/np.sqrt(-2*E); q=(I-I0)/dI; y=(L-Lc(I))/dL; h=1e-6; dLc=(Lc(I+h)-Lc(I-h))/(2*h)
    return amp*I**3*(D.dbump(q)/dI*D.bump(y)-D.bump(q)*D.dbump(y)*dLc/dL), amp*D.bump(q)*D.dbump(y)/dL
def density(p,V,c):
    rho=np.zeros_like(R); amp,I0,dI,Lc,dL=p; I=np.linspace(I0-dI,I0+dI,201); lo,hi=(Lc(I)-dL).min(),(Lc(I)+dL).max(); L=np.linspace(lo,hi,161); Emax=-.5/(I0+dI)**2+c; wv=np.ones(321); wv[0]=.5
    for j,r in enumerate(R):
        top=2*(Emax-V[j])-lo**2/r**2
        if top<=0: continue
        vr=np.linspace(0,np.sqrt(top),321); E=.5*vr[:,None]**2+L[None,:]**2/(2*r*r)+V[j]-c
        rho[j]=4*np.pi/r**2*(wv[:,None]*law(p,E,L[None,:])*L[None,:]).sum()*(vr[1]-vr[0])*(L[1]-L[0])
    return rho
def equilibrium(parts,kap,it=7):
    V=-1/R; c=0.
    for k in range(it):
        rhos=[kap*density(p,V,c) for p in parts]; ms=[CubicSpline(R,4*np.pi*R**2*q).antiderivative()(R) for q in rhos]; m=sum(ms); g=CubicSpline(R,m/R**2).antiderivative()
        Vn=-1/R+g(R)-g(R[-1])-m[-1]/R[-1]; cn=Vn[0]+1/R[0]; d=abs(Vn-V).max(); V,c=Vn,cn
    return dict(V=CubicSpline(R,V),m=CubicSpline(R,m),c=c,res=d,mt=m[-1],ms=[CubicSpline(R,q) for q in ms],rhos=[CubicSpline(R,q) for q in rhos])
NU=256; u=(np.arange(NU)+.5)*np.pi/NU; kk=np.arange(1,NU); CK=np.cos(np.outer(u,kk)); SK=np.sin(np.outer(u,kk))/kk
def integ(fu): c0=fu.mean(); ck=2*(fu@CK)/NU; return c0*u+SK@ck, c0              # antiderivative of an even periodic function
def forms(parts,eq,kap,Lams,nh=14,ng=40):
    gx,gw=np.polynomial.legendre.leggauss(ng); J=len(parts); K=np.zeros((len(Lams),J,J)); out=np.zeros((len(Lams),3)); V,m,c=eq['V'],eq['m'],eq['c']; n=np.arange(-nh,nh+1); slow=[]; idm=0.
    for p in parts:
        amp,I0,dI,Lc,dL=p
        for xi,wi in zip(gx,gw):
            I=I0+dI*xi; E0=-.5/I**2; E=E0+c
            for yj,wj in zip(gx,gw):
                L=Lc(I)+dL*yj; SE,SL=[kap*float(z) for z in dlaw(p,E0,L)]; f=lambda r:2*(E-V(r))-L*L/r**2; rc=L*L
                for _ in range(60): rc=L*L/(1+float(m(rc)))
                lo=brentq(f,.26,rc,xtol=1e-14); hi=brentq(f,rc,3.55,xtol=1e-14); A,B=(lo+hi)/2,(hi-lo)/2; r=A-B*np.cos(u); vr=np.sqrt(f(r)); dt=B*np.sin(u)/vr; t,t0=integ(dt); ph,p0=integ(L/r**2*dt)
                T=2*np.pi*t0; Or=1/t0; Op=p0/t0; vt=L/r; ex=np.exp(1j*ph); om=Op+n*Or; F=np.exp(-1j*np.outer(om,t))*dt/NU/t0
                Ps=[q(r)/r**2 for q in eq['ms']]; dPs=[4*np.pi*q(r)-2*P/r for q,P in zip(eq['rhos'],Ps)]
                a=np.array([(F@(P*ex)).real for P in Ps]); s=np.array([(F@((dP*SE*vr+1j*P/r*(SE*vt+SL*r))*ex)).imag for P,dP in zip(Ps,dPs)])
                ecc=(L*(vt-1j*vr)-1)*ex; P=sum(Ps); b=(F@(SE*P*ex+SL/L*ecc)).real; bw=(F@(SE*P*ex-SL/L*ecc)).real; W=8*np.pi**2*L*T*dI*wi/I**3*dL*wj*4*np.pi/3; slow.append((I,om[nh-1]))
                S=s.sum(0); idm=max(idm,abs(S-om*b).max()/abs(S).max()) if abs(S).max()>1e-3*kap*amp else idm; w=om[nh-1]/kap; e2=1-L*L/I**2
                for q,Lam in enumerate(Lams):
                    lam=Lam*kap; den=lam*lam+om*om; K[q]-=W*(a*om/den)@s.T
                    out[q]+=W*np.array([(a.sum(0)*b*lam*lam/den).sum(),(a.sum(0)*bw*lam*lam/den).sum(),-kap*Lam**2*SL*e2/L**2*abs(w)/(w*w+Lam**2)])
    N=np.array([[16*np.pi**2/3*CubicSpline(R,4*np.pi*R**2*x(R)*y(R)).antiderivative()(R[-1]) for x in eq['rhos']] for y in eq['rhos']]); return K,N,out,np.array(slow),idm
if __name__=="__main__":
    wmin=3.74e-4
    for name,parts,kaps in (("TWO PART SHELL",(MAIN,LIGHT),(.02,.01,.005,.0025)),("CONTROL main part alone",(MAIN,),(.01,)),("CONTROL light part inside",(MAIN,INSIDE),(.01,))):
        for kap in kaps:
            eq=equilibrium(parts,kap); Ls=[x*wmin for x in (1,1.5,2,3)]; K,N,out,sl,idm=forms(parts,eq,kap,Ls); nn=N.sum(); k=sl[:,0]<1.2
            print(f"{name}: kappa={kap} shell mass/M={eq['mt']:.3e} last iterate change={eq['res']:.0e}; slow rate/kappa in light part: "+(f"{sl[k,1].max()/kap:.2e} .. {sl[k,1].min()/kap:.2e}" if k.any() else "none")+f"; source vs i omega T_n: max rel {idm:.0e}")
            for q,L in enumerate(Ls):
                A=(K[q]+K[q].T)/2; asy=abs(K[q]-K[q].T).max()/abs(N).max(); ev,X=eigh(A,N)
                print(f"   Lam={L:.2e}  RAW {(K[q].sum()-nn)/nn:+.2e}  IDENT {out[q,0]/nn:+.2e}  LIMIT {out[q,2]/nn:+.2e}  (wrong sign {out[q,1]/nn:+.2e})   SPAN {ev[-1]-1:+.2e}  asymmetry {asy:.0e}")

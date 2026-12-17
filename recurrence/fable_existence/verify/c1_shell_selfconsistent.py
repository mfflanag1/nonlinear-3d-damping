"""Shell with its own gravity. Fixed point V -> Omega_V -> F_V -> rho -> V for  F_V = kappa beta(Omega_V,L) sqrt((Omega_V-om)^2+w^2).
Checks: (a) contraction factor, (b) Poisson residual, (c) growing mode of the self-consistent state,
(the misalignment control is in c1_shell_misaligned.py, which resolves kink and pole separately)."""
import numpy as np, c1_shell_kepler as C
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
om,Dl,L1,L2=C.om,C.Dl,C.L1,C.L2
R=np.linspace(0.30,2.40,2101)
class Pot:
    def __init__(s,m):                       # m = shell mass inside r on grid R
        s.m=CubicSpline(R,m); f=(1+m)/R**2; I=CubicSpline(R,f).antiderivative(); s.mt=m[-1]
        s.c=-(1+m[-1])/R[-1]-I(R[-1]); s.I=I
    def V(s,r): return s.c+s.I(r)
    def orbit(s,E,L,u):                      # r=(r-+r+)/2-(r+-r-)/2 cos u ; returns r, dt/du
        g=lambda r:2*(E-s.V(r))-L*L/r**2
        rc=brentq(lambda r:r*(1+s.m(r))-L*L,0.31,2.39)
        if g(rc)<=0: return None
        lo,hi=brentq(g,0.301,rc),brentq(g,rc,2.399); A,B=(lo+hi)/2,(hi-lo)/2; r=A-B*np.cos(u)
        return r,B*np.sin(u)/np.sqrt(np.maximum(g(r),1e-300)),lo,hi
xu,wu=leggauss(64); U=np.pi/2*(xu+1); WU=np.pi/2*wu
def omega(p,E,L):
    o=p.orbit(E,L,U); return None if o is None else np.pi/np.sum(WU*o[1])
def energy_of(p,Om,L):
    rc=brentq(lambda r:r*(1+p.m(r))-L*L,0.31,2.39); lo=p.V(rc)+L*L/2/rc**2+1e-4; hi=p.V(2.39)+L*L/2/2.39**2-1e-6
    return brentq(lambda E:omega(p,E,L)-Om,lo,hi,xtol=1e-14)
def build(kap,w,nL=10,it=12,verbose=True):
    s,ws,Lg,wL=C.nodes(w,nL,npan=6,ymin=w); p=Pot(0*R); hist=[]
    for k in range(it):
        mass=np.zeros_like(R); tab=[]
        for L,wl in zip(Lg,wL):
            # Chebyshev map Omega->E at this L
            xc=np.cos(np.pi*(np.arange(14)+.5)/14); Oc=om+Dl*xc; Ec=np.array([energy_of(p,o,L) for o in Oc])
            co=np.polynomial.chebyshev.chebfit(xc,Ec,13); dco=np.polynomial.chebyshev.chebder(co)/Dl
            x=s/Dl; E=np.polynomial.chebyshev.chebval(x,co); dE=np.polynomial.chebyshev.chebval(x,dco)
            tab.append((L,wl,E,dE))
        # F law: kink at om (aligned)
        for (L,wl,E,dE) in tab:
            F=kap*C.bump(s/Dl)*C.bump(np.array([(L-.85)/.05]))[0]*np.sqrt(s**2+w*w)
            for j in range(len(s)):
                if F[j]==0: continue
                o=p.orbit(E[j],L,U); T=np.sum(WU*o[1]); cum=np.interp(R,o[0],np.cumsum(WU*o[1])-WU*o[1]/2,left=0,right=T)/T
                mass+=8*np.pi**2*L*2*np.pi/(om+s[j])*wl*ws[j]*abs(dE[j])*F[j]*cum
        d=np.max(abs(mass-p.m(R))); hist.append(d); p=Pot(mass)
        if d<1e-13: break
    if verbose: print(f"   kappa={kap:.4f}: shell mass={p.mt:.6f}; iterate changes "+" ".join(f"{h:.1e}" for h in hist[:8]))
    return p,s,ws,Lg,wL,hist
def operator(p,s,ws,Lg,wL,kap,w,N=30,Mm=5):
    O=[];LL=[];W=[];dF=[];S=[]
    xn,wn=leggauss(160); u=np.pi/2*(xn+1); wq=np.pi/2*wn
    for L,wl in zip(Lg,wL):
        xc=np.cos(np.pi*(np.arange(14)+.5)/14); Ec=np.array([energy_of(p,om+Dl*x,L) for x in xc]); co=np.polynomial.chebyshev.chebfit(xc,Ec,13)
        E=np.polynomial.chebyshev.chebval(s/Dl,co); P=np.sqrt(s**2+w*w); bL=C.bump(np.array([(L-.85)/.05]))[0]
        dF.append(bL*(C.dbump(s/Dl)/Dl*P+C.bump(s/Dl)*s/P)); O.append(om+s); LL.append(0*s+L); W.append(wl*ws)
        for e in E:
            r,dt,lo,hi=p.orbit(e,L,u); c=np.cumsum(wq*dt)  # angle theta(u) by spectral integration
            co2=np.polynomial.legendre.legfit(xn,dt*np.pi/2,60); th=np.polynomial.legendre.legval(xn,np.polynomial.legendre.legint(co2,lbnd=-1)); T=np.sum(wq*dt); th=th*np.pi/T
            B=C.basis(r,N)/r[:,None]; dr=(hi-lo)/2*np.sin(u)*wq
            S.append(np.stack([(np.sin(m*th)*dr)@B for m in range(1,Mm+1)]))
    O,LL,W,dF=map(np.concatenate,(O,LL,W,dF)); S=np.array(S)
    def K(z): return sum(np.einsum('oi,o,oj->ij',S[:,m-1],kap*W*dF*32*np.pi*LL*O/(m*m*O**2-z*z),S[:,m-1],optimize=True) for m in range(1,Mm+1))
    return K
def solve(K,g0):
    from scipy.optimize import root
    def top(z): e=np.linalg.eigvals(K(z)); return e[np.argmax(e.real)]
    f=lambda q:(lambda v:[v.real,v.imag])(top(om+q[1]*np.exp(q[0])+1j*np.exp(q[0]))-1)
    r=root(f,[np.log(g0),0.],tol=1e-10); return (np.exp(r.x[0]),om+r.x[1]*np.exp(r.x[0]),max(map(abs,f(r.x))))
if __name__=='__main__':
    a=1.40995538
    for x in (0.15,0.08,0.05):
        kap=x/a; w=1e-7; pr=build(kap,w); hist=pr[-1]
        K=operator(*pr[:5],kap,w); g0=np.exp(-1/(2*x)-2.86); g,re,res=solve(K,g0)
        print(f"   aligned: gamma={g:.6e}  log(1/gamma)-1/(2 kappa a)={-np.log(g)-1/(2*x):.5f}  Re z={re:.8f} residual={res:.1e}  contraction~{hist[2]/hist[1]:.2e}")

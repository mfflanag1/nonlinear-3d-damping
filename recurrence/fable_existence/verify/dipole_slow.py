"""Slow (kappa->0) dipole operator of a light shell s(I,L) in a Kepler field, M=1, I=sqrt(a), mu = -(16 pi^3)(4 pi/3) * ...
K(Lam)[chi,chi] = -(4pi/3) int s_L w/(w^2+Lam^2) <chi cos nu>^2 dz,  dz=16 pi^3 L dL dI,  w = apsidal rate/kappa (negative).
Norm (4pi/3) int (chi'^2+2chi^2/r^2) r^2 dr.  Predictions: (a) chi0=m(r)/r^2 is neutral: top eigenvalue 1 at Lam=0 (tests all constants);
(b) K[chi0,chi0]-|chi0|^2 = -(4pi/3) Lam^2 Q(Lam), Q=int s_L e^2/L^2 |w|/(w^2+Lam^2) dz;  (c) Q<0 for the two-part shell => eigenvalue >1 => growing mode."""
import numpy as np
from scipy.linalg import eigh
bump=lambda t:np.where(abs(t)<1,np.exp(1-1/np.maximum(1-t*t,1e-300)),0.)
def dbump(t): q=np.maximum(1-t*t,1e-300); return np.where(abs(t)<1,bump(t)*(-2*t/q**2),0.)
gx,gw=np.polynomial.legendre.leggauss(48)
nu=(np.arange(720)+.5)/720*np.pi; dnu=np.pi/720
def comp(amp,I0,dI,Lc,dL,n=48):
    """amp*bump((I-I0)/dI)*bump((L-Lc(I))/dL) on a quadrature grid"""
    I=I0+dI*gx; wI=dI*gw; out=[]
    for Ii,wi in zip(I,wI):
        c=Lc(Ii); L=c+dL*gx; out.append(np.stack([np.full(48,Ii),L,wi*dL*gw,amp*bump((Ii-I0)/dI)*bump(gx),amp*bump((Ii-I0)/dI)*dbump(gx)/dL]))
    return np.concatenate(out,1)
def build(parts,r):
    I,L,w,s,sL=np.concatenate(parts,1); a=I**2; e=np.sqrt(1-L**2/I**2); dz=16*np.pi**3*L*w
    R=(a*(1-e**2))[:,None]/(1+e[:,None]*np.cos(nu)); Per=2*np.pi*I**3; dt=2*R**2/L[:,None]*dnu/Per[:,None]   # time fractions, sum=1
    m=np.zeros(len(r)); hist=np.bincount(np.searchsorted(r,R.ravel()),((s*dz)[:,None]*dt).ravel(),len(r)+1); m=np.cumsum(hist)[:len(r)]
    mi=np.interp(R.ravel(),r,m).reshape(R.shape); om=2/(e*Per)*(mi*np.cos(nu)).sum(1)*dnu
    return dict(I=I,L=L,e=e,s=s,sL=sL,dz=dz,R=R,dt=dt,m=m,om=om)
def form(d,r,Lam):
    h=r[1]-r[0]; q=(d['R']-r[0])/h; i=q.astype(int); f=q-i; n=len(r); N=len(d['I']); c=np.cos(nu)*d['dt']; B=np.zeros((N,n))
    for k in range(N): B[k]=np.bincount(i[k],c[k]*(1-f[k]),n)+np.bincount(i[k]+1,c[k]*f[k],n)
    W=-d['sL']*d['om']/(d['om']**2+Lam**2)*d['dz']; return (B*W[:,None]).T@B
def norm(r):
    n=len(r); h=r[1]-r[0]; A=np.zeros((n,n)); gp,gq=np.polynomial.legendre.leggauss(4)
    for j in range(n-1):
        x=r[j]+h*(gp+1)/2; w=gq*h/2; N0=(r[j+1]-x)/h; N1=1-N0
        for a,(Na,da) in enumerate(((N0,-1/h),(N1,1/h))):
            for b,(Nb,db) in enumerate(((N0,-1/h),(N1,1/h))): A[j+a,j+b]+=(w*(da*db*x*x+2*Na*Nb)).sum()
    A[-1,-1]+=2*r[-1]; A[0,0]+=r[0]                     # exterior chi~r^-2, interior chi~r
    return A
def run(name,parts,n,Lams):
    r=np.linspace(.3,3.3,n); d=build(parts,np.linspace(.3,3.3,20001)); A=norm(r); chi=np.interp(r,np.linspace(.3,3.3,20001),d['m'])/r**2; nn=chi@A@chi; top0=None
    print(f"{name}: n={n} mass={(d['s']*d['dz']).sum():.4e} rates {d['om'].min():.2e} .. {d['om'].max():.2e}")
    for Lam in Lams:
        K=form(d,r,Lam); Q=(d['sL']*(d['e']/d['L'])**2*abs(d['om'])/(d['om']**2+Lam**2)*d['dz']).sum(); ev=eigh(K,A,eigvals_only=True,subset_by_index=[n-1,n-1])[0]; top0=ev if top0 is None else top0
        print(f"   Lam={Lam:9.2e}  chi0 quotient-1 {(chi@K@chi)/nn-1:+.2e}  predicted {-4*np.pi/3*Lam**2*Q/(4*np.pi/3*nn):+.2e}   top eigenvalue {ev:.6f}, minus its value at Lam=0 {ev-top0:+.2e}")
apo=lambda b:(lambda I:I*np.sqrt(1-(b/I**2-1)**2))          # angular momentum of the orbit with a=I^2 and apocentre b
s1=lambda:comp(1.0,1.42,.03,lambda I:.98*I,.015)            # main part, a~2, e~0.15-0.25, inner edge 1.455
if __name__=="__main__":
    w=3.74e-4                                               # slowest rate in the light part of the unstable shell
    run("CONTROL main part alone (Lam=0 must give a neutral mode, eigenvalue 1)",[s1()],601,(0,w,3*w,10*w))
    for n in (401,1201): run("TWO PART SHELL light part with apocentre 1.55",[s1(),comp(1e-2,1.0,.01,apo(1.55),.02)],n,(0,w,1.5*w,2*w,3*w,10*w))
    run("CONTROL light part inside, apocentre 1.30",[s1(),comp(1e-2,1.0,.01,apo(1.30),.02)],801,(0,w,1.5*w,2*w,3*w,10*w))

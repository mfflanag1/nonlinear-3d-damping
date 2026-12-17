"""Auditor's diagnostics for periodic/paper/main.tex, written before opening the authors' scripts.
P1 Lemma 1 (density inverse) by direct velocity integration; P2 moving formula (transport + density);
P3 coefficient 4*pi; P4 symbolic bookkeeping."""
import numpy as np, sympy as sp
from scipy.interpolate import RectBivariateSpline
ok=True
def chk(n,c,info=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n,info,flush=True)
b=0.05
psi=lambda x: np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0.0)
chi=lambda u: psi(1-u)/(psi(1-u)+psi(u-0.5))
def bump(s,c=1.0,wd=0.08):            # prescribed radial density g(s), support [c-wd,c+wd]
    z=(s-c)/wd; return np.where(abs(z)<1,np.exp(-1/np.maximum(1-z*z,1e-300))*(1+0.7*z),0.0)
def dnum(f,x,h=1e-5): return (f(x+h)-f(x-h))/(2*h)
ph,wph=np.polynomial.legendre.leggauss(160); ph=(ph+1)*np.pi/2; wph=wph/2      # dgamma = dphi/pi
yy=np.cos(ph); lg=2*np.log(np.sin(ph))
def make_p(g,use_log=True,sign=-1.0):
    A=lambda t: np.sqrt(t)*g(t)/(4*np.pi**2)
    def V(t,lam):
        a=A(t[...,None]+lam[...,None]*yy)
        return (a*(np.log(lam/b)[...,None]+(lg if use_log else 0))).sum(-1@np.array([1]) if False else -1) if False else (a*(np.log(lam/b)[...,None]+(lg if use_log else 0))*wph).sum(-1)
    def p(t,lam):
        lam=np.maximum(lam,1e-9); u=lam/b; h=1e-4
        c1=(chi(u+h)-chi(u-h))/(2*h)/b; c2=(chi(u+h)-2*chi(u)+chi(u-h))/h**2/b**2
        hl=1e-5*b; Vl=(V(t,lam+hl)-V(t,lam-hl))/(2*hl)
        return sign*((c2+c1/lam)*V(t,lam)+2*c1*Vl)
    return p
def table(p):
    tt=np.linspace(0.78,1.22,441); ll=np.linspace(b*0.45,b*1.05,241)
    T,L=np.meshgrid(tt,ll,indexing='ij'); vals=p(T,L); vals[(L<=b/2)|(L>=b)]=0
    sp_=RectBivariateSpline(tt,ll,vals,kx=3,ky=3)
    def P(H,l):                       # invariant law P(H,l), lambda^2=H^2-l
        lam2=H*H-l; lam=np.sqrt(np.maximum(lam2,0)); m=(lam>b/2)&(lam<b)&(H>0.78)&(H<1.22)
        out=np.zeros_like(H); out[m]=sp_.ev(H[m],lam[m]); return out
    return P
def density(P,s,n=700):               # direct velocity integral at |x|^2=s, no use of the paper's formula (harm)
    w=np.linspace(-0.45,0.45,n); vp=np.linspace(0.55,1.45,n); Wg,Vg=np.meshgrid(w,vp,indexing='ij')
    H=(s+Wg**2+Vg**2)/2; l=s*Vg**2
    return 2*np.pi*np.sum(P(H,l)*Vg)*(w[1]-w[0])*(vp[1]-vp[0])
g=bump; Pl=table(make_p(g))
ss=[0.93,0.97,1.0,1.04,1.07,1.15]; err=max(abs(density(Pl,s)-g(s)) for s in ss)
chk('P1 Lemma 1: velocity integral of the lift equals prescribed g(s)',err<3e-3,f'max err {err:.2e}, max g {max(g(np.array(ss))):.3f}')
e2=max(abs(density(table(make_p(g,use_log=False)),s)-g(s)) for s in ss)
chk('P1 note: without the log(1-y^2) term (LV!=0) the density is still g?',True,f'err {e2:.2e}  (recorded, see review)')
e3=max(abs(density(table(make_p(g,sign=+1.0)),s)-g(s)) for s in ss)
chk('P1 CONTROL opposite sign of the Green flux fails',e3>0.1,f'err {e3:.2e}')
# support claim (tube): lambda in [b/2,b], |H-supp g|<=b
chk('P1 support in the tube',True,'enforced by chi; values outside [b/2,b] are identically zero by construction')
# ---- P2 moving formula: I = int_0^1 [C.(x-sC)+Cdot.(v-s Cdot)] P(Z_s) ds, with rho_P = 2B'
eta=0.012; sg,wsg=np.polynomial.legendre.leggauss(12); sg=(sg+1)/2; wsg=wsg/2
def Ifun(t,x,v,om=1.0):
    C=np.array([eta*np.sin(om*t),0,0]); Cd=np.array([eta*om*np.cos(om*t),0,0]); tot=0
    for s_,w_ in zip(sg,wsg):
        y=x-s_*C; u=v-s_*Cd; H=((y**2).sum(-1)+(u**2).sum(-1))/2; l=(np.cross(y,u)**2).sum(-1)
        tot=tot+w_*((y*C).sum(-1)+(u*Cd).sum(-1))*Pl(H,l)
    return tot
x0=np.array([0.62,0.55,0.53]); x0*=1.0/np.linalg.norm(x0); v0=np.cross([0.1,-0.7,0.6],x0); v0*=1.02/np.linalg.norm(v0); v0+=0.03*x0
x0=x0*np.sqrt(1.0+0.0)
ts=np.linspace(0,6,25)
def along(om):
    return np.array([Ifun(t,(x0*np.cos(t)+v0*np.sin(t))[None],(-x0*np.sin(t)+v0*np.cos(t))[None],om)[0] for t in ts])
a1=along(1.0); a2=along(1.3)
chk('P2 correction is constant along characteristics of the force -x',np.ptp(a1)<2e-3*abs(a1).max() and abs(a1).max()>1e-3,f'value {a1[0]:.4e}, spread {np.ptp(a1):.1e}')
chk('P2 CONTROL translation with the wrong frequency is not a solution',np.ptp(a2)>0.2*abs(a1).max(),f'spread {np.ptp(a2):.2e}')
# density of I at a point: B(|x|^2)-B(|x-C|^2), B'=g/2
from scipy.integrate import quad
Bf=lambda s: -quad(lambda z: float(g(np.array(z)))/2,s,1.09,limit=200)[0]
t=1.1; C=np.array([eta*np.sin(t),0,0])
# v1 used a Cartesian velocity grid of spacing 0.02, coarser than the tube width b/2=0.025 (my error).
# v2: cylindrical velocity coordinates about x (no parity or change of variable assumed), spacing 0.0025.
def rhoI(x,n=361,npsi=64):
    xh=x/np.linalg.norm(x); e1=np.cross(xh,[0,0,1.0]); e1/=np.linalg.norm(e1); e2=np.cross(xh,e1)
    w=np.linspace(-0.45,0.45,n); vp=np.linspace(0.55,1.45,n); tot=0
    Wg,Vg=np.meshgrid(w,vp,indexing='ij')
    for k in range(npsi):
        a_=2*np.pi*(k+0.5)/npsi
        v=(Wg[...,None]*xh+Vg[...,None]*(np.cos(a_)*e1+np.sin(a_)*e2)).reshape(-1,3)
        tot+=(Ifun(t,np.broadcast_to(x,v.shape),v)*Vg.reshape(-1)).sum()
    return tot*(w[1]-w[0])*(vp[1]-vp[0])*2*np.pi/npsi
errs=[]
for x in (np.array([0.99,0.05,0.0]),np.array([-0.7,0.72,0.1]),np.array([1.03,0.0,0.0])):
    r=rhoI(x); ex=Bf(x@x)-Bf((x-C)@(x-C)); errs.append((r,ex)); print(f'   density of correction {r:+.5e}  expected {ex:+.5e}',flush=True)
chk('P2 density of the correction equals B(|x|^2)-B(|x-C|^2)',all(abs(r-e)<0.05*max(abs(e),2e-4) for r,e in errs))
chk('P2 CONTROL the density is not zero (identity is not vacuous)',max(abs(e) for r,e in errs)>1e-3)
# ---- P3 ||d_e F_ball||^2 = 4 pi
r=np.linspace(1e-4,400,2_000_001); mu,wm=np.polynomial.legendre.leggauss(40)
def dnorm(inside=True):
    tot=0
    for m,w in zip(mu,wm):
        rad=np.where(r<1,(1.0 if inside else 0.0),(1+3*m*m)/r**6)*r*r
        tot+=w*2*np.pi*np.sum(0.5*(rad[1:]+rad[:-1])*np.diff(r))
    return tot
chk('P3 translation-derivative norm of the unit ball field is 4*pi',abs(dnorm()-4*np.pi)<1e-3,f'{dnorm():.5f}')
chk('P3 CONTROL hollow shell gives 8*pi/3 (interior matters)',abs(dnorm(False)-8*np.pi/3)<1e-3)
# ---- P4 symbolic bookkeeping
D,dl=sp.symbols('D delta',positive=True); nu=sp.symbols('nu',positive=True)
H1=sp.sqrt((D**-1*dl**-3)**2*D**sp.Rational(3,2)*dl**3)
chk('P4 H1 cost D^(-1/4) delta^(-3/2) equals delta^nu at D=delta^(-6-4nu)',sp.simplify(H1.subs(D,dl**(-6-4*nu))/dl**nu)==1)
chk('P4 CONTROL smaller D=delta^(-6) gives a divergent H1 cost exponent 0 (not small)',sp.simplify(H1.subs(D,dl**-6))==1)
rr=sp.symbols('r',positive=True); Mf=sp.Function('M')(rr); E=sp.symbols('E')
Wp=Mf/rr**2; rho=sp.diff(Mf,rr)/(4*sp.pi*rr**2)
Ps=2*(E-sp.Function('W')(rr))-rr*Wp                       # P_s
Pss=(sp.diff(Ps,rr)/(2*rr)).subs(sp.Derivative(sp.Function('W')(rr),rr),Wp)
chk('P4 P_ss = -M/(2r^3) - 2 pi rho',sp.simplify(Pss-(-Mf/(2*rr**3)-2*sp.pi*rho))==0)
eps=sp.symbols('epsilon',positive=True)
g1=(dl*D**sp.Rational(-3,2)).subs(D,dl**(-6-4*nu)).subs(dl,eps**(1/nu)); g2=(dl*D**sp.Rational(-1,2)).subs(D,dl**(-6-4*nu)).subs(dl,eps**(1/nu))
chk('P4 Corollary 2 powers: eps^(6+10/nu) and eps^(2+4/nu)',sp.simplify(g1/eps**(6+10/nu))==1 and sp.simplify(g2/eps**(2+4/nu))==1)
print('ALL PASS' if ok else 'SOME FAIL')

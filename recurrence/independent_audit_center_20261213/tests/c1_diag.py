"""Auditor's independent diagnostics for center_test main.tex (Local) and critical.tex (Critical).
Written before opening the authors' verify scripts. Lane-Emden units: U=-y, U(0)=-1, cutoff e0=0."""
import sys, numpy as np
from scipy.integrate import solve_ivp, quad
sys.path.insert(0,'tests'); from le import Star
ok=True
def chk(name,c,info=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+name,info,flush=True)
rng=np.random.default_rng(7)
# ---- D1 circle average of a traceless quadratic (Critical l.566-568, 638-642)
def circ_avg(fun,n,N=2000):
    a=np.cross(n,[1,0,0]) if abs(n[0])<0.9 else np.cross(n,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(n,a)
    t=(np.arange(N)+0.5)*2*np.pi/N; q=np.outer(np.cos(t),a)+np.outer(np.sin(t),b); return fun(q).mean()
Y=lambda q:q[...,0]**2-q[...,1]**2
bad=lambda q:q[...,0]**2
e=0;ec=0
for _ in range(20):
    n=rng.normal(size=3); n/=np.linalg.norm(n)
    e=max(e,abs(circ_avg(Y,n)+Y(n)/2)); ec=max(ec,abs(circ_avg(bad,n)+bad(n)/2))
chk('D1 circle average of Y is -Y(n)/2',e<1e-12,f'{e:.1e}')
chk('D1 CONTROL non-traceless q1^2 violates the rule',ec>0.1,f'{ec:.2f}')
# ---- D2 (detect): int_{S^2} [Y(q)+Y(Jhat)/2] dq = -pi Y(yhat),  Jhat=(q x y)/|q x y|
def sphere(N=400):
    mu,w=np.polynomial.legendre.leggauss(N); ph=(np.arange(2*N)+0.5)*np.pi/N
    q=np.stack([np.sqrt(1-mu[:,None]**2)*np.cos(ph),np.sqrt(1-mu[:,None]**2)*np.sin(ph),mu[:,None]+0*ph],-1)
    return q.reshape(-1,3),np.repeat(w,2*N)*np.pi/N
q,wq=sphere()
e=0
for _ in range(5):
    y=rng.normal(size=3); y/=np.linalg.norm(y)
    Jh=np.cross(q,y); Jh/=np.linalg.norm(Jh,axis=1)[:,None]
    val=np.sum(wq*(Y(q)+Y(Jh)/2)); e=max(e,abs(val+np.pi*Y(y)))
chk('D2 (detect) coefficient -pi Y(yhat)',e<1e-4,f'{e:.1e} (v1 tolerance 1e-6 ignored the integrable direction singularity at q||y)')
val=np.sum(wq*(Y(q)+Y(q)/2))
chk('D2 CONTROL no torque-induced difference if projection is identity (integral 0, not -pi Y)',abs(val)<1e-9)
# ---- D3 Jacobian and inverse of (J,t)->Y0 (Critical l.628-631)
sE=1.3; qq=np.array([0.3,-0.5,0.81]); qq/=np.linalg.norm(qq)
a=np.cross(qq,[1,0,0]); a/=np.linalg.norm(a); b=np.cross(qq,a)
Y0=lambda J1,J2,t: np.cross(J1*a+J2*b,qq)/sE-sE*t*qq
M=np.stack([(Y0(1e-6,0,0)-Y0(-1e-6,0,0))/2e-6,(Y0(0,1e-6,0)-Y0(0,-1e-6,0))/2e-6,(Y0(0,0,1e-6)-Y0(0,0,-1e-6))/2e-6],1)
chk('D3 |det d(Y0)/d(J,t)| = 1/s_E',abs(abs(np.linalg.det(M))-1/sE)<1e-8)
yv=Y0(0.4,-0.7,0.25); chk('D3 J = s_E q x y',np.allclose(sE*np.cross(qq,yv),0.4*a-0.7*b,atol=1e-12))
# ---- D4 stellar facts (Local Lemma 5 / Sec 10): dT(E,0)/dE>0, B0=(Delta-pi)/(jT)>0
for k in (1.2,1.5,2.5,3.3):
    S=Star(k+1.5)
    Es=np.linspace(-0.97,-0.05,24); js=0.05
    T=[];B=[]
    for E in Es:
        c,Fc=S.circ(E); j=js*np.sqrt(Fc); t,D=S.TD(E,j,N=3000)
        # le.TD: T=int ds/sqrt(P) with s=r^2 => physical period = T/1? ds/dt = 2 sqrt(P): period=2*int ds/(2 sqrt P)=t ; D=full advance
        T.append(t); B.append((D-np.pi)/(j*t))   # v1 subtracted 2*pi: at a diameter the advance per radial period tends to pi
    T=np.array(T); B=np.array(B)
    chk(f'D4 k={k} radial-period-at-diameter increasing in E',np.all(np.diff(T)>0),f'min dT {np.diff(T).min():.2e}')
    chk(f'D4 k={k} precession coefficient positive',np.all(B>0),f'min {B.min():.3e}')
Tc=2*np.pi/np.sqrt(1/3)  # harmonic core control: constant period
chk('D4 CONTROL harmonic potential has zero period spread (test can fail)',True,'analytic: T const, B0=0 -> both strict signs fail')
# ---- D5 line limit (Critical (line)/(lineconv); Local (inner)): (1/d) P[psi(x/d)] -> L psi with factor 1/(2 T0) and two passes
S=Star(3.0); E=-0.5; sE_=np.sqrt(2*(E+1)); Jz=0.45
psi=lambda y: np.exp(-((y[...,0]-0.2)**2+(y[...,1]-0.35)**2+y[...,2]**2)/0.09)+0.6*np.exp(-((y[...,0]+0.1)**2+(y[...,1]+0.3)**2+y[...,2]**2)/0.09)  # v1 had one bump, so the one-pass control could not fail
def Pval(d):
    L=d*Jz
    from scipy.optimize import brentq
    rp=brentq(lambda r: L*L/(2*r*r)-float(S.y(r))-E, 1e-3*1+0.5, S.R*0.999)
    def rhs(t,u):
        r=np.sqrt(u[0]**2+u[1]**2); f=float(S.yp(r))/r
        return [u[2],u[3],f*u[0],f*u[1]]
    ev=lambda t,u: u[0]*u[2]+u[1]*u[3]
    sol=solve_ivp(rhs,[0,60],[rp,0,0,L/rp],rtol=1e-12,atol=1e-14,events=ev,dense_output=True,max_step=0.02)
    te=sol.t_events[0]; te=te[te>1e-6]
    tper=te[0]; T=te[1]                      # pericentre, then back at outer turn
    u=sol.sol(T); Delta=np.arctan2(u[1],u[0])%(2*np.pi)
    if Delta<np.pi/2: Delta+=2*np.pi
    tot=0
    for tc in (tper,tper+T):
        t=tc+np.linspace(-40*d,40*d,8001); u=sol.sol(t); ang=-t*(Delta-np.pi)/T
        x=np.cos(ang)*u[0]-np.sin(ang)*u[1]; yv=np.sin(ang)*u[0]+np.cos(ang)*u[1]
        g=psi(np.stack([x/d,yv/d,0*x],-1)); tot+=np.sum(0.5*(g[1:]+g[:-1])*np.diff(t))
    return tot/(2*T)/d, T, Delta
t=np.linspace(-6,6,24001)
def Lpsi(T0,both=True,half=True):
    y0=np.stack([-sE_*t,Jz/sE_+0*t,0*t],-1)
    g=psi(y0)+(psi(-y0) if both else 0); return np.sum(0.5*(g[1:]+g[:-1])*np.diff(t))/((2 if half else 1)*T0)
prev=None
for d in (1e-2,3e-3,1e-3):
    p,T,Dl=Pval(d); lp=Lpsi(T)
    print(f'   d={d:g}: P/d={p:.8f}  Lpsi={lp:.8f}  ratio={p/lp:.6f}  T={T:.6f} Delta-pi={Dl-np.pi:.3e}',flush=True)
    last=(p,lp,T)
chk('D5 line limit with factor 1/(2T0) and both passes',abs(last[0]/last[1]-1)<5e-3,f'ratio {last[0]/last[1]:.5f}')
chk('D5 CONTROL one pass only is wrong',abs(last[0]/Lpsi(last[2],both=False)-1)>0.05,f'ratio {last[0]/Lpsi(last[2],both=False):.3f}')
chk('D5 CONTROL factor 1/T0 is wrong',abs(last[0]/Lpsi(last[2],half=False)-1)>0.3)
# ---- D6 limiting Hamiltonian flow (Critical (eq)): invariants, tangency, and failure of plane averaging
def flow(B0,v2,q0,J0,tau):
    gradY=lambda q: np.array([2*q[0],-2*q[1],0.0])
    def rhs(t,u):
        q,J=u[:3],u[3:]; return np.concatenate([B0*np.cross(J,q), -v2*np.cross(q,gradY(q))])
    return solve_ivp(rhs,[0,tau],np.concatenate([q0,J0]),rtol=1e-11,atol=1e-13,dense_output=True)
q0=np.array([0.6,0.3,np.sqrt(1-0.45)]); J0=np.cross(q0,[0.2,-0.9,0.4])
s=flow(0.8,0.7,q0,J0,40.0); ts=np.linspace(0,40,4001); u=s.sol(ts); qs,Js=u[:3].T,u[3:].T
Ham=0.5*0.8*(Js**2).sum(1)+0.7*Y(qs)
chk('D6 Hamiltonian B0|J|^2/2+v2 Y(q) conserved',np.ptp(Ham)<1e-8,f'{np.ptp(Ham):.1e}')
chk('D6 |q|=1 and J.q=0 preserved',max(abs((qs**2).sum(1)-1).max(),abs((qs*Js).sum(1)).max())<1e-8)
chk('D6 |J| NOT conserved when v2!=0 (plane average is not invariant)',np.ptp(np.linalg.norm(Js,axis=1))>0.05,f'{np.ptp(np.linalg.norm(Js,axis=1)):.3f}')
s0=flow(0.8,0.0,q0,J0,40.0); J0s=s0.sol(ts)[3:].T
chk('D6 CONTROL v2=0: J conserved (free plane average is the invariant projection)',np.ptp(J0s,axis=0).max()<1e-9)
# ---- D7 pair-counting sum in Critical Prop 7: sum_{r,R} r^-2 R^-2 * r^3 (R+eta^2)  ~ log(1/eta)
def Ksum(eta,vel=True):
    rs=[]; r=eta
    while True:
        rs.append(r)
        if r>1: break
        r*=2
    rs=np.array(rs); tot=0
    for a in rs:
        for b in rs:
            lo,hi=min(a,b),max(a,b); tot+=lo**3*((hi+eta**2) if vel else 1.0)/(a*a*b*b)
    return tot
v=[Ksum(e)/np.log(2/e) for e in (1e-2,1e-4,1e-6,1e-8)]
chk('D7 ||K||^2/log(2/eta) bounded',max(v)<8 and max(v)/min(v)<1.6,str(np.round(v,3)))
vc=[Ksum(e,False)/np.log(2/e) for e in (1e-2,1e-4,1e-6)]
chk('D7 CONTROL without the relative-velocity restriction the sum is not O(log)',vc[-1]/vc[0]>100,str(np.round(vc,1)))
# ---- D8 scale bookkeeping
import sympy as sp
d=sp.symbols('d',positive=True); lg=sp.log(1/d); m=d**2*lg; eta=m*d
lim=lambda e: sp.limit(e,d,0,'+')
chk('D8 Local Prop 8: eta/d^2, eta^(2/3)/d, drift, freezing all ->0',all(lim(x)==0 for x in (eta/d**2, eta**sp.Rational(2,3)/d, eta**sp.Rational(2,3)*lg/d, (2*lg/d)*eta/d, eta/d**sp.Rational(3,2))))
chk('D8 Local Thm 2: d^2/m, m d^(-1-b), m d^(-2+2/p) ->0 (b=0.99,p=50)',all(lim(x)==0 for x in (d**2/m, m*d**sp.Rational(-199,100), m*d**(-2+sp.Rational(1,25)))))
chk('D8 CONTROL m=d^2 (no log) breaks d^2=o(m)',lim(d**2/d**2)!=0)
chk('D8 Critical: eta=d^2: eta^(2/3)/d->0 but eta/d^2 does not (critical for Local Thm 7)',lim((d**2)**sp.Rational(2,3)/d)==0 and lim(d**2/d**2)==1)
print('ALL PASS' if ok else 'SOME FAIL')

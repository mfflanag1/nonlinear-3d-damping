"""Tier-2 independent test of Forward XXI Lemma 'Scaling the two turns' (fast/paper/main.tex l.698-748),
the sign input used by XXII (low) (square/paper/main.tex l.845-853), and of the XVIII flow-lemma
quotient identity (recurrence/paper/main.tex l.230-244). Auditor's own code; authors' scripts not read."""
import sys, numpy as np
from scipy.integrate import quad
sys.path.insert(0,'tests')
from le import Star
ok=True
def chk(name,cond,info=''):
    global ok; ok&=bool(cond); print(('PASS ' if cond else 'FAIL ')+name, info)

def delta_drop(m, R, a, N=48):
    """Paper's formula (drop): Delta=int_1^b dy/(sqrt y sqrt((b-1)Q(y)-(y-1))), b=a^-2."""
    b=a**-2; g=lambda u: m(R/np.sqrt(u))/np.sqrt(u)
    th=(np.arange(N)+0.5)*np.pi/N; ys=np.sort(0.5*(1+b)-0.5*(b-1)*np.cos(th))
    I=np.zeros(N); prev=1.0; acc=0.0
    for i,yv in enumerate(ys):
        acc+=quad(g,prev,yv,epsabs=1e-14,epsrel=1e-13)[0]; prev=yv; I[i]=acc
    tot=acc+quad(g,prev,b,epsabs=1e-14,epsrel=1e-13)[0]
    rad=(b-1)*I/tot-(ys-1)
    return np.pi/N*np.sum(np.sqrt((ys-1)*(b-ys))/(np.sqrt(ys)*np.sqrt(rad))), rad.min()

for k in (1.2,1.5,2.5,3.0,3.3):
    n=k+1.5; S=Star(n); R0=S.R
    r=np.linspace(0.02*R0,0.985*R0,400); ml=S.milne(r); mu=ml['m']; v0=ml['t']/n
    chk(f'k={k} mass slope mu strictly decreasing', np.all(np.diff(mu)<0), f'max diff {np.diff(mu).max():.2e}')
    chk(f'k={k} v0-1+2mu/(n+1)>0', np.all(v0-1+2*mu/(n+1)>0), f'min {np.min(v0-1+2*mu/(n+1)):.3e}')
    mfun=lambda rr: -rr**2*S.yp(rr)
    def D_orbit(R,a):
        yo,yi=float(S.y(R)),float(S.y(a*R)); j2=2*(yi-yo)/(1/(a*R)**2-1/R**2); E=j2/(2*R*R)-yo
        return S.TD(E,np.sqrt(j2))[1]
    worst=np.inf; cmp=0
    for a in (0.1,0.3,0.5,0.7,0.9):
        for fr in (0.15,0.3,0.5,0.7,0.85,0.95):
            R=fr*R0; h=1e-3*R
            d=(D_orbit(R+h,a)-D_orbit(R-h,a))/(2*h)*R0
            worst=min(worst,d)
            if fr in (0.3,0.7) and a in (0.3,0.7):
                dd,radmin=delta_drop(mfun,R,a); cmp=max(cmp,abs(dd-D_orbit(R,a)))
    chk(f'k={k} d Delta/dR>0 at fixed a (30 pts)', worst>0, f'min R0*dDelta/dR {worst:.3e}')
    chk(f'k={k} formula (drop) equals direct orbit integral', cmp<1e-6, f'max diff {cmp:.1e}')
    # circular limit 2pi/sqrt(1+mu)
    R=0.5*R0; dc=D_orbit(R,0.999); chk(f'k={k} circular limit', abs(dc-2*np.pi/np.sqrt(1+S.milne(R)["m"]))<2e-3, f'{dc:.6f}')
    # XVIII quotient: P(u)=(2u(E-U)-j^2)/((u-u-)(u+-u)) positive; here U=-y so numerator = F(s)-j^2
    E=-0.6; c,Fc=S.circ(E); j=np.sqrt(0.5*Fc); a_,b_=S.turns(E,j)
    u=np.linspace(a_,b_,201)[1:-1]; P=(S.F(u,E)-j*j)/((u-a_)*(b_-u))
    # predicted bounds from simplex average of pi*rho+U'/2 -> in these units y^n/4+ (-y_r/(2r))/2... compare range
    rr=np.sqrt(np.linspace(a_,b_,400)); dens=S.y(rr)**n/4 - S.yp(rr)/(4*rr)  # pi*rho+U_u/2 with U=-y, 4 pi rho=y^n (v1 had a spurious factor 2)
    chk(f'k={k} XVIII quotient within range of pi rho+U_u/2', dens.min()*(1-1e-9)<=P.min() and P.max()<=dens.max()*(1+1e-9), f'P in [{P.min():.4f},{P.max():.4f}] dens in [{dens.min():.4f},{dens.max():.4f}]')
    chk(f'k={k} P(0)u-u+=j^2', abs((S.F(1e-12,E)-j*j)/((1e-12-a_)*(b_-1e-12))*a_*b_/(j*j)-1)<1e-6)

# negative control: artificial mass with INCREASING log slope must give negative derivative
mbad=lambda r: r**3*(1+r**2)
d=(delta_drop(mbad,1.01,0.5)[0]-delta_drop(mbad,0.99,0.5)[0])/0.02
chk('CONTROL increasing mass slope gives dDelta/dR<0 (sign test can fail)', d<0, f'{d:.4e}')
mk=lambda r: 1.0+0*r
dK=delta_drop(mk,1.0,0.5)[0]; chk('CONTROL Kepler Delta=2pi', abs(dK-2*np.pi)<1e-8, f'{dK:.10f}')
print('ALL PASS' if ok else 'SOME FAIL')

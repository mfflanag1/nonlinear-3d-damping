"""Auditor's own checks for recurrence/vacuum/paper/{branch,main}.tex (authors' verify scripts not read)."""
import numpy as np
from scipy.integrate import quad
ok=True
def chk(name,c,info=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+name,info)
# --- branch.tex l.346-352: int beta(a) i/(1+ia) da = i*int_0^inf e^-u psi(u) du ; reflected term vanishes for T>=0
def bump(u,lo,hi):
    x=(u-lo)/(hi-lo); return np.where((x>0)&(x<1), np.exp(-1/np.clip(x*(1-x),1e-300,None)), 0.0)
al=np.linspace(-400,400,400001); da=al[1]-al[0]
def beta(lo,hi):
    u=np.linspace(lo,hi,2001); du=u[1]-u[0]; ps=bump(u,lo,hi)
    return (ps[None,:]*np.exp(1j*al[:,None]*u[None,:])).sum(1)*du/(2*np.pi), (ps*np.exp(-u)).sum()*du, lambda x: bump(np.array([x]),lo,hi)[0]
b,target,_=beta(1,2)
direct=(b/(1+1j*al)).sum()*da
chk('branch: direct term equals int psi e^-u', abs(direct-target)<2e-3*target, f'{direct.real:.6f} vs {target:.6f}')
for dT in (0.0,0.3,5.0):
    refl=(b*np.exp(2j*dT*al)/(1-1j*al)).sum()*da
    chk(f'branch: reflected term vanishes, delta*T={dT}', abs(refl)<2e-3*target, f'{abs(refl):.2e}')
bc,tc,_=beta(-2,-1)
refl=(bc/(1-1j*al)).sum()*da
chk('CONTROL psi supported in (-2,-1): reflected term does NOT vanish', abs(refl)>0.1*abs(tc)*np.exp(-3), f'{abs(refl):.3e}')
# B_{j,r} decay (l.301-307): |B_{2,r}(alpha)| <= C (1+r)^-2
u=np.linspace(1,2,4001); du=u[1]-u[0]; ps=bump(u,1,2)
for r in (0,10,100):
    B2=np.array([abs((ps*np.exp(1j*a*(u+r))/(1j*(u+r))**2).sum()*du/(2*np.pi)) for a in (0,1,7)])
    chk(f'branch: B_2,r*(1+r)^2 bounded r={r}', (B2*(1+r)**2).max()<0.2, f'{(B2*(1+r)**2).max():.3e}')
# --- vacuum main.tex (crude) l.796-801 and exterior gain l.875-877
def crude(lam,R0,x_sign,delta,K=1.0,c0=0.3):
    d=K*delta; kap=complex(x_sign*np.sqrt(max(R0**2-delta**2/4,0)),delta/2)
    # v1 used quad, which failed near the pole of width delta; use a grid clustered at Re kappa instead
    off=np.concatenate([[0.0],np.geomspace(delta*1e-3,1.0,6000)])
    t=np.unique(np.clip(np.concatenate([kap.real+off,kap.real-off,[-d,0.0,c0]]),-d,c0))
    g=(np.maximum(t,0)+d)**lam/np.abs(t-kap)**4
    return delta**1.5*np.sqrt(np.sum(0.5*(g[1:]+g[:-1])*np.diff(t)))
worst=0; worstc=0
for delta in (1e-3,1e-5,1e-7):
    for R0 in np.geomspace(delta/2,0.1,12):
        for sg in (+1,-1):
            for lam in (1.5,2.0,3.2):
                worst=max(worst,crude(lam,R0,sg,delta)/(R0**0.75+delta**1.5))
            worstc=max(worstc,crude(1.0,R0,sg,delta)/(R0**0.75+delta**1.5))
chk('vacuum (crude): ratio bounded for lambda>=3/2 over delta=1e-3..1e-7', worst<20, f'max ratio {worst:.2f}')
chk('CONTROL lambda=1 breaks (crude) (ratio grows)', worstc>5*worst, f'max ratio {worstc:.1f}')
w=0
for delta in (1e-3,1e-5,1e-7):
    for h0 in (0.3,0.03,0.003):
        for lam in (1.1,1.5,2.5):
            d=delta; I=d*quad(lambda t:(max(t,0)+d)**lam/(max(t,0)+delta)**2,-d,h0,points=[0.0],limit=400)[0]
            w=max(w,I/(delta*(h0**(lam-1)+delta**(lam-1))))
chk('vacuum exterior gain integral bound, lambda>1', w<15, f'max ratio {w:.2f}')
# fixed-Delta derivative identity l.183 and omega_E sign: symbolic
import sympy as sp
TE,Tj,Dj,a1,a2,T,D=sp.symbols('T_E T_j D_j a1 a2 T D',real=True)
DE=-Tj
om=(2*sp.pi*a1+a2*D)/T
omj=(a2*Dj*T-(2*sp.pi*a1+a2*D)*Tj)/T**2
omE=(a2*DE*T-(2*sp.pi*a1+a2*D)*TE)/T**2
a2s=sp.solve(omj,a2)[0]
chk('vacuum: at a stationary point omega_E=-omega(T_E D_j+T_j^2)/(T D_j)', sp.simplify((omE+om*(TE*Dj+Tj**2)/(T*Dj)).subs(a2,a2s))==0)
print('ALL PASS' if ok else 'SOME FAIL')

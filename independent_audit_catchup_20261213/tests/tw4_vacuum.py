"""XXVI Theorem 5: vacuum-corner expansion (frac), global circular extremum, vacuum-edge stationary points."""
import numpy as np
from scipy.optimize import brentq
from le import Star
ok=True
def rep(name,good,info=''):
    global ok; ok&=bool(good); print(('PASS ' if good else 'FAIL ')+name+'  '+info)
from scipy.integrate import solve_ivp
# (frac) is local at the surface: it only uses b(0)=R^2, b'(0)=-1/g(R). v1/v2 used the global star, where R and Z carry 1e-12 error
# and K v^(n+2) is unresolvable for n>=3.5. Here: a local Lane-Emden solution with EXACT surface data R=1, M=1, integrated inward.
for n in (2.6,3.0,3.5,4.0,4.2,4.7):
    sol=solve_ivp(lambda r,Y:[Y[1],-max(Y[0],0.0)**n-2*Y[1]/r],[1.0,0.5],[0.0,-1.0],method='DOP853',rtol=1e-14,atol=1e-18,dense_output=True)
    Fl=lambda s_: 2*s_*sol.sol(np.sqrt(s_))[0]
    Zl=1.0; K=(-Zl)**3/(2*2.0**n)/((n+1)*(n+2))
    def diff(v):
        b=brentq(lambda s_:Fl(s_)-v,0.6,1.0,xtol=1e-17,rtol=1e-15)
        return b-(1-Zl*v+np.sqrt(1-2*Zl*v))/2
    vs=[0.16,0.08,0.04]; rat=[diff(v)/(K*v**(n+2)) for v in vs]; errs=[abs(x-1) for x in rat]
    rep(f"n={n} (frac): b-b_reduced ~ K v^(n+2) with the paper's coefficient", abs(2*rat[2]-rat[1]-1)<0.1 and errs[2]<errs[1]<errs[0], "ratios "+",".join(f"{x:.5f}" for x in rat)+f"; extrapolated to v=0: {2*rat[2]-rat[1]:.4f} (v3 demanded 10% at v=0.04 and ignored the O(v) correction)")
    slope=np.log(diff(vs[1])/diff(vs[2]))/np.log(2)
    rep(f"n={n} control: fitted exponent is n+2, not n+1", abs(slope-(n+2))<0.35 and abs(slope-(n+1))>0.65, f"fitted {slope:.3f} vs n+2={n+2}")
for n in (2.6,3.0,3.5,4.0,4.2,4.7):
    st=Star(n); c,Fc=st.circ(0.0)
    # period on the vacuum edge is not constant and T_L stays finite at L->0
    Ls=Fc*np.array([1e-4,1e-3,1e-2,0.1,0.3,0.6,0.9]); Ts=np.array([st.TD(0.0,np.sqrt(L),N=400)[0] for L in Ls])
    rep(f"n={n} vacuum-edge period nonconstant", np.ptp(Ts)>1e-3*Ts.mean(), "T(L)/T(0+): "+" ".join(f"{x:.5f}" for x in Ts/Ts[0]))
    # stationary points of T(e0,L) on the open vacuum edge (information)
    Lg=Fc*np.linspace(1e-4,0.999,400); Tg=np.array([st.TD(0.0,np.sqrt(L),N=300)[0] for L in Lg]); dT=np.gradient(Tg,Lg)
    print(f"INFO n={n} sign changes of T_L on the vacuum edge: {int((np.diff(np.sign(dT))!=0).sum())}; T_L at L->0: {dT[0]:+.4f}, at circle: {dT[-1]:+.4f}")
# global extremum claim for a circular-tangent channel
for n,(p,q) in ((3.0,(-1,2)),(3.0,(-2,5)),(4.5,(-1,2)),(2.6,(-3,7)),(3.0,(1,-2))):
    st=Star(n); best=-np.inf; where=None; vals=[]
    Egrid=np.concatenate([-1+np.geomspace(1e-3,0.5,30), -np.geomspace(0.5,1e-4,30),[0.0]])
    circ=[]
    for E in Egrid:
        c,Fc=st.circ(E); jc=np.sqrt(Fc)
        mi=st.milne(np.sqrt(c)); Op=np.sqrt(mi['g']/c); Or=np.sqrt(1+mi['m'])*Op
        circ.append(p*Or+q*Op)
        for fr in np.concatenate([np.linspace(0.02,0.98,25),[0.995,0.9995]]):
            T,D=st.TD(E,fr*jc,N=120); om=(2*np.pi*p+q*D)/T; vals.append(om)
    vals=np.array(vals); circ=np.array(circ); sg=1 if q>0 else -1
    interior_ext=(sg*vals).max(); circle_ext=(sg*circ).max()
    Sc=-p/q
    rep(f"n={n} channel ({p},{q}), tangent slope {Sc:.3f}: extremum over 1620 interior orbits does not beat the circular extremum", interior_ext<=circle_ext+1e-9, f"interior {sg*interior_ext:.6f} vs circle {sg*circle_ext:.6f}; circular extremum has the sign of q: {circle_ext>0}")
# control: a channel with slope outside (1/3,S_max) has no circular stationary point -> extremum of circle values at an endpoint
st=Star(3.0); rr=np.geomspace(0.02,np.sqrt(st.circ(0.0)[0]),4000); mi=st.milne(rr); Op=np.sqrt(mi['g'])/rr; Or=np.sqrt(1+mi['m'])*Op
om=-1*Or+5*Op; i=np.argmax(om)
rep("control: channel (-1,5) (slope 0.2<1/3) has no interior circular stationary point", i in (0,len(rr)-1), f"argmax index {i} of {len(rr)}")
print("ALL PASS" if ok else "SOME FAIL")

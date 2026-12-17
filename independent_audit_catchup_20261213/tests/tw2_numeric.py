"""XXVI Theorems 1, 2 and Lemmas: numerical falsification attempts across k, with negative controls."""
import numpy as np, sys
from le import Star, richardson
ok=True
def rep(name,good,info=''):
    global ok; ok&=bool(good); print(('PASS ' if good else 'FAIL ')+name+'  '+info)
ks=[1.001,1.05,1.3,1.5,2.0,2.4,2.5,2.6,3.0,3.3,3.45,3.499]
for k in ks:
    n=k+1.5; st=Star(n); z=1/n
    r=np.geomspace(2e-3,st.R*(1-1e-7),60000); mi=st.milne(r); m,t,g=mi['m'],mi['t'],mi['g']; w=(1-z)*t
    i1=(t/(5*(3-m)/3)-1).min();  i2=(5-m*t).min(); i3=(t*m*(m+6-w)+3*(3-m)).min(); i4=(z*t+2*m/(n+1)-1).min()
    rep(f"k={k} Lemma3 along star", min(i1+1e-9,i2,i3+1e-12,i4)>0 and np.all(np.diff(m)<0), f"R={st.R:.6f} min(t/(5(3-m)/3)-1)={i1:.2e} min(5-mt)={i2:.3f} min(third)={i3:.3f} min(enthalpy)={i4:.2e}")
    # negative controls: the same inequalities with slightly stronger constants must fail somewhere
    rep(f"k={k} control: mt<3 fails / t>2(3-m) fails", (3-m*t).min()<0 or (t-2*(3-m)).min()<0, f"min(3-mt)={(3-m*t).min():.3f} min(t-2(3-m))={(t-2*(3-m)).min():.2e}")
    # grid of orbits incl. edges
    Es=[-1+1e-3,-0.9,-0.6,-0.3,-0.1,-1e-2,-1e-4,0.0]
    mnTE=mnDj=np.inf; mxdet=-np.inf; worst=None
    for E in Es:
        c,Fc=st.circ(E); jc=np.sqrt(Fc)
        for fr in [1e-3,0.02,0.1,0.3,0.5,0.7,0.9,0.98,0.999]:
            j=fr*jc
            hE=min(2e-4,0.2*(E+1)) ; 
            if E+hE>0: # one-sided at the vacuum edge
                hE=2e-5
                if j>=np.sqrt(st.circ(E-2*hE)[1])*0.9995: continue
                TE=( -3*st.TD(E,j)[0]+4*st.TD(E-hE,j)[0]-st.TD(E-2*hE,j)[0])/(-2*hE)
                Dj=richardson(lambda jj: st.TD(E,jj)[1], j, min(2e-4*jc, 0.3*min(j,jc-j)))
                Tj=richardson(lambda jj: st.TD(E,jj)[0], j, min(2e-4*jc, 0.3*min(j,jc-j)))
            else:
                # keep j below j_c(E-hE)
                jmax=np.sqrt(st.circ(E-hE)[1])
                if j>=jmax*0.9995: continue
                TE=richardson(lambda EE: st.TD(EE,j)[0], E, hE)
                hj=min(2e-4*jc, 0.3*min(j,jc-j))
                Dj=richardson(lambda jj: st.TD(E,jj)[1], j, hj); Tj=richardson(lambda jj: st.TD(E,jj)[0], j, hj)
            T=st.TD(E,j)[0]
            if TE<mnTE: mnTE=TE
            if Dj<mnDj: mnDj=Dj; worst=(E,fr)
            mxdet=max(mxdet,-(TE*Dj+Tj**2))
    rep(f"k={k} T_E>0, Delta_j>0, det<0 on 8x9 orbit grid incl. vacuum edge", mnTE>0 and mnDj>0 and mxdet<0, f"min T_E={mnTE:.4f} min Delta_j={mnDj:.4f} at {worst} max(-(T_E D_j+T_j^2))={mxdet:.4f}")
    # Lemma 4 directly: Y'(u) vs Y'(0) on both branches, several energies, through V_kappa
    for E in [-0.8,-0.3,0.0]:
        c,Fc=st.circ(E); sE=st.sE(E)
        s=np.concatenate([np.linspace(1e-6*c,c*(1-2e-2),3000),np.linspace(c*(1+2e-2),sE*(1-1e-6),3000)])  # v2 came within 1e-3 of c, where A/f-2(Fc-F)D/f^3 cancels to rounding
        rr=np.sqrt(s); mi=st.milne(rr); gg,mm,tt=mi['g'],mi['m'],mi['t']
        A=st.A(s,E); f=gg-A; hh=A/gg; D=gg**2/(2*s)*(hh*mm-hh+2)
        mc=st.milne(np.sqrt(c)); kc=(7*mc['m']+3-mc['m']*mc['t'])/(3*(mc['m']+1)**2)
        Yp=A/f-2*(Fc-s*A)*D/f**3
        left=(Yp[s<c]+kc).min(); right=(Yp[s>c]+kc).max()
        noise=1e-7*(1+abs(Yp).max())
        rep(f"k={k} E={E} Lemma4 direct: Y'(u)>Y'(0) left, < right (to rounding {noise:.0e})", left>-noise and right<noise and 0<kc<1, f"kappa_c={kc:.4f} min left={left:.2e} max right={right:.2e}")
        sf=np.concatenate([np.geomspace(1e-8*c,c*(1-1e-6),20000),c+np.geomspace(1e-6*c,(sE-c)*(1-1e-9),20000)])
        mf=st.milne(np.sqrt(sf)); xf=mf['g']/st.A(sf,E); qf=mf['m']+2*xf-1
        vk=(1-kc)*(mf['m']*(mf['t']-3+mf['m'])+2*mf['m']*qf-3*qf*qf)+kc*mf['m']*xf*(3*mf['m']+mf['t']+4*xf-5)
        rep(f"k={k} E={E} well-conditioned form: kappa_c G-N >0 before c, <0 after (single crossing)", (vk[sf<c]>0).all() and (vk[sf>c]<0).all(), f"1-kappa_c={1-kc:.3e}")
        # control: comparison against a wrong tangent slope (kappa_c*1.3) must fail on one side
        bad=((Yp[s<c]+1.3*kc).min()>0) and ((Yp[s>c]+1.3*kc).max()<0)
        rep(f"k={k} E={E} control: wrong tangent 1.3*kappa_c rejected", not bad)
        # P>0 where v0<=0, and v0 can be positive elsewhere (so the restriction is needed)
        x=1/hh; q=mm+2*x-1; d=tt-3+mm
        v0=mm*d+2*mm*q-3*q*q
        Pexp=-5*mm*d*d/q+(7*mm+9*tt-21)*q-2*mm**2-2*mm*tt+3*mm-3*tt*tt*z+3*tt*tt-9*tt+9
        sel=v0<=0
        rep(f"k={k} E={E} crossing polynomial P>0 wherever v0<=0", Pexp[sel].min()>0, f"min={Pexp[sel].min():.3e}; P<0 somewhere on v0>0: {bool((Pexp[~sel]<0).any()) if (~sel).any() else 'n/a'}")
    # circular curve: slope in (1/3,1), concavity, by finite differences in r
    rc_max=np.sqrt(st.circ(0.0)[0]); rr=np.geomspace(0.02,rc_max,8001); mi=st.milne(rr)
    Op=np.sqrt(mi['g'])/rr; Or=np.sqrt(1+mi['m'])*Op
    S=np.gradient(Op,rr)/np.gradient(Or,rr); S2=np.gradient(S,rr)/np.gradient(Or,rr)
    Sf=(3-mi['m'])*np.sqrt(1+mi['m'])/(3-mi['m']+mi['m']*mi['t'])
    a_=3-mi['m']; Cz=a_**3+mi['t']*(3*mi['m']**3-7*mi['m']**2+mi['m']-21)+mi['t']**2*(mi['m']**2+3*mi['m']+6+2*z*(mi['m']-3)*(mi['m']+1))
    rep(f"k={k} circular graph: 1/3<f_c'<1 (formula), C>0, finite-difference f_c''<0", Sf.min()>1/3 and Sf.max()<1 and Cz.min()>0 and S2[5:-5].max()<0 and (np.abs(S-Sf)/Sf)[5:-5].max()<2e-3, f"slope {Sf[0]:.5f}->{Sf[-1]:.8f} (1-S_outer={1-Sf[-1]:.2e}), max FD f_c''={S2[5:-5].max():.3e}, slope FD rel err {(np.abs(S-Sf)/Sf)[5:-5].max():.1e}")
    # Theorem 2: sign of T_L at circles = -sign(5f''^2-3f'f''') ; scan all occupied circles
    gg,mm,tt=mi['g'],mi['m'],mi['t']; ww=(1-z)*tt; s=rr**2
    f1=(1+mm)*gg/(2*s); f2=-gg*(mm*tt-mm+3)/(4*s**2); f3=(-gg/(8*s**2)*(mm*tt*(mm+6-ww)+3*(3-mm))-4*f2)/s
    num=5*f2**2-3*f1*f3
    print(f"INFO k={k} T_L at circles: centre sign {-np.sign(num[0]):+.0f}, outer-circle sign {-np.sign(num[-1]):+.0f}, sign changes along circles: {int((np.diff(np.sign(num))!=0).sum())}, t at outer circle/2n={tt[-1]/(2*n):.6f}")
    if k>=2.5: rep(f"k={k} Theorem 2 reversal (T_L<0 centre, >0 outer circle)", num[0]>0 and num[-1]<0)
    # direct finite-difference confirmation of T_L sign near outer and central circles
    if k in (1.5,2.5,3.0,3.3):
        for E,lab in [(0.0,'outer'),(-0.9,'inner (E=-0.9; v1 used E=-0.998 where the difference was below quadrature noise)')]:
            c,Fc=st.circ(E); L1,L2=Fc*(1-2e-3),Fc*(1-6e-3)
            TL=(st.TD(E,np.sqrt(L1),N=400)[0]-st.TD(E,np.sqrt(L2),N=400)[0])/(L1-L2)
            ic=np.argmin(abs(rr**2-c)); pred=-np.pi/np.sqrt(2)*num[ic]/(12*f1[ic]**3.5)
            rep(f"k={k} T_L near {lab} circle: finite difference vs -pi/sqrt2 X'''(0)", abs(TL-pred)<0.03*abs(pred)+1e-6, f"FD={TL:.5f} formula={pred:.5f}")
print("ALL PASS" if ok else "SOME FAIL")

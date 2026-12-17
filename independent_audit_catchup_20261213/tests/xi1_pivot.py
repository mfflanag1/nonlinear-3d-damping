"""Supplement XI: independent high-precision check of Lemma 1 (cubic pivot), Lemma 2 (alternative) and (range) at k=(1+sqrt6)/2."""
import mpmath as mp, sympy as sp, itertools, math
from fractions import Fraction
mp.mp.dps=60
ok=True
def rep(name,good,info=''):
    global ok; ok&=bool(good); print(('PASS ' if good else 'FAIL ')+name+'  '+info)
# --- exact arithmetic for the interval and the Diophantine bound
lo,hi=Fraction(42247,10000)-3,Fraction(42248,10000)-3
rep("interval: (4.2247-3)^2 < 6/4 < (4.2248-3)^2 exactly", lo*lo<Fraction(3,2)<hi*hi, f"{float(lo*lo):.8f} < 1.5 < {float(hi*hi):.8f}")
worst=min(((abs(6*n*n-m*m),n) for n in range(1,200001) for m in (math.isqrt(6*n*n),math.isqrt(6*n*n)+1)),key=lambda x:x[0])
rep("|6n^2-m^2|>=1 for n<=2e5 (sqrt6 irrational), so dist(n sqrt6,Z)>=1/(6n)", worst[0]>=1)
al=3+mp.sqrt(6)/2
mind=min((abs(2*n*al-mp.nint(2*n*al))*n,n) for n in range(1,20001))
rep("dist(2n alpha,Z)*n >= 1/6 for n<=2e4 (stronger than the c n^-2 required)", mind[0]>=mp.mpf(1)/6, f"min n*dist={mp.nstr(mind[0],8)} at n={mind[1]}")
# control: a Liouville-like alpha fails the same test
alb=mp.mpf('4.2247')+mp.mpf(10)**-30
mb=min(abs(2*n*alb-mp.nint(2*n*alb))*n*n for n in (5000,))
rep("control: rational-like alpha 4.2247+1e-30 violates c n^-2 at n=5000", mb<1e-15, mp.nstr(mb,5))
G=lambda t: mp.gamma(t+1)/mp.gamma(t+mp.mpf(3)/2)
L=lambda t: mp.sqrt(mp.pi)*mp.tan(mp.pi*t)*G(t)
def consts(al):
    a=mp.tan(mp.pi*al); b=mp.tan(2*mp.pi*al); c=-mp.tan(3*mp.pi*al); d=-mp.tan(4*mp.pi*al)
    A=(2*al+1)*L(2*al)/L(al); B=(3*al+1)*(3*al+2)*L(3*al)/(2*L(al)); C=-(4*al+1)*(4*al+2)*(4*al+3)*L(4*al)/(6*L(al))
    return a,b,c,d,A,B,C
good=True; rng={}
for al_ in [mp.mpf('4.2247')+i*mp.mpf('0.0001')/20 for i in range(21)]+[al]:
    a,b,c,d,A,B,C=consts(al_)
    good&=(.852<a<.854 and 6.20<b<6.32 and 1.62<c<1.67 and .30<d<.36 and 47<A<54 and -180<B<-80 and 0<C<450)
    par=18*B/A**2+6*C/A**3; good&=(-2<par<0)
a,b,c,d,A,B,C=consts(al)
rep("paper's enclosures for a,b,c,d,A,B,C hold on 21 points of [4.2247,4.2248] and at alpha=3+sqrt6/2", good, f"a={mp.nstr(a,6)} b={mp.nstr(b,6)} c={mp.nstr(c,6)} d={mp.nstr(d,6)} A={mp.nstr(A,7)} B={mp.nstr(B,7)} C={mp.nstr(C,7)}")
# --- Lemma 1: derive J1, J3 from scratch by eliminating the regular unknowns in generic rows
r,lam,Asym,Bsym,Csym=sp.symbols('r lambda A B C'); P1,P2,P3=sp.symbols('P1 P2 P3'); Zs=sp.symbols('Z')
rr=5
for rr in (2,3,5,8):
    a1,a2,a3=-Asym*lam+sp.symbols('e1'), Bsym*lam**2+sp.symbols('e2')*lam+sp.symbols('e3'), Csym*lam**3+sp.symbols('e4')*lam**2
    ser=sp.expand(sp.series((1+a1*Zs+a2*Zs**2+a3*Zs**3)**rr,Zs,0,4).removeO()); bj=[ser.coeff(Zs,i) for i in range(4)]
    U=[1, P1*lam+sp.symbols('u10'), P2*lam**2+sp.symbols('u21')*lam+sp.symbols('u20'), P3*lam**3+sp.symbols('u32')*lam**2+sp.symbols('u31')*lam]
    e1=sp.expand(U[1]-bj[1]*U[0]); e3=sp.expand(U[3]-bj[3]*U[0]-(rr+2)*a1*(U[2]-bj[2]*U[0]))
    J1=e1.coeff(lam,1); J3=e3.coeff(lam,3)
    okJ=sp.simplify(J1-(P1+rr*Asym))==0 and sp.simplify(J3-(P3+(rr+2)*Asym*P2-3*rr*Asym*Bsym-rr*Csym-sp.Rational(rr*(rr-1)*(rr+4),3)*Asym**3))==0
    rep(f"Lemma 1: top lambda-coefficients after eliminating regular unknowns equal (J1),(J3) for r={rr}; degrees {sp.degree(e1,lam)},{sp.degree(e3,lam)}", okJ and sp.degree(e1,lam)==1 and sp.degree(e3,lam)==3)
# leading coefficients -A,B,C and P_i from the residue formula: coefficient of w^i in (1+lam w)^-(g+i al+1)
g_,al_s,w=sp.symbols('gamma alpha w')
for i in (1,2,3):
    cf=sp.series((1+w)**(-(g_+i*al_s+1)),w,0,i+1).removeO().coeff(w,i)
    rep(f"P_{i} binomial factor", sp.simplify(cf-(-1)**i*sp.prod([g_+i*al_s+l for l in range(1,i+1)])/sp.factorial(i))==0)
# --- Lemma 2 at the explicit index, directly on the integers (r,j)
def J13(r,q):
    gm=r*al+mp.mpf(q)/2
    P=lambda i: (-1)**i/mp.factorial(i)*mp.fprod([gm+i*al+l for l in range(1,i+1)])*L(gm+i*al)/L(gm)
    J1=P(1)+r*A; J3=P(3)+(r+2)*A*P(2)-3*r*A*B-r*C-mp.mpf(r*(r-1)*(r+4))/3*A**3
    return J1,J3,gm
worst=(mp.inf,None); nearJ1=[]
for r_ in range(2,121):
    for j in range(0,121):
        q=r_-1+2*j; J1,J3,gm=J13(r_,q)
        sc=max(abs(J1)/gm, abs(J3)/gm**3)      # natural sizes gamma, gamma^3
        if sc<worst[0]: worst=(sc,(r_,j))
        if abs(J1)/gm<0.02: nearJ1.append((r_,j,abs(J1)/gm,abs(J3)/gm**3))
rep("Lemma 2 on 2<=r<=120, 0<=j<=120: max(|J1|/gamma,|J3|/gamma^3) bounded below", worst[0]>1e-4, f"min={mp.nstr(worst[0],5)} at (r,j)={worst[1]}; pairs with |J1|/gamma<0.02: {len(nearJ1)}")
if nearJ1:
    m_=min(nearJ1,key=lambda x:x[3]); print(f"INFO where the linear pivot nearly fails the cubic one is of size |J3|/gamma^3 >= {mp.nstr(m_[3],5)} (r={m_[0]}, j={m_[1]}, |J1|/gamma={mp.nstr(m_[2],4)})")
# --- the trigonometric alternative R(t,h,U,V) on the paper's branches, scanning its free variables
def Rfun(t,h,U,V,a,b,c,A,B,C):
    T1=(t+a)/(t*(1-a*t)); T2=(t+b)/(t*(1-b*t)); T3=(t-c)/(t*(1+c*t)); K=2*(1-h)*(1+4*h)+h*h*(18*B/A**2+6*C/A**3)
    return T3/T1-3*(1+2*h)*U*T2+V*K*T1*T1, T1
def scan(a,b,c,A,B,C):
    signs={'neg':set(),'pos_small':set(),'pos_large':set()}; mn=mp.inf
    ts=[-(a+mp.mpf(10)**e) for e in mp.linspace(-6,6,200)]+[mp.mpf(x) for x in mp.linspace(mp.mpf('1e-4'),1/a-mp.mpf('1e-6'),1500)]
    for t in ts:
        if abs(t-1/b)<1e-9: continue
        for h in (mp.mpf('1e-6'),0.1,0.25,0.5):
            for V in (0.09,0.3,0.6,1.0):
                for U in (V,(V+1)/2,1.0):
                    R_,T1=Rfun(t,h,U,V,a,b,c,A,B,C)
                    if not (0<T1<=12.2): continue
                    key='neg' if t<0 else ('pos_small' if t<1/b else 'pos_large')
                    signs[key].add(mp.sign(R_)); mn=min(mn,abs(R_))
    return signs,mn
sg,mn=scan(a,b,c,A,B,C)
rep("Lemma 2: R has a fixed sign on each branch with 0<T1<=12.2 (free scan of t,h,U,V)", sg['neg']=={-1} and sg['pos_small']=={-1} and sg['pos_large']=={1}, f"signs {sg}, min|R|={mp.nstr(mn,5)}")
# control: outside the stated alpha interval the same scan finds a sign change (the interval is doing work)
found=None
for alc in (mp.mpf('4.10'),mp.mpf('4.30'),mp.mpf('4.35'),mp.mpf('4.40'),mp.mpf('4.45')):
    try:
        cc=consts(alc); sgc,_=scan(cc[0],cc[1],cc[2],cc[4],cc[5],cc[6])
        if any(len(v)>1 for v in sgc.values()): found=alc; break
    except ZeroDivisionError: pass
rep("control: for an index outside [4.2247,4.2248] the alternative is not sign-definite", found is not None, f"alpha={found}")
# R formula equals -6 J3/(gamma^3 H3 T1) when J1=0: test the identity with rA/gamma replaced
r_,q=7,10; gm=r_*al+mp.mpf(q)/2; t=mp.tan(mp.pi*gm)
H=lambda i: G(gm+i*al)/G(gm)*mp.fprod([1+(i*al+l)/gm for l in range(1,i+1)])
T=lambda i: mp.tan(mp.pi*(gm+i*al))/t
Astar=gm*H(1)*T(1)/r_   # value of A that makes J1=0
J3s=(-gm**3*H(3)*T(3)/6)+(r_+2)*Astar*(gm**2*H(2)*T(2)/2)-3*r_*Astar*B-r_*C-mp.mpf(r_*(r_-1)*(r_+4))/3*Astar**3
h=mp.mpf(1)/r_; Kx=2*(1-h)*(1+4*h)+h*h*(18*B/Astar**2+6*C/Astar**3)
Rx=T(3)/T(1)-3*(1+2*h)*(H(1)*H(2)/H(3))*T(2)+(H(1)**3/H(3))*Kx*T(1)**2
rep("identity -6 J3/(gamma^3 H3 T1) = R after the replacement rA/gamma -> H1 T1", abs(-6*J3s/(gm**3*H(3)*T(1))-Rx)<mp.mpf(10)**-40)
Vmin=min(H1**3/H3 for H1,H3 in ((G(g+al)/G(g)*(1+(al+1)/g), G(g+3*al)/G(g)*mp.fprod([1+(3*al+l)/g for l in (1,2,3)])) for g in [2*al+mp.mpf(1)/2+x for x in mp.linspace(0,400,801)]))
rep("V=H1^3/H3 > .09 for gamma>=2 alpha+1/2", Vmin>.09, mp.nstr(Vmin,6))
print("ALL PASS" if ok else "SOME FAIL")

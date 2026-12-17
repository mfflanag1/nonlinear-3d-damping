"""XXVI: independent symbolic check of every displayed algebraic identity.
Derivation d/ds on the ring Q(s,g,m,t,h,z) from the Milne system; nothing is taken from the authors' code."""
import sympy as sp
s,g,m,t,h,z,kap,q,eta,lam,n = sp.symbols('s g m t h z kappa q eta lambda n', positive=True)
ok=True
def chk(name, expr, expect_zero=True):
    global ok
    e=sp.simplify(sp.together(expr))
    good=(e==0) if expect_zero else (e!=0)
    ok&=good; print(('PASS ' if good else 'FAIL '), name, '' if good else e)
def d(e):   # d/ds
    return (sp.diff(e,s) + sp.diff(e,g)*(m-1)*g/(2*s) + sp.diff(e,m)*m*(3-m-t)/(2*s)
            + sp.diff(e,t)*t*(m-1+z*t)/(2*s) + sp.diff(e,h)*(-2-(m-1)*h)/(2*s))
A=h*g; f=g-A; w=(1-z)*t
A1=d(A); chk("A'=-g/s", A1+g/s)
f1=d(f); chk("(jet) f'=(1+m)g/(2s)", f1-(1+m)*g/(2*s))
f2=d(f1); chk("(jet) f''", f2+g*(m*t-m+3)/(4*s**2))
f3=d(f2)
chk("(four)", s*f3+4*f2 + g/(8*s**2)*(m*t*(m+6-w)+3*(3-m)))
# Lemma 3 ODEs (dot = 2s d/ds)
dot=lambda e: 2*s*d(e)
dd=3-m; X=t-sp.Rational(5,3)*dd
chk("barrier X ode", dot(X)-((m-1-5*m/3+z*(t+5*dd/3))*X+(5*dd/3)*dd*(5*z-1)/3))
b0=z/(1-z); p=m*w
chk("dot w", dot(w)-w*(m-1+b0*w)); chk("dot p", dot(p)-p*(2-w))
wv=sp.symbols('w')
eq=(m*(3-m-t)+sp.Rational(3,4)*dot(w)).subs(t,wv/(1-z)).subs(m,3-3*wv/4)
chk("upper barrier derivative on equality", eq-3*wv*(sp.Rational(1,4)-b0)*(1-wv/2)*1)
# section 4
D=A*f1-A1*f; x=1/h; qq=m+2*x-1
chk("D=g^2 h q/(2s)", D-g**2*h*qq/(2*s))
chk("D formula p.352", D-g**2/(2*s)*(h*m-h+2))
D1=d(D); D2=d(D1); A2=d(A1)
chk("D' formula", D1+g**2/(4*s**2)*(h*m*t+h*m-3*h-2*m+6))
chk("A'f''-A''f'", A1*f2-A2*f1-g**2/(4*s**3)*m*(t-3+m))
chk("D'=Af''-A''f", D1-(A*f2-A2*f))
G=3*f1*D-f*D1; N=A*D1-3*A1*D
F=s*A; chk("F'=-f", d(F)+f)
V=F+f**2*(A+kap*f)/(2*D)
chk("(V) V' formula", d(V)-f**2/(2*D**2)*(kap*G-N))
P=9*(A1*f2-A2*f1)*D+3*D2*D-5*D1**2
chk("(Kprime)", d(N/G)-D*P/G**2)
v=lambda k_: qq**2*g/D**2*(k_*G-N)
chk("(v01) v0", v(0)-(m*(t-3+m)+2*m*qq-3*qq**2))
chk("(v01) v1", v(1)-m*x*(3*m+t+4*x-5))
dq=t-3+m
rhs=-5*m*dq**2/qq+(7*m+9*t-21)*qq-2*m**2-2*m*t+3*m-3*t**2*z+3*t**2-9*t+9
chk("(expanded)", 16*s**4*x**2/(m*g**4*qq)*P-rhs)
# lowerq: replace -3 t^2 z by -3t(q-m+1)
L=lambda Q_: -5*m*dq**2/Q_+(7*m+6*t-21)*Q_-2*m**2+m*t+3*m+3*t**2-12*t+9
rhs_q=(-5*m*dq**2/q+(7*m+9*t-21)*q-2*m**2-2*m*t+3*m+3*t**2-9*t+9) - 3*t*(q-m+1)
chk("(lowerq) substitution", rhs_q-L(q))
R0=eta*(3*eta-2); Ds=1-lam+lam*R0; msub=3*(1-lam)/Ds; tsub=3*R0/Ds
chk("q0 root relation 3q0^2-2m q0=m d", (3*(eta*m)**2-2*m*(eta*m)-m*dq).subs({m:msub,t:tsub}))
chk("lambda=(3-m)/t", ((3-m)/t-lam).subs({m:msub,t:tsub}))
br=(9-3*lam)*eta**2-(15-10*lam)*eta+7-7*lam
chk("(finalpoly)", (L(eta*m)).subs({m:msub,t:tsub})-9*(1-lam)*R0/Ds**2*br)
print("  bracket at lam=0 disc:", sp.discriminant(br.subs(lam,0),eta), " roots at 3/5:", sp.solve(br.subs(lam,sp.Rational(3,5)),eta))
# kappa_c
kc=(7*m+3-m*t)/(3*(m+1)**2)
chk("kappa_c from Y'(0)", (-(A1/f1-A*f2/(3*f1**2))-kc).subs(h,1))
chk("kappa_c G-N vanishes at c", (kc*G-N).subs(h,1))
chk("3(m+1)^2-(7m+3-mt)", 3*(m+1)**2-(7*m+3-m*t)-m*(3*m-1+t))
# Y' formula: Y=A X', X'=u/f, u^2=2(Fc-F): dY/du = (1/X')... d/du = (u/f) d/ds
u,Fc=sp.symbols('u F_c')
# Y=A*u/f ; dY/du = A/f + u*(u/f)*d(A/f)/ds ; u^2=2(Fc-F)
Yp=A/f+2*(Fc-F)/f*d(A/f)
chk("(Y) Y'", Yp-(A/f-2*(Fc-F)*D/f**3))
chk("(convert)", Yp+kap-2*D/f**3*(V-Fc))
# section 5: circle
Ec_dot = None
Om_phi=sp.sqrt(g/s); Om_r=sp.sqrt(1+m)*Om_phi
a_=3-m; Dc=a_+m*t
chk("dot Omega_r/Omega_r", dot(Om_r)/Om_r+Dc/(2*(m+1)))
S=dot(Om_phi)/dot(Om_r)
chk("S=f_c'", S-a_*sp.sqrt(1+m)/Dc)
C=a_**3+t*(3*m**3-7*m**2+m-21)+t**2*(m**2+3*m+6+2*z*(m-3)*(m+1))
chk("C identity", 2*a_*(m+1)*Dc*dot(S)/S-m*C)
dst=sp.symbols('d_s'); 
lb=sp.Rational(4,9)*a_**3+sp.Rational(1,3)*a_*(9*m**2+8*m+15)*dst+sp.Rational(1,5)*(9*m**2+7*m+18)*dst**2
chk("C(z=2/5) lower bound form", C.subs(z,sp.Rational(2,5)).subs(t,dst+sp.Rational(5,3)*a_)-lb)
chk("circle E_c dot=(1+m)g/2 (dot U=g)", (g+dot(g)/2)-(1+m)*g/2)
# Theorem 2
num=5*f2**2-3*f1*f3
pol=6*n*m**2+(8*n**2-14*n+20)*m-12*n**2+60*n-60
chk("Thm2 polynomial at t=2n", (16*s**4/(m*g**2)*num).subs(z,1/n).subs(t,2*n)-pol)
print("  pol(m=1/8,n=4)=", pol.subs({m:sp.Rational(1,8),n:4}), " d/dn at m=1/8:", sp.diff(pol.subs(m,sp.Rational(1,8)),n))
# central series of y in s and numerator limit
S_=sp.symbols('S'); c2,c3=sp.symbols('c2 c3')
y=1-S_/6+c2*S_**2+c3*S_**3
res=sp.series(4*S_*sp.diff(y,S_,2)+6*sp.diff(y,S_)+ (1-S_/6+c2*S_**2)**n, S_,0,3).removeO()
sol=sp.solve([sp.expand(res).coeff(S_,1), sp.expand(res).coeff(S_,2)],[c2,c3],dict=True)[0]
chk("y series c2", sol[c2]-n/120); chk("y series c3", sol[c3]+n*(8*n-5)/15120)
# f(s)=g-A with U=-y+const: B=2sU, f=B'-2E ; numerator 5f''^2-3f'f''' at s=0 using B'''... f'=B'', f''=B''', f'''=B''''
yser=1-S_/6+n*S_**2/120-n*(8*n-5)*S_**3/15120
Bs=-2*S_*yser
chk("central numerator n(40-n)/1260", (5*sp.diff(Bs,S_,3)**2-3*sp.diff(Bs,S_,2)*sp.diff(Bs,S_,4)).subs(S_,0)-n*(40-n)/1260)
# X'''(0) reversion: u^2=2(Fc-F), F=Fc - f1 x^2/2 - f2 x^3/6 - f3 x^4/24 (F'=-f)
F1=sp.symbols('F1',positive=True); F2,F3=sp.symbols('F2 F3',real=True)
a1=1/sp.sqrt(F1); a2,a3=sp.symbols('a2 a3')
Xs=a1*u+a2*u**2+a3*u**3
e=sp.expand(u**2-2*(F1*Xs**2/2+F2*Xs**3/6+F3*Xs**4/24))
r=sp.solve([e.coeff(u,3),e.coeff(u,4)],[a2,a3],dict=True)[0]
chk("X3(0) reversion (my harness v1 crashed on an unsigned sqrt; fixed)", sp.simplify(6*r[a3]-(5*F2**2-3*F1*F3)/(12*F1**sp.Rational(7,2))))
# ---- integer n jets (Theorem 5) ----
v,Z,R2,Fc_=sp.symbols('v Z R2 Fc',positive=True)
for nn in (3,4):
    c4s=sp.symbols('c4')
    ys=1-S_/6+sp.Rational(nn,120)*S_**2-sp.Rational(nn*(8*nn-5),15120)*S_**3+c4s*S_**4
    c4=sp.solve(sp.expand(sp.series(4*S_*sp.diff(ys,S_,2)+6*sp.diff(ys,S_)+ys**nn,S_,0,4).removeO()).coeff(S_,3),c4s)[0]
    ys=ys.subs(c4s,c4)
    Fs=sp.expand(2*S_*ys)
    cs=sp.symbols('k1:5'); av=sum(c*v**(i+1) for i,c in enumerate(cs))
    eqs=sp.expand(sp.series(Fs.subs(S_,av)-v,v,0,5).removeO())
    solc=sp.solve([eqs.coeff(v,i) for i in range(1,5)],cs,dict=True)[0]
    paper=[sp.Rational(1,2),sp.Rational(1,24),sp.Rational(20-3*nn,2880),sp.Rational(nn**2,30240)-sp.Rational(11*nn,24192)+sp.Rational(5,3456)]
    chk(f"n={nn} a(v) jet", sum(abs(solc[c]-pp) for c,pp in zip(cs,paper)))
    bcl=R2*(1-Z*v/R2+sp.sqrt(1-2*Z*v/R2))/2
    b1=sp.diff(bcl,v); chk(f"n={nn} b closed form solves reduced (odeb)", sp.simplify(sp.diff(bcl,v,2)-b1**3/(2*bcl)*(v/bcl-1/b1)))
    uu,rho=sp.symbols('uu rho')
    lhs=(1-Z*uu+sp.sqrt(1-2*Z*uu))/2 - sum(solc[c]*(R2*uu)**(i+1) for i,c in enumerate(cs))/R2
    diff_=sp.expand(sp.series(lhs-sp.sqrt(1-rho*uu),uu,0,5).removeO())
    co=[diff_.coeff(uu,i) for i in range(1,5)]
    rsol=sp.solve(co[0],rho)[0]; chk(f"n={nn} order1: R2/Fc=1+2Z", rsol-(1+2*Z))
    R2sol=sp.solve(co[1].subs(rho,rsol),R2); chk(f"n={nn} order2: R2=3(1+4Z+2Z^2)", R2sol[0]-3*(1+4*Z+2*Z**2))
    p3=sp.Poly(sp.together(co[2].subs(rho,rsol).subs(R2,R2sol[0])).as_numer_denom()[0],Z)
    p4=sp.Poly(sp.together(co[3].subs(rho,rsol).subs(R2,R2sol[0])).as_numer_denom()[0],Z)
    prim=lambda P_: [c_/sp.gcd_list(P_.all_coeffs()) for c_ in P_.all_coeffs()]
    print(f"  n={nn} u^3 vector {prim(p3)}  u^4 vector {prim(p4)}")
    res=sp.resultant(p3.as_expr(),p4.as_expr(),Z)
    chk(f"n={nn} resultant nonzero (no common complex root)", res, expect_zero=False)
    print("   gcd over Q:", sp.gcd(p3,p4), "| resultant mod 7 nonzero:", sp.Integer(res)%7!=0)
# numeric constants in Lemma 3 / Thm 2
print("  p(6) bound:", sp.N(3*2**sp.Rational(-3,2)*sp.exp(sp.Rational(5,12))), "<13/8;  second:", sp.N(sp.Rational(13,8)*8**1.5*2/(3*sp.sqrt(3*7.7))), "<27/5; thm2:", sp.N(3*sp.Rational(7,27)**1.5*sp.exp(sp.Rational(3,5))), "<3/4")
print("ALL PASS" if ok else "SOME FAIL")

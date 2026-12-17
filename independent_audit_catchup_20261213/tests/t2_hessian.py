"""Tier-2 independent symbolic check of the circular jets in Forward XXV Lemma 'vary'
(recurrence/square/levels/paper/main.tex l.519-560). Auditor's own derivation."""
import sympy as sp
r,N=sp.symbols('r N',positive=True)
y=sp.Function('y')(r)
M=-r**2*y.diff(r)                      # Lane-Emden units: M'=r^2 y^N
def red(e):                            # eliminate y'' and higher with y''=-2y'/r-y^N
    for _ in range(6):
        e=e.subs(y.diff(r,2),-2*y.diff(r)/r-y**N).doit()
    return sp.simplify(e)
S=red(r*M.diff(r)/M); T=-N*r*y.diff(r)/y
ok=True
def chk(name,e):
    global ok; z=sp.simplify(red(e))
    if z!=0:   # v1: sympy cannot see y'<0 in the square roots; evaluate the residual at sample points instead
        yp=sp.symbols('yp'); vals=[abs(complex(red(e).subs(y.diff(r),yp).subs({y:yv,yp:pv,r:rv,N:nv}).evalf(30))) for yv,pv,rv,nv in ((0.7,-0.3,1.1,3),(0.4,-0.9,2.3,4.2),(0.9,-0.05,0.4,2.6))]
        z=0 if max(vals)<1e-12 else max(vals)
    ok&=(z==0); print(('PASS ' if z==0 else 'FAIL ')+name, '' if z==0 else z)
chk("rT'=T(S-1+T/N)", r*T.diff(r)-T*(S-1+T/N))
chk("rS'=S(3-S-T)", r*S.diff(r)-S*(3-S-T))
j2=r*M                                  # circle: j^2=rM
rho=sp.symbols('rho',positive=True)
Ueff=lambda k: red((M/r**2).diff(r,k-1)) + sp.Rational(1,2)*j2*sp.diff(rho**-2,rho,k).subs(rho,r)
sc=lambda k: r**(k+1)/M                 # normalise radius and mass to one
chk('Q=1+S',  Ueff(2)*sc(2)-(1+S))
chk('C3=-6-2S-ST', Ueff(3)*sc(3)-(-6-2*S-S*T))
chk('C4', Ueff(4)*sc(4)-(36+8*S+2*S*T+S*((1-1/N)*T**2+T*(2-S))))
z=sp.simplify(red(Ueff(4)*sc(4)-(36+8*S+4*S*T+S*((1-1/N)*T**2+T*(2-S)))))
print('PASS control: altered C4 rejected' if z!=0 else 'FAIL control did not reject'); ok&=(z!=0)
Om=sp.sqrt(M/r**3); Omr=sp.sqrt(red(M.diff(r))/r**2+M/r**3); j=sp.sqrt(j2)
unit=sp.sqrt(r**3/M)*sp.sqrt(r*M)       # frequency*j in normalised units -> multiply dOm/dj by j/Om scale
chk('E_jj=(S-3)/Q', red(Om.diff(r))/red(j.diff(r))*j/Om-(S-3)/(1+S))
chk('E_Ij=(S-3-ST)/Q^{3/2}', red(Omr.diff(r))/red(j.diff(r))*j/Om-(S-3-S*T)/(1+S)**sp.Rational(3,2))
# anharmonic coefficient: E=wI+(3b/(2w^2)-15a^2/(4w^4))I^2 for H=p^2/2+w^2x^2/2+a x^3+b x^4
w,a,b,C3,C4,Q=sp.symbols('w a b C3 C4 Q',positive=True)
EII=(3*b/w**2-15*a**2/(2*w**4)).subs({a:C3/6,b:C4/24,w:sp.sqrt(Q)})
print('PASS E_II=C4/(8Q)-5C3^2/(24Q^2)' if sp.simplify(EII-(C4/(8*Q)-5*C3**2/(24*Q**2)))==0 else 'FAIL E_II'); 
print('ALL PASS' if ok else 'SOME FAIL')

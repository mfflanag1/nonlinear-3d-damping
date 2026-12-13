"""Elementary polynomial inequalities for the monotone comparison function.
Substitute a=(low+high*b)/(1+b) then x=(low+high*z)/(1+z).
Where the upper end is infinite use translation. Clear positive denominators.
"""
import sympy as s
R=s.Rational
a,x,h,g=s.symbols('a x h g')
Q=R(7,5)
P=R(6,5)
S=R(4,5)
A=R(25,21)
B=R(5,9)
L=1+(1+a)*x
floor=6*x+5-4*a*a*x*x-6*a*a*x-12*a*x*x-16*a*x-9*a
Tmin=(12*a**2*x**2+44*a*x**2+28*a*x-3*a+56*x**2+84*x+31)/(3*(2*x+1)**2)
Tg=(20*a**2*x**2+12*a**2*x+68*a*x**2+60*a*x+15*a+12*g*x**2+6*g*x+56*x**2+72*x+21)/(3*(2*x+1)**2)
r=R(3,4)-R(4,5)*x/(1+2*x)
d=R(5,4)/(1+8*x)
lowG=floor/(3*x*(1+2*x))
fl=1/(2*(1+x))
cap=(x+R(3,4))/x**2
def test(expr,label,xi=0,xf=None,al=0,ah=None,dbg=True):
    z,b=s.symbols('z b',positive=True)
    t=(xi+xf*z)/(1+z) if xf is not None else xi+z
    aexpr=al+b if ah is None else (al+ah*b)/(1+b)
    f=s.cancel(expr)
    num,den=f.as_numer_denom()
    if min(s.Poly(den,x,a).coeffs())<=0: raise ArithmeticError("denominator")
    # positive linear fractional substitutions via homogenization
    N=s.Poly(num,a,x)
    j,k=N.degree_list()
    Na,Da=s.together(aexpr).as_numer_denom()
    M=s.Poly(0,b,x,domain=s.QQ)
    for (I,J),v0 in N.terms():
        M+=s.Poly(Na,b,x,domain=s.QQ)**I*s.Poly(Da,b,x,domain=s.QQ)**(j-I)*s.Poly(x,b,x,domain=s.QQ)**J*v0
    k=M.degree(x)
    Nx,Dx=s.together(t).as_numer_denom()
    Q=s.Poly(0,b,z,domain=s.QQ)
    for (I,J),v0 in M.terms():
        Q+=s.Poly(Nx,b,z,domain=s.QQ)**J*s.Poly(Dx,b,z,domain=s.QQ)**(k-J)*s.Poly(b,b,z,domain=s.QQ)**I*v0
    D=min(Q.coeffs())
    if D<=0 or Q.eval({z:0,b:0})<=0: raise ArithmeticError((label,D))
    # Include all finite right endpoints, especially paired upper corners.
    for ai in ([0,j] if ah is not None else [0]):
        for xi0 in ([0,k] if xf is not None else [0]):
            if Q.nth(ai,xi0)<=0: raise ArithmeticError(("endpoint",label,ai,xi0))
    print(label, 'degrees (a,x)',Q.degree_list(),'min positive coefficient',D)

test(floor+R(13,10)*3*x*(2*x+1)*L,'floor ramp',S,R(5,4),0,S)
for p in [1,0]:
    ad=d*p
    m2=2*a**2+a+r+ad*(P-a)+h
    dm=L*(2*m2-h+x*s.diff(m2,x))+(x*s.diff(m2,a)-3)*g
    dmin=dm.subs(g,lowG).subs(h,-R(3,5))
    dmax=dm.subs(g,h+r)
    if p:
        for hg in [-R(3,5),R(3,2)]:
            test(dmax.subs(h,hg),'G+ core '+str(hg),0,R(3,10),B-x/2)
        test(dmax.subs(h,R(3,2)),'G+ mid',R(3,10),None,fl)
        test(dmax.subs(h,R(39,10)),'G+ far',S,None,fl)
        test(dmax.subs(h,-R(3,5)),'G+ mid min',R(3,10),1,fl,P)
        test(dmax.subs(h,3*(B-a)/x),'G+ far min',1,None,fl,P)
        for low,high in [(R(1,2),P),(P,2),(2,None)]:
            test(dm.subs(g,lowG).subs(h,-R(3,5) if high else 3*(B-a)/x),'G- '+str(low),low,high,fl,P if high else cap)
    else:
        for hg in [-R(3,5),R(3,2),R(39,10)]:
            test(dmax.subs(h,hg),'G+ high '+str(hg),0 if hg<2 else S,None,P)
        test(dmin,'G- high',0,R(5,4),P,Q)
        test(dmin,'G- high end',R(5,4),R(7,5),P,cap)
    tsmall=Tg.subs(g,h-2)-2*m2
    tbig=Tmin-2*m2
    if p:
        for am in [B-x/2,A-x/2]:
            test(tsmall.subs({h:R(3,2),a:am}),'small left '+str(am),0,S)
    for am in ([P] if p else [P,Q]):
        test(tsmall.subs(h,3*(A-a)/x).subs(a,am),'small right '+str(am),0,S)
    ramp=A+R(16,25)-R(13,10)*x
    for am in ([fl,P,ramp] if p else [P,Q]):
        test(tbig.subs(h,3*(A-a)/x).subs(a,am),'outer '+str(am),S if am!=fl else P,
             P if am==ramp else None)

test((Tmin-2*(2*a**2+a+r+R(39,10)-R(48,25)/x+d*(P-a))).subs(a,fl),'left range additional',S,P)

print('PASS all elementary slope inequalities')

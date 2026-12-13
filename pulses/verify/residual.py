"""Exact transport comparison and long-interval cost arithmetic.
L is the small parameter m D. The logarithmic echo term is tested
separately. The other bounds are expanded as polynomials with nonnegative
coefficients, so a non-decaying monomial fails the test."""
import sympy as s
m,t,T,L=s.symbols("m t T L",positive=True)
a,c,q,u,v,b,d,h=s.symbols("a c q u v b d h")
# a,c,q,u represent w derivatives of the shifted free part, tail,
# original free approximation and error. v=static field change,
# b=full rapidly varying part b0, d=b_*+error force, h=F_Q.
# D0(shifted)=-v*a, D0(tail)=-h*q.
actual=-v*a-h*q+(v+b+d)*(a+c+u)
residual=-h*q+v*c+b*(a+c)
recovered=residual+d*(a+c)+(v+b+d)*u
assert s.expand(actual-recovered)==0
assert s.expand(actual-(recovered-v*c))==v*c
assert s.expand(actual-(recovered+h*q))==-h*q
print('PASS changed transport, tail derivative and two omission controls.')
def controlled(name,C,ok=True):
    P=s.Poly(s.cancel(C.subs(T,L/m)),m,L)
    vanishing=all(sum(j)>0 and coef>=0 for j,coef in P.terms())
    assert vanishing==ok, (name,P)
    print(name, s.expand(P.as_expr()))
H=m**3+m**4*(1+t)**2
# Residual force m^3, integrate exact time weights from the proof.
nonlocal_cost=s.integrate((1+T-t)*m**3*H,(t,0,T))
# On the localized part of force replace time moments of rapid decay by constants.
local_cost=(1+T)*(m**4+m**5)
controlled("error / m^3",(nonlocal_cost+local_cost)/m**3)
controlled("variation",s.integrate((1+t)*H,(t,0,T))+m)
controlled("derivative direct",s.integrate(m+m**2*(1+t),(t,0,T)))
# If the persistent m^2 field is left in the variational bound, smallness
# can still hold for m T -> 0. The problem is the source it creates
# when paired with the sheared packet, giving m^3 (1+t)^2 instead.
raw=s.integrate((1+t)*m**3*(1+t)**2,(t,0,T))
assert s.expand(raw.subs(T,L/m)).coeff(L,4)==1/(4*m)
print("uncorrected variation contains",L**4/(4*m))
alpha=s.Symbol("alpha",positive=True)
# log D / log(1/m) -> 1. Use log(1/m) as a new variable x.
x=s.Symbol("x",positive=True)
delay=1/(m*x**(2+alpha))
assert s.simplify(m*delay*x**2-x**(-alpha))==0
assert s.simplify(m*delay*x**(2+2*alpha)-x**alpha)==0
print("PASS exact time costs and logarithmic slack in opposite directions.")

"""Recover the circular determinant from local mass jets and inversion
of the oscillator series. A deleted cubic correction must change its value."""
import sympy as s
x,a,b,S,T,z=s.symbols('x a b S T z')
r=1+x
rho=1-T*x+((1-z)*T**2+T*(2-S))*x**2/2
M=1+S*s.integrate(r*r*rho,(x,0,x))
force=s.series(M/r**2-1/r**3,x,0,4).removeO()
pot=s.integrate(force,(x,0,x))
Q=1+S
expr=s.series(pot.subs(x,x+a*x**2+b*x**3)-Q*x**2/2,x,0,5).removeO().expand()
assert expr.coeff(x,2)==0
A=s.solve(expr.coeff(x,3),a)[0]
B=s.solve(expr.coeff(x,4).subs(a,A),b)[0]
dJ=s.diff(s.sqrt(r*M),x).subs(x,0)
circ=s.Matrix([s.sqrt(M.diff(x)/r**2+M/r**3),s.sqrt(M/r**3)])
col=circ.diff(x).subs(x,0)/dJ
det=-3*B*col[1]-col[0]**2
t=s.symbols('t')
p=s.factor((24*Q**3*det/S/(3-S)**2).subs(T,(3-S)*t))
assert s.simplify(p-(4+S*(3*S+11)*t-(2*S**2+15*S+9-3*(3-S)*(1+S)*z)*t**2))==0
print("first shift of radial oscillator",s.factor(A))
print("determinant at t=1",s.factor(p.subs(t,1)))
assert s.simplify(p.subs(t,1)+(S+1)*(5-S-3*(3-S)*z))==0
# Missing the cubic contribution to the period derivative means
# keeping only the quartic potential term.
quartic=pot.expand().coeff(x,4)*3/Q
wrong=quartic*col[1]-col[0]**2
sample={S:2,T:s.Rational(3,2),z:s.Rational(1,3)}
good=det.subs(sample)
bad=wrong.subs(sample)
print("exact jet control",good,bad)
assert abs(float(good-bad))>.3
print("PASS mass jets, oscillator inversion, determinant polynomial and quartic-only control")

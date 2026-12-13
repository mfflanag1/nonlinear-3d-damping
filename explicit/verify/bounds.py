"""Rational certificates on an interval. No gamma function calls."""
from fractions import Fraction as F
from math import factorial as fac, comb
def atan(N,m):
    return sum((-1)**j*F(1,(2*j+1)*N**(2*j+1)) for j in range(m))
lo,hi=F('4.2247'),F('4.2248')
assert (lo-3)**2<F(3,2)<(hi-3)**2
pilo=16*atan(5,10)-4*atan(239,5)
pihi=16*atan(5,11)-4*atan(239,4)
assert F('3.14159')<pilo<pihi<F('3.14160')
def series(x,k,n):
    return sum((-1)**j*x**(2*j+k)/fac(2*j+k) for j in range(n))
xl=(lo-4)*pilo; xu=(hi-4)*pihi
assert 0<xl<xu<1
tl=series(xl,1,6)/series(xl,0,7)
tu=series(xu,1,7)/series(xu,0,6)
a0,a1=F('.852'),F('.854')
assert a0<tl<tu<a1
def twice(a):return 2*a/(1-a*a)
b0,b1=F('6.20'),F('6.32')
c0,c1=F('1.62'),F('1.67')
d0,d1=F('.30'),F('.36')
def third(a):return (3*a-a**3)/(3*a*a-1)
assert b0<twice(a0)<twice(a1)<b1
assert c0<third(a1)<third(a0)<c1
assert d0<-twice(b1)<-twice(b0)<d1
print("trig interval for a: %.10f through %.10f; b, c, d enclosed"% (tl,tu))
L=lambda j:(lo+F(1,2))/(j*hi+1)
U=lambda j:(hi+1)/(j*lo+F(1,2))
assert 47**2<((2*lo+1)*b0/a1)**2*L(2)
assert ((2*hi+1)*b1/a0)**2*U(2)<54**2
assert 80**2<((3*lo+1)*(3*lo+2)*c0/(2*a1))**2*L(3)
assert ((3*hi+1)*(3*hi+2)*c1/(2*a0))**2*U(3)<180**2
assert ((4*hi+1)*(4*hi+2)*(4*hi+3)*d1/(6*a0))**2*U(4)<450**2
assert 18*180<2*47**2 and 18*80*47>6*450
print("47<A<54; -180<B<-80; 0<C<450; -2<18B/A^2+6C/A^3<0")
gam=2*lo+F(1,2)
assert F(54)/(lo+F(1,4))<F('12.1')
assert ((gam+lo+1)/(gam+3*hi+3))**6*((gam+F(1,2))/(gam+hi+1))**3>F('.09')**2
x=F('.08')
assert (a0+x)/(x*(1-a0*x))>F('12.2')
assert (1-a0*x)*F('12.2')>1 and 1/b0<F('.162')
for l,h in [(x,F('.11')),(F('.11'),F('.162'))]:
    upper=(h+a1)**2*(1-b0*l)/(l*b0*(1-a1*h)**2)
    print("T1^2/T2 upper on",l,h,"=",float(upper))
    assert upper<F('1.2')
assert 16*a0*a0>9 and c1/a0<2 and F('.09')*2*16>2
a=F('.85'); c=c1
assert a*c0>1 and 16*a*a>9
def mul(P,Q):
    return [sum(P[i]*Q[n-i] for i in range(len(P)) if 0<=n-i<len(Q)) for n in range(len(P)+len(Q)-1)]
pos=mul([0,0,1],mul([c,1],[1,a]))
neg=mul([6,0,F(1,4)],mul([-1,c],[-a,1]))
R=[u-v for u,v in zip(pos,neg)]
coef=[sum(R[n]*comb(n,j)*a**(n-j) for n in range(j,5)) for j in range(5)]
print("shifted numerator coefficients:",*[str(i) for i in coef])
assert min(coef)>0
assert F(3,2)**2-4*8*F(1,4)<0
assert F(25,8)/16<F(1,4) and 6-10*F(1,2)>0
print("PASS all branches and the exact quadratic index.")

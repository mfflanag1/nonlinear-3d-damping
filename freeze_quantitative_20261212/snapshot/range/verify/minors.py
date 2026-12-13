"""Produce exact minors and polynomial Bezout checks over QQ."""
import sympy as S
from math import comb
x,y,z=S.symbols('x y z')
R=S.Rational

def build(N):
    def jet(p,d):
        return sum(c*x**i*y**j*z**k for (i,j,k),c in
                   S.Poly(p,x,y,z).terms() if i+j+k<=d)
    def power(p,r,d):
        p0=p.subs({x:0,y:0,z:0})
        u=jet(p/p0-1,d)
        a=S.Integer(1)
        t=a
        for k in range(1,d+1):
            t=jet(t*u,d)
            a+=S.binomial(r,k)*t
        return S.expand(a*p0**r)
    def az(p):
        return S.expand(sum(c*x**i*y**j*sum(
            R(comb(2*l,l)*comb(2*k-2*l,k-l),4**k)*x**l*y**(k-l)
            for l in range(k+1)) for (i,j,k),c in S.Poly(p,x,y,z).terms()))
    Y=S.Integer(1)
    for i in range(1,8):
        Y-=R(3,2*i*(2*i+1))*S.expand(Y**N).coeff(z,i-1)*z**i
    Q=-2*sum(Y.coeff(z,i+1)*x**a*y**b*z**(i-a-b)
             for i in range(7) for a in range(i+1) for b in range(i-a+1))
    Z=power(Q,-R(1,2),6)
    T=az(Z)
    h=az(S.cancel((Z-Z.subs(z,0))/z))
    D=jet(Q.subs(z,0)*h**2,5)
    def coeff(p):
        u=jet(p/p.subs({x:0,y:0})-1,5)
        logu=0
        t=S.Integer(1)
        for i in range(1,6):
            t=jet(u*t,5)
            logu+=R((-1)**(i+1),i)*t
        g=S.Poly(logu-logu.xreplace({x:y,y:x}),x,y)
        return S.Matrix([g.coeff_monomial(x**i*y) for i in (2,3,4)])
    A=coeff(Q.subs(z,x))
    B=coeff(T.diff(x))
    C=coeff(D+x*D.diff(x))
    assert T.diff(x).subs({x:0,y:0})==9*R(N,80) and h.subs({x:0,y:0})==3*R(N,40)
    return S.Matrix.hstack(A,B,C)

values=[build(i) for i in range(1,8)]
N=S.Symbol('N')
M=S.Matrix(3,3,lambda i,j:S.factor(S.interpolate([(k,V[i,j]) for k,V in enumerate(values[:-1],1)],N)))
assert M.subs(N,7)==values[-1]
for i in range(3):
    print("degree",i+3)
    for j in range(3):
        print(M[i,j])
        assert S.degree(M[i,j],N)<=i+3
for j in (1,2):
    pol=[S.factor(M.extract([0,i],[0,j]).det()) for i in (1,2)]
    print('Pair',j,pol)
    d=S.Poly(S.gcd(*pol),N).monic()
    print('gcd',S.factor(d.as_expr()))
    print('roots in range',d.count_roots(R(5,2),5))
    assert d.count_roots(R(5,2),5)==0
print('PASS Both log-ratio tests throughout the polytropic range.')

"""Algebra in the frame, extracting angular coefficients from Legendre polynomials."""
import sympy as s
z,r,c,u=s.symbols('z r c u',real=True)
def mean(p):
    # exact arcsine moments
    return sum(a*s.binomial(i,i//2)/2**i for (i,),a in s.Poly(p,c).terms() if i%2==0)
def coeff(l,p):
    return s.factor(2*mean(s.legendre(l,r*c)*s.chebyshevt(p,c)))
def zavg(p):
    return s.integrate(s.expand(p).subs(r**2,1-z*z),(z,0,1))
def avg(p):
    return zavg(mean(p))
p42,p64=coeff(4,2),coeff(6,4)
print('cosine terms',p42,p64)
D=r**2*s.chebyshevt(2,c)
# Both right rotation derivatives contain sin(beta).
def prod(p,q):
    return (1-c*c)*s.diff(p,c)*s.diff(q,c)
Y=p42*s.chebyshevt(2,c)
Q=coeff(4,4)*s.chebyshevt(4,c)
Z=p64*s.chebyshevt(4,c)
a=avg(prod(Y,Y))
b=avg(D*prod(Y,Z))
j=avg(D*prod(D,Q))
print('responses p2',a,b,'halo p4 product',j,'variance',avg(D*D))
assert (a,b,j,avg(D*D))==(s.Rational(5,36),s.Rational(35,572),s.Rational(4,9),s.Rational(4,15))
for l in (2,4,6,8,10,12):
    for p in range(2,l+1,2):
        W=coeff(l,p)*s.chebyshevt(p,c)
        for T in (Y,Q):
            if l!=4: assert avg(prod(T,W))==0
            if l>6: assert avg(D*prod(T,W))==0
        if p==l:
            assert mean((1+u*c)**(l-1)*s.chebyshevt(l,c))==0
            # Dropping one factor r in the clock creates this forbidden mode.
            assert s.expand(mean((1+u*c)**l*s.chebyshevt(l,c)))==u**l/2**l
def radial(l,p):
    return s.factor(mean((1+u*c)**(l-1)*s.chebyshevt(p,c))/(1+u)**(l-1))
ratio=s.factor(radial(6,4)/radial(4,2))
assert s.factor(ratio-s.Rational(5,12)*u**2/(1+u)**2)==0
assert avg(prod(D,Q))==0 and avg(D*prod(D,Y))==0
print('ratio',ratio,'wrong clock, degree four',mean((1+u*c)**4*s.chebyshevt(4,c)).expand())
print('PASS independent angular and radial identities with forbidden-mode control')

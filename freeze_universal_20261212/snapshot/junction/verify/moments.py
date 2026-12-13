"""Verify Mellin multipliers and the jet elimination by finite algebra."""
import sympy as S
from math import comb
z=S.symbols('z')
def check(x):
    if S.cancel(x)!=0:raise ArithmeticError(x)
def direct(m):
    # Expand cos(m theta)=T_m(cos theta) and integrate powers of cos via beta.
    u=S.symbols('u')
    pol=S.Poly(S.chebyshevt(m,u),u)
    return S.factor(sum(c*S.rf(S.Rational(1,2),k//2)/S.rf((1+z)/2,k//2)
                        for (k,),c in pol.terms()))
for m in range(0,22,2):
    R=direct(m)
    check(R-S.prod((l-z)/(l+z) for l in range(1,m,2)))
    check(R.subs(z,0)-1)
    print('m and reduced moment at z=2',m,R.subs(z,2))
D=-z-1
check((1+z)*(3+z)*direct(2)-(2+D)*(2-D))
check((1+z)*(3+z)*direct(4)-(2+D)*(4+D))
check(S.Rational(1,32)*(1+S.Rational(6,2))-S.Rational(1,8))
# Look for resonant integer Taylor powers in the dilation equation.
print('integer powers killing the two-term dilation symbol',
      [i for i in range(0,33) if (2-i)*2**(i+1)==4+i])
for ell in [2,4,6,12,20]:
    b=lambda m:S.Rational(comb(ell+m,(ell+m)//2)*comb(ell-m,(ell-m)//2),4**ell)
    check(sum(b(m) for m in range(-ell,ell+1,2))-1)
    if sum(b(m)/m**2 for m in range(2,ell+1,2))<=0:raise ArithmeticError
print('PASS beta evaluations, Euler signs, contraction, positive residues and frame weights')

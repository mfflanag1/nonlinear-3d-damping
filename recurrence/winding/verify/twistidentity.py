"""Exact derivative calculation and sample of the twist sign at the center and edge."""
from radialclock import Star,np
import sympy as sy
r=sy.symbols('r',positive=True)
U=sy.Function('U')(r)
D=sy.Function('D')(r)
z=2*r**4*U
for _ in range(4):
    z=z.diff(r)/(2*r)
for i in range(4,1,-1):
    z=z.subs(U.diff(r,i),(D-2*U.diff(r)/r).diff(r,i-2))
expected=(D.diff(r,2)+8*D.diff(r)/r+3*(D-3*U.diff(r)/r)/r**2)/8
assert sy.simplify(z-expected)==0
# For a quadratic density perturbation, integrate Poisson first.
L=sy.symbols("L")
central=2*r**4*(r**2/6+L*r**4/40)
for _ in range(4):
    central=central.diff(r)/(2*r)
assert sy.simplify(central-6*L/5)==0
print('identity exact; central coefficient',sy.simplify(central))
for k in (1.01,1.75,2.6,3.22,3.45):
    star=Star(k)
    x=np.geomspace(1.e-3/star.R,.99999,650)
    y,dy=star.sol(x*star.R)
    q=y/star.g
    qr=dy*star.R/star.g
    n=star.n
    d=star.c*q**n
    dr=n*d*qr/q
    drr=(n-1)*dr*qr/q+n*d*(-2*qr/x-d)/q
    man=(drr+8*dr/x+3*(d+3*qr/x)/x**2)/8
    m=-x*d/qr
    t=-n*x*qr/q
    w=(1-1/n)*t
    other=qr*(m*t*(m+6-w)+3*(3-m))/(8*x**3)
    assert max(man)<0 and np.max(abs(man/other-1))<.001
    wrong=(drr+3*(d+3*qr/x)/x**2)/8
    print('k %.3f max sign %.5g missing derivative max %.6g'%(k,max(man),max(wrong)))
    assert max(wrong)>0
print('PASS independent radial formulas, incomplete derivative loses strict sign')

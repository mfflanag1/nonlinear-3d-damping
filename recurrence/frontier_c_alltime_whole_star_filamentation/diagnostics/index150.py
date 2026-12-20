"""Local identities and k=3/2 exterior margins. Use python -B. No files generated."""
import sys
from pathlib import Path
from fractions import Fraction as F

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'verify/inputs'))
from profile_arb import Profile, B, one, cover, check, ctx

P = Profile(150)
P.certify()
M = P.A(P.R)*P.R**3
def jet(r):
    y = P.y(r).nonnegative_part()
    A = P.A(r)
    H = (A+y**3)/2
    Hp = (y**3-3*A)/(4*r*r)-3*y**2*A/4
    return r*r*A/2-y, H, Hp, -Hp/(3*H**(B(5)/3))

def near(r):
    e,H,Hp,_ = jet(r)
    d = M/P.R-e
    V = 2*r*r*(P.y(r)+e)
    return (d*d-V*d**3/M**2)/d**3 > -Hp/(3*H*H)

def outer(r):
    _,H,Hp,_ = jet(r)
    S = P.switch(r)*P.A(r)*P.y(r).nonnegative_part()/(16*r**4)
    return Hp < 0 and (350+r*r)*S > 9*H*Hp and S > 3*B('1.56')*H*H*Hp

r1,r2,r3 = map(B, ('3.6','4.3','4.8'))
vac = (2/M)**(B(2)/3)/2
lam = B('.16')/7
def slope(r):
    return lam/(jet(r)[1]*(1+lam*r*r))

check(P.C**4*P.A(P.C)<7 and jet(B('3.8'))[0]>B('.01'), 'edge')
check(jet(r3)[0]>B('.08') and jet(r3)[0]-jet(r2)[0]>B('.0275'), 'turn')
check(vac>jet(r1)[3] and vac>B('.90')*jet(r2)[3], 'left tangent')
check(r1*r1*P.A(r1)>P.y(r1) and slope(r1)>B('.60'), 'slope')
check(2*(M/P.R-jet(r2)[0])<one/2 and 1+slope(r2)/2>B('.39').exp(), 'far')
cells = [cover(P.C.lower(), B('3.8').upper(), near),
         cover(B('4.7').lower(), r3.upper(), lambda r:P.switch(r)>0),
         cover(r3.lower(),P.R.upper(),outer)]
print('Arb bits',ctx.prec,'exterior cells',cells)

# Integrate degree <= 6 exactly on any oriented interval.
def quad(f, a, b):
    w = [41,216,27,272,27,216,41]
    return (b-a)*sum(c*f(a+(b-a)*F(i,6)) for i,c in enumerate(w))/840

# (9) minus its diagonal primitive vs. (10). m=d_c=b_1=1, a=2.
def cost(I,Y,v):
    def bulk(x,y):
        q = max(F(0),1-y)
        return (-2*q**3/3+y*q*q)*(-v*x)+q*q*x*x/2
    def diag(y):
        q = 1-y
        return (3*q*q-2*y*q)*(-v*y)-q*y*y
    def bracket(y):
        q = 1-y
        return (y-I)*(3*q*q*v-2*q*(y*v-(y+I)/2))
    lo = min(I,F(1))
    z = bulk(I,Y)-bulk(I,I)-quad(diag,lo,Y)
    assert z == quad(bracket,lo,Y)
    return z

for I in [F(1,4),F(3,4),F(7,4)]:
    for Y in [F(0),F(1,2),F(7,8),F(1)]:
        assert (cost(I,Y,F(3,4)) == 0 if I>1 and Y==1 else cost(I,Y,F(3,4)) > 0)
assert cost(F(99,100),F(1),F(2)) < 0  # reversed twist
for k,a in [(F(39,20),F(7,4)),(F(41,20),F(7,4)),(F(3,2),F(9,8))]:
    nu = 2*(a+4)/(k+3)
    assert a-2*(k-1)>-F(1,2) and a<=k<a+1
    assert nu+2*(k-a-1)/(k+3) == nu/2+2*(k+1-a/2)/(k+3) == 2
    assert nu < (F(75,32) if a==F(7,4) else (a+4)/2)


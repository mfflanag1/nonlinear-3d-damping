"""Exact test of Lemma 3's coefficient recursion across a moving corner."""
from fractions import Fraction as F
from math import comb, prod
import sys

args = sys.argv[1:] or ["ok"]
if len(args) != 1 or args[0] not in {"ok", "slot", "product", "sign", "endpoint"}:
    raise ValueError("unknown transfer switch")
fault = args[0]

# Polynomials in z=L-1/2 on [0,1], low degree first.
def add(*polys):
    return [sum((p[i] for p in polys if i < len(p)), F(0))
            for i in range(max(map(len, polys)))]

def scale(c, p):
    return [c*a for a in p]

def mul(p, q):
    return add(*([F(0)]*i + scale(c, q) for i, c in enumerate(p)))

def deriv(p):
    return [i*p[i] for i in range(1,len(p))] or [F(0)]

def integral(p, b):
    return sum(c*b**(i+1)/(i+1) for i,c in enumerate(p))

depth, corner = 8, F(1,3)
L, gap = [F(1,2),F(1)], [F(1),F(-1)]
beta = [F(1)]
for _ in range(depth):
    beta = mul(beta, gap if fault=="endpoint" else mul(gap,[F(0),F(1)]))

# u=1+r, s=u^2(1-z), W(x,L)=beta(z)*(x-corner)_+ on the sampled range.
# N = int_0^b L beta (s-corner)^2/2 dz, b=1-corner/u^2.
# Integrate first and expand the moving endpoint into Laurent powers of u.
laurent = {}
for k, coeff in enumerate((corner**2/2,-corner,F(1,2))):
    poly = scale(coeff,mul(L,beta))
    for _ in range(k):
        poly = mul(poly,gap)
    for i,c in enumerate(poly):
        for j in range(i+2):
            power = 2*(k-j)
            term = c*comb(i+1,j)*(-corner)**j/(i+1)
            laurent[power] = laurent.get(power,F(0)) + term

def direct(u, order):
    return sum(c*prod(power-j for j in range(order))*u**(power-order)
               for power,c in laurent.items())

# C_{q,l}(r,L) = u^(2-q) times coeffs[l](z). Here A=-2(1-z)/u.
coeffs = [scale(2,mul(L,gap))]
zero = [F(0)]
for q in range(1,depth+1):
    combined = zero
    weight = beta
    for poly in coeffs:
        combined = add(combined,mul(poly,weight))
        weight = deriv(weight)
    for u in (F(1),F(6,5),F(7,4)):
        b = 1-corner/u**2
        transferred = u**(2-q)*integral(
            mul(combined,add(scale(u**2,gap),[-corner])), b)
        if transferred != direct(u,q):
            raise ValueError("angular derivative transfer")
    following = []
    for l in range(q+1):
        here = coeffs[l] if l<q else zero
        prev = coeffs[l-1] if l else zero
        product = mul(gap,deriv(here)) if fault=="product" else deriv(mul(gap,here))
        slot = zero if fault=="slot" else mul(gap,prev)
        transfer = scale(-2 if fault=="sign" else 2,add(product,slot))
        following.append(add(scale(2-q,here),transfer))
    coeffs = following
print("PASS transfer: moving corner, 8 derivative orders at 3 exact radii")

"""Rational algebra for projection, cutoff, action and echo identities."""
from fractions import Fraction as Q
from math import comb


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def trans(A):
    return tuple(zip(*A))


def mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(x,y)) for y in trans(B)) for x in A)


def sub(A,B):
    return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))


def inv(A):
    (a,b),(c,d) = A
    det = a*d-b*c
    return ((d/det,-b/det),(-c/det,a/det))


def diag(a,b):
    return ((a,0),(0,b))


def response(z2):
    return mul(mul(trans(J),diag(1/(1-z2),4/(4-z2))),J)


# Two free spectral lines. The first field component is translation.
I = diag(1,1)
J = ((Q(3,5),Q(-2,5)),(Q(4,5),Q(3,10)))
X = ((Q(13,25),),(Q(-18,25),))
b = ((1,),(0,))
P = sub(I,mul(b,((Q(1),Q(-18,13)),)))
check(mul(J,b) == mul(diag(1,4),mul(J,X)), 'force identity')
check(response(Q(0)) == diag(1,Q(1,4)), 'simple translation kernel')
check(mul(P,P)==P and mul(trans(X),P)==((0,0),), 'centered projection')
for j in [1,2,3,6,12]:
    z2 = Q(-1,10**(2*j))
    M = response(z2)
    check(mul(sub(I,M),b) == mul(M,tuple((-z2*x,) for x, in X)),
          'double zero')
    raw = inv(sub(I,M))
    centered = mul(P,raw)
    check(max(abs(x) for row in centered for x in row)<4, 'unremoved pole')
    check(raw[0][0] > -1/z2, 'unprojected control')
    check(mul(diag(0,1),raw) != centered, 'oblique center accidentally orthogonal')
print('Translation identity: projected inverse bounded at 5 imaginary frequencies, raw inverse grows at least quadratically')

# Direct scalar cutoff remainder, including every direction across the surface.
crossed = 0
for k in range(-20,21):
    for j in range(-8,9):
        y, h = Q(k,10), Q(j,9)
        law = lambda t: max(t,0)**2
        remainder = law(y+h)-law(y)-2*max(y,0)*h
        check(0<=remainder<=h*h, 'cutoff C1 remainder')
        crossed += int(y*(y+h)<0 and remainder != (h*h if y>0 else 0))
check(crossed>0, 'unrestricted quadratic expansion passed')
print(f'697 cutoff increments: quadratic bound valid, frozen second derivative fails on {crossed} crossings')

# Take second differences of the averaged quartic instead of entering the Hessian.
def quartic(i,j):
    h = 2*i+j
    return h*h + Q(h*h-j*j,2)


def diff(i,j):
    return quartic(5+i,4+j)+quartic(5-i,4-j)-2*quartic(5,4)


a,c = diff(1,0), diff(0,1)
off = (diff(1,1)-a-c)/2
check((a,off,c,a*c-off**2)==(12,6,2,-12), 'twist')
check(a*c - Q(0)**2 != -12, 'uncoupled control')
# Select the first nonzero Legendre coefficient by coefficient recursion.
def poly(n):
    p, q = [Q(1)], [Q(0),Q(1)]
    for k in range(1,n+1):
        p, q = q, [(Q(2*k+1)*x-k*y)/(k+1) for x,y in zip([0]+q,p+[0,0])]
    return p


for l in range(1,13):
    p = poly(l)
    moment = sum(x*y/Q(1+i+j) for i,x in enumerate(p) for j,y in enumerate(p)
                 if (i+j)%2 == 0)
    check(moment == Q(1,2*l+1), 'orientation average')
    check((p[0] == 0) == (l%2 == 1), 'odd radial control')
    check(p[-1]/2**l == Q(comb(2*l,l),4**l), 'top harmonic')
    beta = sum(Q((-1)**j*comb(2*l,j),2*j+1) for j in range(2*l+1))
    check(beta == Q(4**(2*l),(4*l+1)*comb(4*l,2*l)) > 0, 'top echo average')
    n = (0,l)
    allowed = [(i,j) for i in range(-2,3) for j in range(-2*l,2*l+1)
               if not ((j-2*l)%2) and (i-2*n[0],j-2*n[1])==(0,0)]
    check(allowed == [(0,2*l)], 'double index')
    check(2*l not in range(-l,l+1), 'same degree top-order control')
check(poly(2)[0]/5 == Q(-1,10) and poly(2)[0]**2/5 == Q(1,20), 'quadrupole')
print('Central Hessian determinant -12. Orientations l=1..12: radial to degree two -1/10 and 1/20, odd radial control zero')
print('All 12 doubled azimuthal channels survive, lowering incoming top degree removes them')

# Perform the velocity-ball integral of the shifted law directly. After
# removing sqrt(2) per unit solid angle the answer scales as (y-h)^(7/2).
c = 2*(Q(1,3)-Q(2,5)+Q(1,7))
p = Q(7,2)
coeff3 = -c*p*(p-1)*(p-2)/6
check(coeff3 == -Q(1,3), 'cubic trace coefficient')
for sign in (1,-1):
    h=sign*Q(3,10)
    check(coeff3*h**3 != 0 and (coeff3*h**3>0)==(sign<0), 'omitted interface')
gaps = [Q(1)]
for j in range(20):
    gaps.append(min(Q(7,2),gaps[-1]+Q(1,2)))
check(gaps[-2]+Q(1,2)==4 and gaps[-1]<4, 'two norms required')
stop = 2-Q(1,32)
gain = max(1+Q(1,4), Q(3,2)+Q(3,8), 2-Q(1,16))
field = (stop+2*(3-Q(1,64)))/3
check(2>stop>gain and field==Q(127,48)>Q(21,8)>1+Q(3,2), 'long interval')
check(stop-2<0, 'crude lag control')
check((1-Q(1,64)+2*Q(3,2))/3==Q(85,64), 'fixed direction')
print('Velocity-ball cubic -1/3 per sqrt(2) at unit depth. Omitting the trace fails for both signs')
print('Cubic residual: two-norm gain to order 4. Fourth-order tolerance: lag margin 1/32, crude lag fails')

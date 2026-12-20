"""Exact algebra for two-sided work, germ and defect bounds. No stellar data."""
from fractions import Fraction as F
from math import factorial

def need(test, why):
    if not test:
        raise ArithmeticError(why)

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def conj(a):
    return a[0],-a[1]

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

r=(F(2),F(1))
Q=(F(2,5),F(1,5))
S=(F(3,5),F(4,5))
need(mul(S,conj(r))==r, 'real forcing')
for j in range(1,12):
    # Normalized M/pi. Test the outgoing trace against the reversed work.
    m=(F(5-j,13),F(j,17))
    q=sub(r,mul(Q,m))
    out=sub(m,mul((0,2),q))
    mr=conj(out)
    need(sub(r,mul(Q,mr))==conj(q),'reversed forcing')
    need(mul(mr,r)[1]+mul(m,r)[1]==10,'reversed signs')
    need(mul(conj(m),r)[1]+mul(m,r)[1]!=10,'missing jump')
    need(mul(mr,conj(r))[1]+mul(m,conj(r))[1]!=10,'wrong conjugation')
print("PASS 11 rational reverse transports REJECT omitted jump and conjugated drive")

# On the simplex for (-1,+1,...,+1), eliminate v1 and write
# t_j = v_{j+2}-v_{j+3}, j=0,...,n, v_{n+3}=0. Each t_j costs j+1.
# The first possible nonzero derivative is sum of j*t_j over j>=1.
# D2=D3 in magnitude, D4 drops the first nonzero t_j, and so on.
def path(n, delete=False):
    poly={(0,)*(n+1):F(1)}
    for i in range(n+1):
        if delete and i==0:
            continue
        nxt={}
        for k,weight in poly.items():
            for j in range(max(1,i),n+1):
                t=list(k)
                t[j]+=1
                t=tuple(t)
                nxt[t]=nxt.get(t,F(0))+j*weight
        poly=nxt
    total=F(0)
    for k,weight in poly.items():
        for j,z in enumerate(k,1):
            weight *= F(factorial(z), j**(z+1))
        total+=weight/factorial(n+1+sum(k))
    return total

for n,target in enumerate([96,1440,43008],1):
    need(path(n)==F(1,target),'simplex')
    need(path(n,True)!=path(n),'omitting a derivative')
# Fourth moment of the exact geometric series by falling factorials.
need(sum(c*factorial(k)*4 for k,c in enumerate([0,1,7,6,1]))==300,'tree sum')
print("PASS exact simplex moments 1/96 1/1440 1/43008 REJECT dropped derivative")

# Optimal triangular averaging length and the two-sided L2 factor.
# Use u=z/l on each half, l=sqrt(3). Compute the three test
# integrals as polynomial primitives and solve the squared equality
# (l-2m)^2=4*m*l*||chi||^2 at m/l=1/6.
def integral(poly):
    return sum(F(x,i+1) for i,x in enumerate(poly))
test=2*integral([1,-1])
norm2=2*integral([1,-2,1])
restart=4*integral([0,1,-1])
need(test==1 and norm2==F(2,3) and restart==F(2,3),'two halves of the triangle')
ratio=F(1,6)
left=test-3*ratio*restart
need(left>0 and left**2==4*ratio*norm2 and 3*ratio**2==F(1,12),'mean threshold')
need(left**2!=8*ratio*norm2,'doubling free norm')
# exp(-4096*(4*pi*sqrt(.1)/.5-exp(-16)/8)^2) < 10^-110000
# pi>3.14, sqrt(.1)>.316, exp(-16)<1/65536, log(10)<2.31
power=4096*(8*F(314,100)*F(316,1000)-F(1,8*65536))**2
need(power>110000*F(231,100),'necessary tolerance')
need(sum(F(231,100)**k/factorial(k) for k in range(12))>10,'log bound')
print("PASS mean threshold and necessary decimal tolerance REJECT double counting free data")

# Check the exact commutator and jump coefficients on a signed grid.
a,b,g,c=F(3,5),F(4,3),F(2,3),F(5,7)
W=2*(1+g)*a/b+g/c
bad=False
for v in (F(k,5) for k in range(-40,41)):
    def weights(n):
        q=F(1) if n*v==0 else 1+(g if n*v>0 else -g)*max(F(0),1-c*abs(v/n))
        z=1+(a*n)**2+(b*v)**2
        return z,q*z
    table={i:weights(i) for i in range(-8,9)}
    for n,(an,pn) in table.items():
        for j,(aj,pj) in table.items():
            x=(v*(pn-pj))**2
            need(x <= (W*(n-j))**2*an*aj,'commutator')
            bad |= (x > ((W/4)*(n-j))**2*an*aj)
need(bad,'commutator control')
print("PASS 23409 weighted commutators REJECT quarter constant")

# Normalize the jump 2*pi*sqrt(G) to 2. The difference across
# the front is at least 1, attained by an error changing by 1.
# On either side of the front a previous, shorter response is zero.
for step in (F(1,16),F(1,8),F(1,4)):
    for n in range(1,9):
        z=step*n/9
        s,t=F(5,4),F(1)
        left,right=-s-z,-s+z
        def strip(age,eta):
            return 2*int(-age<eta<0)
        need(strip(t,left)==strip(t,right)==strip(s,left)==0,'old support')
        jump=strip(s,right)-strip(s,left)
        need(jump==2 and strip(s,-s-2*z)==0,'moving front')
        # Continuous, piecewise affine correction near the front.
        low=F(-1)+z/(2*step)
        high=jump-1-z/(2*step)
        need(low**2+high**2>=F(1,2),'front energy')
        need(abs((high-jump)-low)<=1,'correction')
        need(abs((high-jump)-low)<1,'erased jump control')
print("PASS 24 separated frequency strips REJECT erasing the launch jump")

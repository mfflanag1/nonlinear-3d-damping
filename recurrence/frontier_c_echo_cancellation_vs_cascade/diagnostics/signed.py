"""Rational checks on time ordering, the cutoff primitive and the dyadic estimates."""
from fractions import Fraction as F
from math import comb, exp

def poly(*a):
    return [F(x) for x in a]

def add(*args):
    a=[F(0)]*max(map(len,args))
    for b in args:
        for i,x in enumerate(b):
            a[i]+=x
    return a

def mul(a,*args):
    for b in args:
        c=[F(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]+=x*y
        a=c
    return a

def primitive(a):
    return [F(0)]+[x/(j+1) for j,x in enumerate(a)]

def integrate(a):
    return sum(primitive(a))

def causal(a,c):
    # integral of a(s-u)c(u) over the past segment 0<u<s
    ans=[F(0)]*(len(a)+len(c))
    for j,x in enumerate(a):
        for k,y in enumerate(c):
            ans[j+k+1]+=x*y*sum(F((-1)**r*comb(j,r),r+k+1) for r in range(j+1))
    return ans

def require(truth,what):
    if not truth: raise SystemExit("FAIL "+what)

rejected=[]
def reject(name,ok):
    require(not ok,"surviving mutation "+name)
    rejected.append(name)

# Exact history with a polynomial probability kernel and a nonzero transport source.
b=poly(1,4,-9,2)
source=poly(-1,7,-2)
lag=poly(1,-1)
factor=poly(F(9,5))
f=add(poly(F(7,3)),primitive(add(mul(b,factor),source)))
raw=integrate(mul(lag,b,f))
for k in [poly(0,6,-6),poly(0,0,30,-60,30),poly(0,12,-24,12)]:
    require(integrate(k)==1,"kernel probability")
    C=causal(b,add(poly(1),mul(poly(-1),primitive(k))))
    R=causal(b,k)
    require(primitive(add(b,mul(poly(-1),R)))==C,"causal derivative")
    terms=[integrate(p) for p in [mul(f,C),mul(poly(-F(1,2)),factor,C,C),
                                  mul(lag,f,R),mul(lag,poly(-1),C,factor,R),
                                  mul(lag,poly(-1),C,source)]]
    require(sum(terms)==raw,"time-ordered identity")
    for i,x in enumerate(terms):
        require(x!=0,"nontrivial deletion")
        reject("delete term "+str(i+1),sum(terms)-x==raw)
    require(integrate(add(C,mul(lag,R)))==integrate(mul(lag,b)),"independent pulse")
print("PASS three causal kernels, direct vs corrected integral",str(raw))
# Test both sides of the vacuum with an energy path crossing the cutoff.
# e_c=0, a=1, f=4. The primitive is 4E+16/3-1_{E<0} E^3/3.
def eta(E):
    return 4*E+F(16,3)-min(E,F(0))**3/3
for e in [-2,-1,0,1,2]:
    for d in [-1,1]:
        change=eta(F(e+d))-eta(F(e))
        h=poly(4) if e+F(d,2)>=0 else add(poly(4),mul(poly(-1),poly(e,d),poly(e,d)))
        require(change==d*integrate(h),"cutoff work")
reject("squared law through vacuum",eta(F(2))-eta(F(1))==4-F(7,3))
print("PASS oriented work through the moving cutoff, both signs")
# The low-pass cut discards off-resonant pairs on entire rectangles.
tested=0
for A in [128,256,512,1024]:
    for l in [1,2,4,8]:
        for s in [A//2,A,2*A-4*l]:
            for t in [s+l,s+4*l]:
                for n in range(-A//(16*l)+1,A//(16*l)):
                    if not n: continue
                    for m in [n-2,n-1,n+1,n+2]:
                        if not m: continue
                        tested+=1
                        require(abs(m*s-n*t)>=A//4,"low output support")
reject("extend to long delay",abs(2*128-1*256)>=128//4)
reject("allow equal harmonics",abs(128-129)>=128//4)
print("PASS separated pairs",tested)
# Scale-invariant part of the Schur estimate. Exercise 80 scale offsets.
def total(z,p):
    return sum(z*z*2**(p*j)*exp(-z*2**j) for j in range(81))
worst=max(total(2**(-j/4),2) for j in range(-20,301))
require(worst<2,"dyadic square")
reject("lose high-harmonic gain",total(2**-30,3)<2)
a=F(1,10000)
b0=F(1,1000)
u=F(3,2000)
p=F(1,128)
losses=[(b0+3*a)/2,a+u/2,2*b0-u,a+b0-u/2]
require(max(losses)==F(17,20000)<b0,"phase slack")
require(3*p-F(1,8)<-p/2,"slice cutoff")
require(min(F(1,16)-b0,F(1,8)-(a+b0)/2)>F(1,20),"path slack")
require((1+F(1,20))/3+2*(2-b0)/3>1+F(17,25),"force slack")
reject("global old derivative on each block",a+b0<b0)
reject("too many low harmonics",3*F(1,16)-F(1,8)<-F(1,32))
reject("constant exponential on log squared",all(n*n<=10*n for n in range(1,100)))
print("PASS dyadic sum below 2, phase margin",b0-max(losses))
print("PASS",len(rejected),"mutations rejected,",len(set(rejected)),"distinct changes")


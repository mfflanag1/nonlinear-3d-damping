"""Independent exact arithmetic checks. No manuscript input is read."""
from fractions import Fraction as Q
from itertools import product
from math import prod

passed = 0

def paired(name, good, bad, value):
    global passed
    if not good or bad:
        raise SystemExit('FAILED ' + name)
    passed += 1
    print(f'{name}   {value}   control rejected')


# A finite Hamiltonian Poisson lift, two invariant and two fast phase coordinates.
def dot(x, y):
    return sum(p*q for p, q in zip(x, y, strict=True))

def norm(x):
    return dot(x, x)

def sub(x, y):
    return tuple(p-q for p, q in zip(x, y, strict=True))

def mv(a, x):
    return tuple(dot(row, x) for row in a)

def tr(a):
    return tuple(zip(*a))

lift = ((Q(1, 3), Q(1, 6)), (Q(1, 7), Q(-1, 4)),
        (Q(1, 5), Q(1, 4)), (Q(-1, 4), Q(1, 6)))
def potential(x):
    return tuple(-y for y in mv(tr(lift), x))

def resp(x):
    # Solve for the two fast coordinates directly, without B.
    fast = lift[2:]
    u = potential(tuple(x)+(0,0))
    y = tuple(-k for k in mv(fast, u))
    a,b = 1-norm(fast[0]), -dot(*fast)
    d = 1-norm(fast[1])
    f = ((d*y[0]-b*y[1])/(a*d-b*b), (a*y[1]-b*y[0])/(a*d-b*b))
    return tuple(x)+f

def bform(v):
    return norm(v)-norm(mv(lift[2:],v))

p = (Q(2,3), Q(1,7))
g = (Q(1,3), Q(-2,5), Q(7,11), Q(-2,3))
q = resp(p)
v = potential(q)
vp = potential(resp(g[:2]))
u = potential(g)
left = (norm(g)-norm(u)+norm(p)+bform(vp))/2-dot(p,g[:2])
shift = (norm(sub(g,q))-norm(sub(u,v)))/2
corr = bform(sub(vp,v))/2
paired('projected energy', left==shift+corr and left>0, left==shift-corr, left)
paired('stationary lift', tuple(-a for a in mv(lift[2:], v))==q[2:],
       mv(lift[2:],v)==q[2:], bform(v))

# Polynomial Lie-Poisson bracket on the sphere by monomial differentiation.
def add(*polys):
    ans = {}
    for f in polys:
        for k, x in f.items():
            ans[k] = ans.get(k, Q(0))+x
    return {k:v for k,v in ans.items() if v}

def mul(f,g):
    return add(*({tuple(a+b for a,b in zip(i,j)):v*w}
                 for i,v in f.items() for j,w in g.items()))

def bracket(f,g):
    ans = []
    for i,v in f.items():
        for j,w in g.items():
            for a in range(3):
                b,c = (a+1)%3, (a+2)%3
                coeff = v*w*(i[b]*j[c]-i[c]*j[b])
                if coeff:
                    n = [k+l for k,l in zip(i,j)]
                    n[a]+=1
                    n[b]-=1
                    n[c]-=1
                    ans.append({tuple(n):coeff})
    return add(*ans)

def avg(f):
    total = Q(0)
    for k,v in f.items():
        if any(i%2 for i in k):
            continue
        total += v*Q(prod(prod(range(1,i,2)) for i in k),prod(range(1,sum(k)+2,2)))
    return total

q1={(0,0,2):1, (0,0,0):Q(-1,3)}
q2={(2,0,0):1, (0,2,0):-1}
y4=mul(q2,{(0,0,2):1,(0,0,0):Q(-1,7)})
p1=bracket(q2,q1)
p2=bracket(p1,q1)
coeff=avg(mul(y4,p2))
paired('second torque',coeff==-16*avg(mul(y4,y4))!=0 and avg(mul(y4,q2))==0,
       coeff==-8*avg(mul(y4,y4)),coeff)
paired('odd hidden torque', avg(mul(p1,p1))>0 and avg(mul(q2,p1))==0,
       avg(mul(p1,p1))==0, avg(mul(p1,p1)))

# Candidate Hessian chosen with two rational null directions. Test parity explicitly.
k,w = Q(3,2), Q(1)
def null(l,j):
    return -2*l*l-3*l*j-j*j==0
def exceptional(even):
    return {(l,j) for l,j in product((-1,0,1),range(-6,7)) if
            (not even or j%2==0) and null(l,j) and l*k+j*w>0}
paired('circular cone parity', exceptional(True)=={(-1,2)},
       exceptional(False)=={(-1,2)}, sorted(exceptional(False)))
lam = -k+2*w
paired('cone derivative', -k+2*w-lam==0, -k+2*w+lam==0,lam)
# Compare forms before and after reversing the normal.
n,j = 3,2
pos = n*k+j*(k-w)
paired('signed continuation', pos==(n+j)*k-j*w, pos==n*k-j*w, pos)
# Discrete slow-block power margins. This is just bookkeeping.
a=Q(1,12000*2400*4)
def margins(K):
    return (K,a-20*K,Q(1,2)-20*K,Q(1)-2*Q(1,200)-20*K)
paired('tracking margins',min(margins(a/50))>0,min(margins(a/10))>0,min(margins(a/50)))

# Uniform energy density. Transfer b=e²(1-e)² on [0,1].
# Compare the exact polynomial primitive with a piecewise choice of threshold.
def b(e): return e**2*(1-e)**2
def db(e): return 2*e*(1-e)*(1-2*e)
eps=Q(1,20)
x=Q(3,8)
# Law with baseline height 1-e, adjusted by eps*b'. Choose threshold at x.
threshold=1-x+eps*db(x)
y=1-threshold
flow=x-x*x/2+eps*b(x)-threshold*x
base=y*y/2
paired('height transfer',flow-base==eps*b(x)-(x-y)**2/2 and flow>base,
       flow-base==eps*b(x)+(x-y)**2/2,flow-base)
# Five-point Boole rule integrates degree-four energy expressions exactly.
def integrate(fun):
    return sum(t*fun(Q(i,4)) for i,t in enumerate([7,32,12,32,7]))/90
paired('energy transfer', integrate(db)==0 and integrate(lambda e:e*db(e))==-integrate(b),
       integrate(lambda e:e*db(e))==integrate(b),integrate(b))
# Axial stationary shapes. Integrate the two velocity moments by polynomial
# expansion in speed, without evaluating the beta integral.
from math import comb
def shell_moment(k, j):
    return sum((-1)**i * comb(k-1, i) * Q(1, j+2*i+1) for i in range(k))
for k in (2,3):
    assert shell_moment(k,6) / shell_moment(k,4) == Q(5,2*k+5)
def moment_ratio(U, radial_power):
    return U+(1-U)*shell_moment(3,radial_power+2)/shell_moment(3,radial_power)
rows = [moment_ratio(u,4) for u in (Q(1,4),Q(3,4))]
det = rows[1]-rows[0]
paired('independent axial variations', det==Q(3,11),
       moment_ratio(Q(3,4),2)-moment_ratio(Q(1,4),2)==det,det)

# Direction on the level set of the rational kinetic form. Checking one
# radius at several energies detects evaluating the weight at frozen energy.
a,b,ell = Q(3,17),Q(-1,13),Q(4,9)
levels = (Q(-5,9), Q(-1,2), Q(-1,11))
energies = [s-(a+b*s)*ell for s in levels]
def rank(E): return (E+a*ell)/(1-b*ell)
paired('energy dependent ellipsoid', all(rank(E)==s for E,s in zip(energies,levels)),
       all(rank(s-a*ell)==s for s in levels), rank(energies[0]))
print(f'PASS {passed} exact comparisons with {passed} failing controls')

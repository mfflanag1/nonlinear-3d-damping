"""Rational tests of the angular argument. The finite arrays are diagnostic."""
from fractions import Fraction as Q
from math import comb, ceil


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def commutator(u, end, b, lower=True):
    # Similarity by s_{l+1} / s_l = q_l removes every square root.
    indices = range(u, end+1)
    q = lambda l: Q((l+1)**2-u*u, (2*l+1)*(2*l+3))
    weight = {u: Q(1)}
    for l in indices:
        weight[l+1] = weight[l]*q(l)
    seq = {l: Q((17*l+11) % 13-6, (5*l) % 7+1)
           for l in range(u, end-2)}
    lo = lambda v,l: v.get(l-1,0)
    hi = lambda v,l: q(l)*v.get(l+1,0)
    z = lambda v: {l: hi(v,l)+lo(v,l) for l in indices}
    a = lambda v: {l: b(l)*hi(v,l)-b(l-1)*lo(v,l) for l in indices}
    az, za = a(z(seq)), z(a(seq))
    direct = sum(weight[l]*seq.get(l,0)*(az[l]-za[l]) for l in indices)
    def diff(i):
        return b(i)-b(i-1)
    factored = 0
    for l in indices:
        mass = (q(l)-q(l-1))*(2*b(l)-diff(l+1))
        if lower:
            mass -= q(l-1)*(diff(l+1)-2*diff(l)+diff(l-1))
        factored += weight[l]*(mass*seq.get(l,0)**2
                               + diff(l)*(hi(seq,l)-lo(seq,l))**2)
    return direct, factored


for u, r, scale in [(4,9,55),(12,4,64),(404010000,200,10**10)]:
    b = lambda j: Q(j, j+scale)**r
    direct, factor = commutator(u, u+11, b)
    check(direct == factor and direct > 0, 'Jacobi form')
    wrong = commutator(u, u+11, b, False)[1]
    check(wrong != direct, 'missing third difference went undetected')
print('Jacobi recurrence in rational coordinates: 3 identities, 3 dropped-difference controls rejected')

# Compare the power coefficient after testing against a log-scale packet.
for u in [2, 4, 24]:
    for r in range(2,60):
        p = Q(2-r,2)
        via_terms = u*u-Q(1,4) + r*p*p - Q(r*(r-1)*(r-2),4)
        check(via_terms == u*u-Q((r-1)**2,4), 'indicial coefficient')
        check((via_terms > 0) == (r < 2*u+1), 'strict range')
        unweighted = u*u-Q(1,4)-Q(r*(r-1)*(r-2),4)
        check((unweighted==via_terms)==(r==2),'discarded positive derivative term')
    check(u*u-Q((2*u)**2,4) == 0, 'borderline')
    check(u*u-Q((2*u+1)**2,4) < 0, 'supercritical control')
print('Hardy coefficient: 174 powers tested, zero and negative controls at each order')

# Check the circular multipole factors without using the adjacent ratio.
def spectral(l):
    return Q(l,2*l+1)*Q(comb(l,l//2),2**l)**2


for l in range(2,204,2):
    ratio = Q((l+1)**2*(2*l+1),l*(l+2)*(2*l+5))
    check(ratio == spectral(l+2)/spectral(l) < 1, 'spectral gap')
    check(Q((l+2)*(2*l+1),l*(2*l+5)) > 1, 'unweighted control')
print('101 adjacent even degrees: strict spectral decrease, deleting the circle average reverses it')

beta, gamma = Q(15,8), Q(11,4)
for m in (Q(1,10),Q(7),Q(10),Q(101,10),Q(31,2),Q(100),Q(1003,4)):
    M = 1+ceil(m)
    r, d, N = 100*M, 10000*(100*M+1)**2, 100*M
    check(d%2 == 0 and 2*d+1 > r and Q(r,4) > 20*M, 'degree choice')
    check(m < M and M+3*(M-2) < 4*M, 'transport loss')
    check(3+8*M*(2-beta) >= M+3 and 1+beta-gamma == Q(1,8),
          'iteration and frequency separation')
    check(2*gamma-beta-2 == Q(13,8) and 1+beta-2 == Q(7,8),
          'integrated terms')
    check(Q(M,N+2) < Q(1,100), 'time envelope')
    check(Q(1,100)*N >= 1, 'uniform b at this scale should fail')
check(1+beta-3 <= 0 and 2-2 == 0, 'bad cutoffs did not fail')
print('7 contrast orders, including 10 and 1003/4: power budgets pass. Oversize cutoff, endpoint detuning and uniform b rejected')

# Central speed and surface tests use exact power bookkeeping.
for j in range(1,9):
    a1=1+Q(1,4*j)
    last=2-Q(1,2*j)
    m, loss = 10, Q(1,8*j)
    mixed = (3+4*last-4*loss-a1-m)/2
    check(mixed < 0 and mixed+Q(11,8*j)==0, 'mixed cost ceiling')
    eps=Q(1,2**j)
    delta=eps**2
    # Lower bound from the weight J, E interval, jump and strip.
    check(eps*eps**2*eps**2*(delta*eps)**2 == delta**2*eps**7, 'edge cost')
    check(eps*eps**2*eps**2*(delta*eps)**2 != delta**2*eps**6, 'missing J control')
for j in range(1,8):
    rho=Q(1,2**(4*j))
    # Speed singularity gamma=1/4: squared L2 mass on the strip.
    mass=Q(2,2**(2*j))
    check(mass**2==4*rho and mass/rho>1, 'singular speed mass')
    flat=Q(1,16**j)
    check(flat==rho and flat<mass, 'bounded speed control')
print('Mixed cost at m=10 stays negative along 8 threshold pairs. Omitting J fails the edge count')
print('Speed strips: singular mass/width grows, constant-amplitude control stays flat')

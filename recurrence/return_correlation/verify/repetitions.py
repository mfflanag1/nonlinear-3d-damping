"""Exhaust the 52 set partitions of five locations using unconstrained repeated indices.
Compare the exact Mobius expansion with a direct permutation sum.
"""
import numpy as np
import itertools
from math import factorial
rng=np.random.default_rng(517165)
def partitions(word):
    if len(word)==5:
        yield word
        return
    for x in range(max(word)+2):
        yield from partitions(word+(x,))
words=list(partitions((0,)))
assert len(words)==52
def gram(shape):
    m,n=shape
    z=rng.normal(size=(m,n,2))+1j*rng.normal(size=(m,n,2))
    return z@z.conj().transpose(0,2,1)
def run(A):
    m=len(A)
    avg=A.mean(0)
    Z=np.sum(np.linalg.eigvalsh(avg)**5)
    Zprime=np.sum(np.linalg.eigvalsh(A)**5)/m
    # Unconstrained equalities are integrated by averaging singletons out first.
    mobius=0j
    ratios=np.zeros(4)
    for word in words:
        unique=set(word)
        repeats=[i for i in unique if word.count(i)>1]
        r=5-len(unique)
        coefficient=np.prod([(-1)**(word.count(i)-1)*factorial(word.count(i)-1)
                             for i in unique])
        val=0j
        for assign in itertools.product(range(m),repeat=len(repeats)):
            lookup=dict(zip(repeats,assign))
            mats=[A[lookup[i]] if i in lookup else avg for i in word]
            val+=np.trace(np.linalg.multi_dot(mats))
        val/=m**len(repeats)
        if r:
            bound=Zprime**(.25*r)*Z**(1-.25*r)
            ratios[r-1]=max(ratios[r-1],abs(val)/bound)
        mobius+=coefficient*val/m**r
    direct=sum(np.trace(A[i]@A[j]@A[k]@A[l]@A[h])
               for i,j,k,l,h in itertools.permutations(range(m),5))/m**5
    assert abs(mobius-direct)<1.e-11*Z and max(ratios)<1+1.e-11
    row=np.linalg.norm(A[0]@A[1]-A[1]@A[0])/(np.linalg.norm(A[0])*np.linalg.norm(A[1]))
    print("m",m,"commutator %.4f mixed"%row,np.round(ratios,6),
          "mobius residual %.2e distinct/Z %+.7f"%(abs(mobius-direct)/Z,direct.real/Z))
    return Z,Zprime,ratios
for m in (5,7,9):
    run(gram((m,6)))
    A=gram((m,4))
    A[1:]*=.000001
    Z,Zprime,ratios=run(A)
    # One active index approaches equality for every multiplicity class.
    # In this case omitting even a small part of the interpolation exponent fails.
    assert min(ratios)>.99 and min(ratios)*(Zprime/Z)**.03>1.2
# A rank-one tight concentration does not validate replacing the sum by sums of moduli.
A=gram((6,3))
terms=np.array([np.trace(A[i]@A[j]@A[k]@A[l]@A[h])
               for i,j,k,l,h in itertools.permutations(range(6),5)])
print("sign control: ratio %.6f"%(np.sum(abs(terms))/abs(terms.sum())))
assert np.sum(abs(terms))>1.02*abs(terms.sum())
print("PASS all 52 equality patterns, concentration, noncommutation and signed control")

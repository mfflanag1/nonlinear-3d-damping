"""Rational endpoint tests for the observation length and restart inequalities.
All exponents below are powers of B. A negative exponent is a divergent cost.
"""
from fractions import Fraction as F
def costs(t,e,l):
    # T=B^{-t}, delta=B^e, L0=B^{-l}. d is set to B.
    return (e-2*t+2+l/2,e+1-2*l,e-t+1,e+2-3*t/2)
for t in (F(5,3),F(13,7),F(27,14),F(2),F(3)):
    # Solve the first and second cost inequalities separately.
    lo=lambda e:4*t-4-2*e
    hi=lambda e:(e+1)/2
    ecrit=(8*t-9)/5
    l=F(4,5)*t-F(2,5)
    assert lo(ecrit)==l==hi(ecrit)
    a=costs(t,ecrit,l)
    c=costs(t,ecrit,l+F(1,20))
    f=costs(t,ecrit,l-F(1,20))
    assert min(a)==0 and min(c)<0 and min(f)<0
    print("time",t,"critical phase power",ecrit,"restart",l,"costs",*[str(x) for x in a],"mistimed",min(c),min(f))
# Exercise the full independent constraints, including endpoints on a grid
# of power inputs and the joint velocity bound at both endpoint scales.
for which in ('ninths','fifth'):
    mins=[]
    for i in range(101):
        t=F(5,3)+(F(27,14)-F(5,3))*F(i,100) if which=='ninths' else F(2)
        ratio=F(9,2) if which=='ninths' else F(5)
        e=(8*t-9)/5 if which=='ninths' else F(7,5)
        u=min(e+F(2,5)*ratio-t,e+ratio-F(5,2)*t)
        ledger=(5*e-8*t+9,2+F(3,2)*t-ratio,3-2*t+u,5-ratio,u-F(1,2))
        assert min(ledger)>=0
        mins.append(ledger)
    print(which,'minima: restart, drift, impulse, hot, bootstrap',*[str(min(x)) for x in zip(*mins)])
for ratio,t,size in [(F(9,2),F(5,3),F(161,26)),(F(5),F(2),F(32,7))]:
    e=(8*t-9)/5
    assert 1+ratio/e==size and 2+F(3,2)*t==ratio
    print('size power',size,'drift power zero, a single-speed logarithm would be lost')

def full(t):
    # Phase exponent, impulse exponent and restart exponent in the response proof.
    r=min(2+F(3,2)*t,4+t/2)
    e=max(t-1,(8*t-9)/5)+max(0,2*t-4)
    u=min(e+F(2,5)*r-t,e+r-F(5,2)*t)
    v=min(e,u)
    l=F(4,5)*t-F(2,5)
    ledger=costs(t,v,l)+(
        F(3,2)-t+l/2+min(F(1),u)/2, # transported star at restart
        F(3,2)-l/2,2-t/2, # fast and slow stellar sources
        F(5,6)-r/7-t/84, # hot interpolation
        F(11,2)-r,2+F(3,2)*t-r,4+t/2-r)
    assert min(ledger)>=0 and ledger[7]>=F(1,84)
    assert min(ledger[-2:])==0 and min(ledger[-2:])-F(1,100)<0
    return r,e,ledger
values=[full(1+F(i,300)) for i in range(601)]
print('full cost minima',*(str(min(x)) for x in zip(*(v[2] for v in values))))
for t,size,per in [(F(4,3),F(13),F(1,3)),(F(5,3),F(161,26),F(10,27)),
                   (F(2),F(32,7),F(2,5)),(F(3),F(21,10),F(6,11))]:
    r,e,a=full(t)
    assert 1+r/e==size and t/r==per
    print('table',t,'size',size,'period',per,'radius',1/r)
# s=1 test B'=L B, T=L^2/B with L logarithmic in 1/delta and 1/B.
# q=L^a loses against B^b only when b=0 and a>0.
assert full(F(1))[:2]==(F(7,2),0)
assert 2-F(3,2)*2==-1 and 2-F(3,2)*1>0  # T=L/B fails with enlarged B
print('PASS restart range, full source costs and table, mistimed controls rejected')

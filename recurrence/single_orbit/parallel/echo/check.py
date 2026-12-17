"""Scalar checks only. No discretized orbit enters the proof."""
from fractions import Fraction as Q
from math import sqrt

def check():
    # A smooth radial signed field D=-m/r² with m=r³(1-r)^3 on [0,1].
    # ∫ x·D (ρ_t−ρ_s) dx = −∫ mm'/r dr = −∫ m²/(2r²) dr.
    m = [0,0,0,1,-3,3,-1]
    stress = sum(-Q(a*b*j,i+j-1) for i,a in enumerate(m) if a
                 for j,b in enumerate(m) if b)
    norm = sum(Q(a*b,i+j-1) for i,a in enumerate(m) if a
               for j,b in enumerate(m) if b)
    assert stress == -norm/2 and norm > 0
    assert stress != norm/2

    # Clock coefficients. Reciprocal evaluation avoids subtractive cancellation.
    p,q = 1,0
    prev = 1
    for _ in range(100):
        p,q = 3*p+4*q,2*p+3*q
        assert p*p-2*q*q == 1 and (p+1)**2-2*q*q != 1
        h = 1/(p+q*sqrt(2))
        assert 5*h < prev < 6*h and .5 < (p+q)*h <= 1
        prev = h

    # Apply rational exponent arithmetic directly to the radial cutoff inequality.
    alpha,beta = Q(1,2),Q(1,2)
    assert alpha+beta==1
    gain=min(1-alpha,alpha,1-beta)
    assert gain == Q(1,2)
    assert 3-gain == Q(5,2) and (3-gain)*Q(6,5)==Q(3)
    assert Q(5,2)*Q(5,6)>2
    assert 2*alpha+beta+(1+3-gain)/2 == Q(13,4)>3
    assert min(1-Q(2,3),Q(2,3),1-Q(1,3))<gain
    for radius in map(Q,[2,3,4]):
        for mass in map(Q,[1,3]):
            ell = mass*radius + Q(1,8)
            left = ell/(2*radius**2)-mass/radius+mass**2/(2*ell)
            assert left == (ell-mass*radius)**2/(2*ell*radius**2)
            assert left != (ell-mass*radius)**2/(ell*radius**2)
    print("PASS Maxwell sign, 100 Pell lags, radial powers and negative controls")

if __name__=='__main__':
    check()

def check_lift():
    for L in (2,4,8,64):
        assert 3*L**6 < L**10
        assert 3*L**30 < L**54
        assert 3*L**10 > L**10  # order six cannot justify the same recurrence
    for n in [Q(25001,10000),Q(7,2),Q(49999,10000)]:
        assert Q(7,2)*n>Q(5,2)*(n+1)
        assert n/2>1
    assert Q(7,2)*Q(5,2)==Q(5,2)*(Q(5,2)+1)
    print("PASS annular lift scale inequalities and surface index threshold")

if __name__=='__main__':
    check_lift()

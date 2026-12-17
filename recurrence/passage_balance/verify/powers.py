"""Exact rational exponents, plus a numerical sum over independent shell choices."""
from fractions import Fraction as F
import numpy as np

e=F(1,10000)
s=F(1,200)
rho=1-e
small=1+e/8
lag=1-e/4
P=F(-5,8)
# Form costs from their factors, using d exponents, N=d^-2.
area=F(-2)*F(3,5)+2*F(4,5)
top=2-rho-2-P-e+(P+rho)/2+(area-2*e)/2
bad_fraction=2+4*P-2*rho-1-s-2*e+4
child=-e-(P+rho)/2+bad_fraction/2
count=min(top,child,2*s,bad_fraction-4*P-rho,2*rho+P)
assert count>F(1,125)
losses={
 'fast after small cutoff':F(1,125)+rho-small,
 'inner cost':-2+2*small,
 'average':-1-(small+lag)/2+2,
 'outer high pass':-2+8*lag-6*rho,
 'ballistic work':-2+4*rho,
 'log current':-2+3*lag-rho,
 'exterior':-2+F(3,4)*3-rho/4,
 'grid ends':-2+F(1,4)+2*rho}
print('top',top,'child',child,'least count power',count)
for name,x in losses.items():
    assert x>0
    print(name,x)
assert -2+2*lag<0  # second-order instead of third-order comparison
# Displacement, shell weighting and response on growing windows.
for gamma in [F(1,4),F(2,5),F(1,2),F(51,100)]:
    raw=F(1,2)-2*gamma
    unweighted=raw+F(1,2)
    direct=F(3,2)-gamma
    angular=F(3,2)-F(3,2)*gamma+(1-gamma)/2
    bulk=min(1,angular,direct)-2*gamma
    print("time exponent",gamma,"old",raw,"new",unweighted,"weighted",direct,angular,"response",bulk)
    assert (min(unweighted,bulk)>=0)==(gamma<=F(1,2))
assert F(4)-2*6<0 # logarithmic slack at endpoint, squared response
# Sum optimized shell costs, maximizing in h removed by numerical minimization.
def score(p, power):
    R=2.**(-np.arange(100))
    h=2.**(-np.arange(3,201,dtype=float))[:,None]
    u=2.**(-power)
    sm=u*R**(-.5-1/p)*h**(-.5)
    err=R**2*h**1.5
    return np.minimum(R**2,np.min(sm+err,axis=0)).sum()
for p in (1,2,3,4,5.5,6,8):
    exponent=2/(2.5+1/p)
    values=[score(p,power)*2**(power*exponent) for power in (48,96,144,192)]
    print("p %4.1f  shell ratios"%p,*(round(x,4) for x in values))
    if p<6: assert values[-1]/values[0]<3.7
    if p==6: assert values[-1]/values[0]>3.7
    # Compare slopes on equally spaced log intervals. At p=6 the growth is linear.
    acceleration=(values[-1]-values[-2])/(values[1]-values[0])
    if p<6: assert acceleration<1
    if p==6: assert abs(acceleration-1)<.02
    if p>6: assert acceleration>1.8
for q in range(7):
    for offset in [-.1,.01]:
        B=2+q/2+offset
        p=5.999
        assert (2*((p-2)*B-2*q)>p*(2.5+1/p))==(offset>0)
print('PASS powers, shell optimization, horizon and endpoint controls')

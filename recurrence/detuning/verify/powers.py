"""Exact powers of b for the chart, frequency multiplier and work estimates."""
import sympy as s
k=s.symbols('k')
a=k+3
T=-a
lam=1-T
mu=lam/4
eta=2*mu
H=T/2-mu
sig=H-T
rows={}
def check(name,power,target,strict=False):
    diff=s.expand(power-target)
    assert s.diff(diff,k,2)==0
    ends=[diff.subs(k,u) for u in [1,s.Rational(7,2)]]
    assert min(ends)>=0 and (not strict or max(ends)>0)
    rows[name]=diff
    print(f'{name:27s} margin {str(diff):13s} ends {ends[0]} {ends[1]}')
check('strict support',lam+H,s.Rational(3,2),True)
density2=lam+(k+s.Rational(1,2))/2
densityinf=s.Rational(3,2)+k+s.Rational(1,2)
check('near field maximum',(2*density2+densityinf)/3-lam,-s.Rational(1,6))
check('near layer L2',1+density2-s.Rational(1,4)-lam,mu)
check('frame drift',sig,s.Rational(3,4))
check('J derivative',sig-s.Rational(1,4),s.Rational(1,2))
check('displacement residual',sig+s.Rational(1,2),mu)
check('Fourier cutoff endpoint',-H-eta/2,mu,True)
check('regular source log',-T,sig+2*mu,True)
check('residual source',sig-T-eta/2,sig+2*mu)
check('E divergence',1-T-3*eta/2,mu)
check('angular derivative',-s.Rational(1,4)-T-eta,mu)
check('work absorption',H+sig+2*mu,0)
check('angle replacement',sig+mu,2*sig,True)
check('bridge',2*lam,lam+2*sig,True)
assert rows['work absorption']==0 and rows['E divergence']==0
assert s.expand(T+2*mu).subs(k,1)<0 and s.expand(T+2*mu).subs(k,s.Rational(7,2))<0
for delta in [s.Rational(1,10),-s.Rational(1,10)]:
    # Perturb the exponent of the frequency window, retaining the worse cost.
    gain=min(delta/2,-3*delta/2)
    assert s.expand(H+sig+2*(mu+gain))<0
    print('changed window',delta,'work cost power',2*gain)
assert s.expand(H+sig+2*mu-s.Rational(1,20))<0
print('PASS affine estimates across 1 < k < 7/2, excessive time and mistuned window fail')

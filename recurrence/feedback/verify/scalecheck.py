"""Exact exponent comparisons on both closed k intervals. Endpoint tests use affine dependence."""
import sympy as sp
a=sp.symbols("a")
for lo,hi,v in [(4,6,2*(a-1)/5),(6,sp.Rational(13,2),1+(a-2)/4)]:
    T=-a
    z=(a-1)/5 if lo==4 else (a-2)/4
    m=1+z+a
    h=(a-z)/2
    k=a-3
    pairs={
        'strict impulse':(T+m,sp.Rational(3,2)),
        'near square':(v+sp.Rational(3,2)+k/2,h+v),
        'near time':(2*v/3+(k-2)/3+1,v),
        'near sup':(2*v/3+(k-2)/3+sp.Rational(1,2),0),
        'surface cap':(sp.Rational(3,2)+k/2+sp.Rational(3,4),v),
        'free total':(k+sp.Rational(5,2),v),
        'profile':(z+v-h,0),
        'corrector source':(-T,h+v),
        'division E':(m+v,4*h),
        'derivative theta':(-T,2*h),
        'input':(z+1-T,3*h),
        'regular log':(-T,2*h),
        'nonzero work':(T+z+2*h,0),
        'current remainder':(2*z,v),
        'cap first response':(z+1,v),
        'bridge':(T+4*m,2*(m+v)),
        'field resolution':(v,z)}
    for key,(left,right) in pairs.items():
        margin=sp.expand(left-right)
        assert sp.diff(margin,a,2)==0
        ends=[margin.subs(a,i) for i in (lo,hi)]
        assert min(ends)>=0,(key,margin)
        if key.startswith(('strict','near time','regular','surface','field','bridge')):
            assert min(ends)>0
        if key in ('division E','nonzero work'):
            assert margin==0
    # At the chosen mass, narrower worsens the energy divisor and wider worsens the work.
    for shift in (sp.Rational(1,100),-sp.Rational(1,100)):
        assert min(sp.expand(m+v-4*(h+shift)),sp.expand(T+z+2*(h+shift)))<0
    assert max(sp.expand(z-T-3*h).subs(a,t) for t in (lo,hi))<0 # old input differentiation fails
    assert sp.expand(T+z+2*h-z/10).subs(a,lo)<0
    assert sp.expand(z-v).subs(a,lo)<0 # a neglected mean of size z breaks closure
    print('alpha interval',lo,hi,'checks',len(pairs),'E margin',sp.expand(m+v-4*h),'work',sp.expand(T+z+2*h))
print('PASS old coordinates fail, exact affine inequalities, mistuned width, larger mass and uncorrected current fail')

"""Check the unwrapped branch in the lower Abel integral, including derivative.
The quadrature follows a lifted arc. The reference uses convergent powers.
"""
from mpmath import mp as m
m.dps=79
t=4+m.sqrt(2)/3
def symbol(t):return m.sqrt(m.pi)*m.gamma(-t-m.mpf('.5'))/m.gamma(-t)
def integral(z,t):
    # x=exp(-z*(1-u^2)), w=exp(-z), lift the factor sqrt(x-w)
    # as exp(-z*(1-u^2)/2)*sqrt(1-exp(-z*u^2)).
    def integrand(u):
        if not u:return 2*m.sqrt(z)*m.exp(-(t+.5)*z)
        return 2*z*u*m.exp(-(t+.5)*z*(1-u*u))/m.sqrt(-m.expm1(-z*u*u))
    return m.quad(integrand,[0,.4,.8,1])
for re,im in [(4,0),(6,4),(11,-6),(16,9),(25,14)]:
    z=m.mpc(re,im)
    w=m.exp(-z)
    a=t+m.mpf('.5')
    co=[m.binomial(2*i,i)/(4**i*(a-i)) for i in range(90)]
    frac=m.exp(-a*z)
    reg=sum(v*w**i for i,v in enumerate(co))
    der=sum(i*v*w**(i-1) for i,v in enumerate(co) if i)
    ab=integral(z,t)
    # Endpoint-fixed formula from a separate lower-exponent integral.
    deriv=t*integral(z,t-1)-1/m.sqrt(1-w)
    relative=abs((ab-reg)/frac-symbol(t))
    err=abs((deriv-der)*w/(a*frac)-symbol(t))
    wrong=abs((ab-reg)/w**a-symbol(t))
    assert max(relative,err)<m.mpf('1e-21')
    if abs(im)>m.pi: assert wrong>1
    print('depth',re,'angle',im,'scaled error below 1e-21; principal reset error',m.nstr(wrong,7) if abs(im)>m.pi else 'same sheet')
print('PASS lifted Abel integral, endpoint derivative and principal-branch control.')

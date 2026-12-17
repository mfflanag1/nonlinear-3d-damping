"""Outward rounded coefficient tables. Run under reproduce.sh (python-flint)."""
from flint import arb as B, ctx
import sys
ctx.prec = int(sys.argv[3]) if len(sys.argv)>3 else 144
Q = 10**10
H = 2000
N = 192
J = 50000
h = B(1)/H
assert sys.argv[2] in ('edge','interior')
extra = B('0.01') if sys.argv[2]=='interior' else B(0)
n = B('2.5') + extra
print('k in',1+extra,'+[0, 1e-10]')
def endpoints(b):
    return (int((Q*b).lower().floor().unique_fmpz()),int((Q*b).upper().ceil().unique_fmpz()))
def ball(x):
    return B(0, x.upper())
def table():
    # z=theta(sqrt(y)), m=integral sqrt(y)*z_+^n dy.
    z,m=B(1),B(0)
    # Exponent range n <= actual index <= n + 10^-10.
    # Bound its change in the density only, then Taylor expand z_+^n.
    for i in range(30*H+1):
        a=h*i
        b=a+h
        sa=a.sqrt()
        sb=b.sqrt()
        d=-m/(4*a*sa) if i else -B(1)/6
        yield 2*a*z,2*(z+a*d),(-a/5).exp()
        error=ball(B(1)/Q)
        # Positive powers involving the cutoff, monotone endpoint evaluation.
        def power(v,p):
            return (max(B(0),v.lower())**p).union(max(B(0),v.upper())**p)
        f=power(z,n)
        df=n*power(z,n-1)*d
        dd=-(f+error+6*d)/(4*a) if i else n/60+error
        # |z'|,|z''|,|z'''| <= 1, including in the extended vacuum.
        t=z+ball(h/6)
        ddf=n*(n-1)*power(t,n-2)*(d+ball(h))**2+n*power(t,n-1)*(dd+ball(h))
        # For j=0,1,2 the integral from a to b of sqrt(y)*(y-a)^j.
        p0=2*(b*sb-a*sa)/3
        p1=2*(b*b*sb-a*a*sa)/5-a*p0
        p2=2*(b**3*sb-a**3*sa)/7-2*a*p1-a*a*p0
        coeff=(f+error,df,ddf/2)
        dm=sum(p*c for p,c in zip((p0,p1,p2),coeff))
        dz=sum((h**(j+1)/(j+1)-p/sb)*c for j,(p,c) in enumerate(zip((p0,p1,p2),coeff)))
        z-=((m*(1/sa-1/sb) if i else 0)+dz)/2
        m+=dm
with open(sys.argv[1],'w') as out:
    print(Q,H,N,J,file=out)
    for i,triple in enumerate(table()):
        if i in [0,H,9*H,28*H,29*H,30*H]:
            print('y',i//H,'A, derivative, trial in units 1e-10',*[endpoints(t) for t in triple])
        print(*(j for v in triple for j in endpoints(v)),file=out)
    for i in range(N+1):
        print(endpoints((1-(B.pi()*i/N).cos())/2)[0] if 0<i<N else Q*int(i==N),file=out)
    for i in range(J//2+1):
        print(endpoints((B.pi()*i/J).sin())[0],file=out)
    norm=B(4)/25*3*B.pi().sqrt()/8/(B('0.4')**B('2.5'))
    weight=B('0.99999')*(1+extra)*15/(16*B(2).sqrt())
    print('norm upper, weight lower, pi', endpoints(norm), endpoints(weight), endpoints(B.pi()))
    print(endpoints(norm)[1],endpoints(weight)[0],*endpoints(B.pi()),file=out)
    for i in range(28):
        print(endpoints(weight*B(2)**(-i*extra))[0],file=out)

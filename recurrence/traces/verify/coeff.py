"""Radial coefficient test. Evaluate transport directly in velocity polynomials.
The gravitational term at step 2 comes from a volume integral of D(wb).
Higher force insertions cannot reach degree m-1 after step m >= 3.
"""
from stars import Star,np,roots_legendre
from scipy.special import roots_jacobi
from math import factorial
from numpy.polynomial.chebyshev import chebfit,chebder,chebval
# Integrate P D(w b) in position and velocity, including tangential transport.
def trial(k,r0):
    S=Star(k)
    x,u=roots_legendre(42)
    y,v=roots_jacobi(20,k-1.,.5)
    v/=v.sum()
    b=lambda r:r+.21*r**3+.047*r**5
    d=lambda r:1+.63*r**2+.235*r**4
    dd=lambda r:1.26*r+.94*r**3
    ddd=lambda r:1.26+2.82*r*r
    p=lambda r:-S.sol(r)[1]
    def response(r):
        z=r*(1+x)/2
        Y=S.sol(z)[0]
        P=(k+1.5)*Y**(k+.5)
        vel2=Y[:,None]*(1+y)
        D=(vel2/3*(d(z)+2*b(z)/z)[:,None]-(p(z)*b(z))[:,None])@v
        return u@(z*z*D*P)*(.5/r)
    width=.44
    # Polynomial reconstruction on a radial interval, degrees in w kept exactly.
    nodes=np.cos(np.pi*(np.arange(31)+.5)/31)
    r=r0+width*nodes
    def dr(z):
        return chebval(nodes,chebder(chebfit(nodes,z,16)))/width
    a=np.zeros((10,len(nodes)))
    a[1]=b(r)
    g=np.array([response(q) for q in r])
    gs=p(r)
    co=[]
    for m in range(1,9):
        c=np.zeros_like(a)
        for i in range(m+1):
            c[i+1]+=dr(a[i])
            if i:c[i-1]-=i*gs*a[i]
        if m==2:
            raw=c[1,15]
            c[1]+=g
        a=c
        if m>=2:co.append(a[m-1,15])
    h=.052
    z=r0+h
    q=(1+x)*h/2
    local=p(z)*(2*b(z)/z-3*d(z))
    integral=u@(p(z-q)*(3*dd(z)+q*ddd(z)))*h/2
    misplaced=u@(p(z-q)*(3*dd(r0+q)+q*ddd(r0+q)))*h/2
    Taylor=sum(t*h**i/factorial(i) for i,t in enumerate(co))
    err=abs(Taylor-(local-integral))
    bad=abs(Taylor-(local+integral))
    first=p(r0)*(2*b(r0)/r0-3*d(r0))
    print('k %.2f radius %.2f field coefficient %.3g dropped %.4g series %.3g reversed %.4g misplaced %.4g'%(
        k,r0,abs(co[0]-first),abs(raw-first),err,bad,abs(Taylor-(local-misplaced))))
    assert abs(co[0]-first)<1.e-9 and abs(raw-first)>1.e-3
    assert err<3.e-8 and bad>.01 and abs(Taylor-(local-misplaced))>.0001
for k in [1.15,1.5,2.,2.5,3.3]:
    for r in [.8,1.4]:trial(k,r)
print('PASS velocity polynomial and independent gravity integral, free, sign and misplaced argument controls fail')

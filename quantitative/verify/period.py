"""High precision physical Lane-Emden chord. Fourier clock versus nodal resolution.
This tests a small observation, not the dimension of the annihilator.
"""
from mpmath import mp as m
m.dps=112
alpha=4+m.sqrt(2)/3
N=alpha-1
a=m.mpf('0.053')
b=m.mpf('0.431')
def coeffs(K):
    # y(s) times 2s gives P(s). f=y^N.
    y=[m.one]
    f=[m.one]
    for k in range(1,K+1):
        y.append(-3*f[k-1]/(2*k*(2*k+1)))
        f.append(sum(((N+1)*l-k)*y[l]*f[k-l] for l in range(1,k+1))/k)
    return [m.zero]+[2*v for v in y]
def solve(K,n):
    p=coeffs(K)
    def value(s):return m.polyval(p[::-1],s)
    derivative=[k*p[k] for k in range(1,len(p))][::-1]
    e=(value(b)-value(a))/(2*(b-a))
    j2=value(a)-2*e*a
    assert min(e,j2)>0
    cs=[m.cos(m.pi*i/(2*n)) for i in range(4*n)]
    ss=[m.sin(m.pi*i/(2*n)) for i in range(4*n)]
    odd=list(range(1,2*n,2))
    s=[(a+b-(b-a)*cs[i])/2 for i in odd]
    Q=[(value(x)-2*e*x-j2)/((x-a)*(b-x)) for x in s]
    w=[1/m.sqrt(x) for x in Q]
    T=m.pi*sum(w)/n
    # Trigonometric interpolation of dt/dtheta in the arcsine coordinate.
    amps=[m.zero]+[sum(w[j]*cs[(i*l)%(4*n)] for j,i in enumerate(odd))/(n*l) for l in range(1,n)]
    t=[T*i/(4*n)+sum(amps[l]*ss[(i*l)%(4*n)] for l in range(1,n)) for i in odd]
    dp=[m.polyval(derivative,x) for x in s]
    rows={}
    for h in [2,4,8,12,16,20,24]:
        sig=2*m.pi*h/T
        g=[m.pi/n*v*m.cos(sig*u) for v,u in zip(w,t)]
        row=lambda a:m.fdot(g,a)
        target=row(s)
        good=row(dp)+sig**2/2*target
        bad=row(dp)-sig**2/2*target
        assert max(abs(good),abs(sum(g)))<m.mpf('1e-87')
        assert abs(bad)>abs(target)
        rows[h]=(sig,target,bad)
    return rows
x=solve(190,180)
y=solve(224,216)
for h in x:
    sig,v,bad=y[h]
    assert abs(x[h][1]-v)<abs(v)*m.mpf("1e-24")
    print("p",h,"sigma",m.nstr(sig,10),"s-test",m.nstr(v,13),"wrong sign",m.nstr(bad,9))
assert abs(y[24][1])<m.mpf('1e-25')
print("PASS nonzero small observations at two resolutions and both period identities.")

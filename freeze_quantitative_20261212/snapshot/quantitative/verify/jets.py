"""Check extraction with a finite remainder and propagation of a cut endpoint."""
from mpmath import mp as m
def recover(dps,depths):
    m.dps=dps
    a=4+m.sqrt(2)/3
    powers=sorted([m.mpf(i) for i in range(10)]+
                  [k*a+m.mpf(q)/2 for k in (1,2) for q in range(13) if k*a+m.mpf(q)/2<10])
    n=len(powers)
    co=m.matrix([(-1)**i*m.sqrt(i+1) for i in range(n)])
    V=m.matrix([[m.exp(-j*p) for p in powers] for j in range(n)])
    errs=[]
    for depth in depths:
        def field(j):
            z=-depth-j
            return sum(co[i]*m.exp(p*z) for i,p in enumerate(powers))+m.exp(m.mpf('10.35')*z)
        vals=m.matrix([field(j) for j in range(n)])
        x=m.lu_solve(V,vals)
        err=max(abs(x[i]*m.exp(powers[i]*depth)-co[i]) for i in range(n))
        errs.append(err)
        print('size',n,'log depth',depth,'maximum jet error',m.nstr(err,7))
    return errs
control=recover(280,[110])[0]
assert control>m.mpf('1e100')
print('negative control at 280 decimal digits loses the last powers')
errs=recover(880,[45,80,110])
assert errs[2]<errs[0]*m.mpf('1e-7') and errs[2]<m.mpf('1e-16')
# For unit kernel compare the moving-cut formula with differentiation
# of the closed beta integral. A wrong sign must give the opposite value.
m.dps=50
for scale in ('0.3','1e-9','1e-18'):
    r=m.mpf(scale);x=r*m.mpf('.92')
    G=lambda t:2*m.acos(m.sqrt((r-x)/(t-x)))
    for factor in ('1.0001','1.1','1.9'):
        t=r*m.mpf(factor)
        val=m.sqrt(r-x)/((t-x)*m.sqrt(t-r))
        assert abs(m.diff(G,t)/val-1)<m.mpf('1e-32')
    upper=r*10
    assert 0<G(upper)<m.pi
print("PASS truncated Vandermonde recovery and moving cut in the second Abel integral.")

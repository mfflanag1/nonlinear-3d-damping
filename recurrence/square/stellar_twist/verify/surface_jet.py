"""Fractional edge term by direct series reversion in the radial variable."""
from mpmath import mp
from stellar import Star
mp.dps=80

def jet(star,depth,keep=True):
    n=mp.mpf(star.n)
    H=int(mp.ceil(n+mp.mpf('1.5')))
    r=star.R*(1-depth)
    y,M=map(mp.mpf,star.profile(r))
    s=mp.mpf(r)**2
    Y=[y,-M/(2*mp.mpf(r)**3)]
    # Jets about an actual interior point from 4sY''+6Y'+Y^n=0.
    power=[y**n]
    for h in range(H):
        if h:
            power.append(sum(((n+1)*i-h)*Y[i]*power[h-i]
                             for i in range(1,h+1))/(h*y))
        Y.append(-((4*h+6)*(h+1)*Y[h+1]+int(keep)*power[h])/(4*s*(h+1)*(h+2)))
    F=[2*(s*Y[i]+(Y[i-1] if i else 0)) for i in range(H+2)]
    W=[mp.mpf(0),1/F[1]]
    for i in range(2,H+2):
        W.append(mp.mpf(0))
        P=W[:]
        err=mp.mpf(0)
        for j in range(2,i+1):
            P=[sum(P[t]*W[d-t] for t in range(d+1)) for d in range(i+1)]
            err+=F[j]*P[i]
        W[i]=-err/F[1]
    R=mp.mpf(star.R)
    g=mp.mpf(star.profile(star.R)[1])/R
    slope=-1/g
    pred=slope**3/(2*(2*R**2)**n)*mp.fprod(n-i for i in range(H-1))*F[0]**(n+1-H)
    return float(mp.factorial(H+1)*W[H+1]/pred)

for k in (1.15,1.75,2.,2.25,2.75,3.,3.25):
    star=Star(k)
    # The analytic jet can be comparable to the singular term at
    # accessible depths. Subtract the vacuum jet at the same point.
    a,b,c=[jet(star,x)-jet(star,x,False) for x in (1e-5,1e-8,1e-11)]
    control=jet(star,1e-11,False)
    print('k %.2f ratios after subtraction %.9g %.9g %.9g vacuum/pred %.5g'%(k,a,b,c,control))
    assert abs(c-1)<.0001 and abs(c-1)<abs(a-1)
    if k==3.:
        assert abs(control)>.5
print('PASS noninteger outer inverse jets including both logarithmic cases')

"""Finite differences in frequency and direct testing of the sine identity."""
from model import np,td,coeff,inner,brentq
from projection import arc
b=4.5
for p,h in ((6,5),(8,7)):
    a0=inner(b,p/h)
    assert coeff(a0,b)[0]>0
    for m in (h,2*h):
        n=-p*m//(2*h)
        j0=coeff(a0,b)[1]
        v0,z0=arc(a0,b,n,m,0.)
        assert abs(z0)<5.e-9 and abs(v0)>1.e-9
        target=2*v0/(m*j0)
        diff=[]
        for sig in (.004,.0008,.00016):
            data=[]
            for sign in (-1,1):
                def eq(a):
                    T,D=td(a,b)
                    return sign*(2*np.pi*n+m*D)-sig*T
                a=brentq(eq,.7*a0,1.3*a0,xtol=2.e-13)
                j=coeff(a,b)[1]
                v,z=arc(a,b,n*sign,m*sign,sig)
                assert abs(sign*m*j*z-sig*v)<3.e-8
                data.append(z)
            diff.append((data[1]-data[0])/sig)
        print('m %2d predicted %+.9e centered %+.9e'%(m,target,diff[-1]))
        assert abs(diff[-1]-target)<max(5.e-6,abs(target)*.0001)
print('PASS zero-frequency test, opposite slopes and first-order column.')

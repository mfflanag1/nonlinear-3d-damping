"""Trace low-frequency resonances of both parities from occupied chords."""
from model import np,S,td,inner,brentq,coeff
btop=.9999*S
a0=inner(btop,26/25)
T,D=td(a0,btop)
sig=2*np.pi/(25*T)
assert coeff(a0,btop)[0]<0
print("top %.9f %.9f sigma %.10f"%(a0,btop,sig))
for m in (52,-48,77,-73):
    n=(1-13*m)//25
    assert 25*n+13*m==1
    vals=[]
    jac=[]
    for b in np.geomspace(.6,btop,12):
        def residual(a):
            t,d=td(a,b)
            return d-sig/m*t+2*np.pi*n/m
        a=brentq(residual,.0004,.19,xtol=5.e-11)
        h=a*.0002
        ratio=(residual(a+h)-residual(a-h))/(2*h)
        vals.append((a,coeff(a,b)[0]))
        assert .0005<a<.18 and ratio>0 and abs(residual(a))<2.e-9
        k=.00003*b
        da=(np.array(td(a+h,b))-td(a-h,b))/(2*h)
        db=(np.array(td(a,b+k))-td(a,b-k))/(2*k)
        jac.append(db[0]*da[1]-db[1]*da[0])
    assert min(jac)>0 and vals[0][1]>0 and vals[-1][1]<0
    assert abs(vals[-1][0]-a0)<4.e-10
    print("n %+4d m %+4d start a %.8f e %.8f end e %.8f smallest det %.6f"%
          (n,m,*vals[0],vals[-1][1],min(jac)))
print("PASS physical starts and joint resonance outside the occupied region.")

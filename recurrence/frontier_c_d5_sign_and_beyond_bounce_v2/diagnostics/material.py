"""Exact checks of the integrated material segment and the complex work sign."""
from fractions import Fraction as F
from math import comb


def plus(*rows):
    out=[F(0)]*max(map(len,rows))
    for row in rows:
        for j,v in enumerate(row):
            out[j]+=v
    return out


def times(*rows):
    out=[F(1)]
    for row in rows:
        tmp=[F(0)]*(len(out)+len(row)-1)
        for i,u in enumerate(out):
            for j,v in enumerate(row):
                tmp[i+j]+=u*v
        out=tmp
    return out


def power(p,n):
    return times(*([p]*n))


def segment(y,j,drop=False):
    # Integral of h^j from initial detuning to y, as a polynomial in v.
    return times([F(1,j+1)],plus(power(y,j+1),[0 if drop else -y[0]**(j+1)]))


def integral(p):
    return sum(x/F(j+1) for j,x in enumerate(p))


def material(y,m,n,defect=None):
    # Test polynomials h^n (psi+h(1-v))^m replace the Fourier-Gaussian test.
    # The area preserving change of variables is not used in this pathwise test.
    psi=[F(2,7)]+[x/F(i+1) for i,x in enumerate(y)]
    ydot=[i*x for i,x in enumerate(y) if i]
    delayed=plus(psi,times(y,[1,-1]))
    flux=integral(times(ydot,power(y,n),power(delayed,m)))
    variation=F(0)
    for j in range(m):
        yh=times(y,segment(y,n+j,defect=="omit-initial"))
        if defect!="omit-h":
            yh=plus(yh,times([-1],segment(y,n+j+1,defect=="omit-initial")))
        coeff=m*comb(m-1,j)
        variation+=coeff*integral(times(power(psi,m-1-j),power([1,-1],j),yh))
    endpoint=sum(psi)**m*(sum(y)**(n+1)-y[0]**(n+1))/F(n+1)
    if defect=="reverse":
        variation=-variation
    if defect=="drop-flux":
        flux=F(0)
    if endpoint!=flux+variation:
        raise ArithmeticError("material primitive")


def work(p,c,b,x,y,defect=None):
    # One real principal-value channel, T=1, z=M/pi=x+iy.
    den=p*p+1
    rr,ri=(c+p*b)*p/den,(c+p*b)/den
    sign=-1 if defect=="incoming" else 1
    qr=rr-(p*x-sign*y)/den
    qi=ri-(p*y+sign*x)/den
    raw=qr**2+qi**2-(y*qr-x*qi)
    if defect=="conjugate":
        ri=-ri
    if defect=="omit-phase":
        ri=F(0)
    reduced=rr**2+ri**2-(y*rr+x*ri)
    if raw!=reduced:
        raise ArithmeticError("work pairing")


def check(defect=None):
    cases=0
    for y in [[F(2),F(3),F(-7)],[F(-3),F(2),F(5),F(-1)]]:
        for m in range(1,5):
            for n in range(4):
                material(y,m,n,defect)
                cases+=1
    for p in (F(-2),F(3,5),F(5)):
        for x,y in [(F(-1),F(3,2)),(F(1,5),F(-7,3))]:
            work(p,F(4),F(1,2),x,y,defect)
            cases+=1
    return cases


if __name__=="__main__":
    print("Exact material and work checks",check())
    for defect in ("omit-initial","omit-h","reverse","drop-flux","incoming","conjugate","omit-phase"):
        try:
            check(defect)
        except ArithmeticError as fail:
            print("Rejected",defect,"in",str(fail))
        else:
            raise SystemExit("Uncaught mutation "+defect)
    print("PASS characteristic primitive and work sign, seven rejected changes")

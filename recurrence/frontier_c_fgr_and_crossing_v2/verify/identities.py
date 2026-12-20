"""Exact fixtures for normalization, smoothing, path replacement and virial tails.
All are transcription or falsification tests. No numerical proof inputs.
"""
from fractions import Fraction as F
from math import comb, factorial

def check(ok, name):
    if not ok:
        raise AssertionError(name)

def lift():
    # K=1, g(u)=u^n. Integrate the even monomial against a semicircle.
    # Remove pi, integrate by parts using the even arcsine moments.
    for n in range(6):
        cn=F(comb(2*n,n),4**n)
        cn1=F(comb(2*n+2,n+1),4**(n+1))
        beta=F(factorial(2*n),2*4**n*factorial(n)*factorial(n+1))
        check(cn-cn1==beta,"Abel moment")
        for ell in (F(1,3),F(2,3)):
            z=ell**2
            b=ell**(2*n+1)*(cn-cn1)
            check(beta*z**(n+1)==ell*b and ell*b!=b,"missing half-width")
    # Circle Hessian relations. Imaginary terms eliminated with lambda=2 omega.
    for omega,h1,h2,third in [(F(2),3,1,-2),(F(3,7),2,-1,5)]:
        lam=2*omega
        d=-h1/(lam**2-omega**2)
        rp=(h2+third*d)/(omega**2-4*lam**2)
        ip=2*rp/omega
        expected=h2*d+third*d*d/2
        check((h2*d+h1*(rp+lam*ip))/2==expected,"circular Taylor signs")
        check((h2*d+h1*(rp-lam*ip))/2!=expected,"reversed Fourier sign")
    print("Abel moments and circular limit passed. Missing width and wrong phase rejected.")

def window():
    # Compact C2 model partition. The proof uses a C-infinity bump.
    def chi(t):
        t=abs(t)
        return 1-10*t**3+15*t**4-6*t**5 if t<1 else F(0)
    for j in range(-47,48):
        x=F(j,17)
        check(sum(chi(x-i) for i in range(-4,5))==1,"window partition")
    def fejer(n,N):
        return max(F(0),1-F(abs(n),N))
    for N in (3,11,19):
        for n in range(-3*N,3*N+1):
            coeff=2*fejer(n,2*N)-fejer(n,N)
            check(coeff==min(F(1),max(F(0),2-F(abs(n),N))),"filter")
        check(fejer(N,2*N)!=1,"uncompensated taper")
    # A finite geometric sum with a derivative in the return time.
    for q in (F(1,3),F(-5,7)):
        for j in (5,8):
            s=sum(i*q**i for i in range(j))
            check((1-q)**2*s==q-j*q**j+(j-1)*q**(j+1),"return derivative")
            check(s!=0,"lost period derivative")
    print("Window partition, flat filter and differentiated return sum passed. Two omissions rejected.")

def exponents():
    # Exponents in L, so delta=L^(-9/2), N~L, d=L^(-1).
    delta=F(-9,2)
    linear=F(-1,2)
    nonlinear=F(3,2)+F(2,3)*delta
    high=max(linear-1,nonlinear)
    path=delta+2
    errors=[linear,nonlinear+1,F(-1,2),F(1,4)+high/2,
            path+F(3,2),path/2+F(1,2)]
    check(max(errors)==F(-1,2),"filter and path costs")
    check(path/2+F(3,2)>0,"pointwise inner-turn loss")
    check((delta+1)/delta==F(7,9),"end windows")
    check((delta+max(errors))/delta==F(10,9),"signed rate")
    check((delta+max(errors))/(2*delta)==F(5,9),"height horizon")
    check(F(2,3)*delta+2>-2,"pointwise force replacement control")
    print("Work powers passed. Rejected two substitutes based only on pointwise estimates.")

def virial():
    # Triangular average equals a second difference for I(t)=t^m.
    for m in range(2,8):
        for t,h in [(F(1,3),F(1,4)),(F(2),F(5,2))]:
            s=F(0)
            for j in range(m-1):
                # Integral of triangle times s^j, split at h.
                mom=((2*h)**(j+2)-2*h**(j+2))/((j+1)*(j+2))
                s+=m*(m-1)*comb(m-2,j)*t**(m-2-j)*mom
            check(s==(t+2*h)**m-2*(t+h)**m+t**m,"triangle")
            check(s!=(t+h)**m-t**m,"first difference control")
    # Bounded scalar model I=cos(pi log_2 t). At t=4^j and h=t
    # this has second difference 3+cos(pi log_2 3), always at least 2.
    # Its second derivative tends to zero. This is no Vlasov orbit.
    for j in range(1,5):
        vals=[F((i+1)**2,1+(i+1)**2) for i in range(2**j+1)]
        lhs=vals[1]-vals[0]
        rhs=(vals[-1]-vals[0])/2**j-sum(
            (vals[2**(i+1)]-2*vals[2**i]+vals[0])/2**(i+1)
            for i in range(j))
        check(lhs==rhs and lhs!=2*(vals[-1]-vals[0])/2**j-rhs,"dyadic signs")
    print("Triangular virial integrals and dyadic signs passed. First differences rejected.")

if __name__=="__main__":
    lift()
    window()
    exponents()
    virial()

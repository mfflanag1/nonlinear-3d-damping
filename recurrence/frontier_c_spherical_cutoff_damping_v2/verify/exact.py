"""Deterministic diagnostics. Mathematical proofs have no runtime inputs."""
from fractions import Fraction as Q
checks = bad = 0

def check(ok, what):
    global checks
    if not ok:
        raise RuntimeError("failed: "+what)
    checks += 1

def reject(ok, what):
    global bad
    if ok:
        raise RuntimeError("negative control passed: "+what)
    bad += 1

def report(what):
    print(f"{what}  |  {checks} comparisons, {bad} rejected controls (cumulative)")

for i in range(1,45):
    a,b=Q(i,23),Q(i+3,15)
    def primitive(x):
        return x**3/3-2*x**5/5+x**7/7
    check(primitive(Q(1))*a**7 == Q(8,105)*a**7, "velocity integral")
    if a!=1:
        reject(primitive(Q(1))*a**7 == Q(8,105)*a**4,"omit velocity ball")
    pos=lambda x:max(Q(0),x)
    for x in [-a,Q(0),a]:
        for y in [b,-b,2*b,-2*b]:
            err=pos(x+y)**2-pos(x)**2-2*pos(x)*y
            check(0<=err<=y*y,"cutoff remainder")
    reject(pos(-a+2*a)**2==0,"fixed-support substitution")
report("B1  Positive-part remainder and velocity coefficient")
# Insert a time cut between every pair and expand into increments.
for n in range(2,30):
    x=[Q(j+1,j+3) for j in range(n)]
    y=[Q((j%3)+1,j+2) for j in range(n)]
    c=[Q(2*j+1,j+1) for j in range(n)]
    a=Q(7,8)
    lag=sum((t-s)*a**(t-s)*x[s]*y[t]*c[s] for t in range(n) for s in range(t))
    split=sum(sum(a**(j-s)*x[s]*c[s] for s in range(j+1))*
              sum(a**(t-j)*y[t] for t in range(j+1,n)) for j in range(n))
    check(lag==split,"intermediate-time cut")
    if n>2:
        reject(lag==sum(t*a**(t-s)*x[s]*y[t]*c[s] for t in range(n) for s in range(t)), "replace lag by output time")
    inc=[c[0]]+[c[j]-c[j-1] for j in range(1,n)]
    check(lag==sum(inc[u]*sum((t-s)*a**(t-s)*x[s]*y[t] for t in range(n) for s in range(u,t)) for u in range(n)), "BV increments")
report("B2  Retardation and varying coefficients")
# Exact local product rule with independent jets in radial variables.
for i in range(3,57):
    p,chi,C,G,P,B0,B,B0r,w,t0,dg,dw=[Q(i+j,i+2*j+1) for j in range(12)]
    A=P+B0r+B
    qdot=-p*w*(B+B0r)+A*(G-chi*w*C)
    zdot=qdot+(p+chi*C)*(t0+w*B0r)+B0*(-chi*dg-A*dw)
    rem=A*G-chi*C*w*P+(p+chi*C)*t0-chi*B0*dg-A*B0*dw
    check(zdot==-(p+chi*C)*w*B+rem,"corrected transport")
    reject(zdot==-(p+chi*C)*w*B+rem+2*chi*B0*dg,"wrong C source")
    reject(zdot==-(p+chi*C)*w*B+rem+A*B0*dw,"omit material derivative")
    # Time unit force kernel. Row estimate for arbitrary varying radii.
    for j in range(1,18):
        r,s,h=Q(i,13),Q(5,j),Q(j,12)
        volume=min(r**3,s**3,(r*s/h)**3)
        bound=r*s/max(r,s,h)**3
        check(volume/(r*s)**2==bound,"two ball intersection")
        check(bound <= min(1/r,r/h**2),"Schur majorant")
        if max(r,s)<h:
            reject(min(r**3,s**3)/(r*s)**2<=bound,"no velocity transversality")
report("B3  Static cancellation and two ball observation")
# Exponents under scale T = delta^{-1} times logarithms.
loss=Q(1,16)+Q(1,16)
phase=4-Q(1,2)-Q(1,2)-loss
height=phase-1
feedback=Q(7,4)-Q(3,2)
force=(height+2*phase)/3
check(phase==Q(23,8) and height==Q(15,8)>Q(7,4),"unit interval height budget")
check(feedback==Q(1,4)>0,"output smoothing absorbs feedback")
reject(Q(7,4)-2>0,"use crude delay integral")
check(force==Q(61,24) and force-1-Q(3,2)==Q(1,24),"force margin")
reject(force-Q(1,16)-1>Q(3,2),"discard time weight margin")
check(Q(2,3)*2+Q(1,3)==Q(5,3),"force interpolation")
check(Q(2,5)*Q(5,2)+Q(3,5)*Q(2,5)==Q(31,25),"linear supremum")
for n in range(2,40):
    check(sum(Q(1,2**j) for j in range(n))==2-Q(1,2**(n-1)), "geometric square root scales")
    reject(sum(Q(1) for j in range(n))<2, "unweighted shells")
report("B4  Regularity and time powers")
# Independent comparisons of exponents in the long preparations.
for m in range(2,26):
    gamma=1-Q(1,2*m)
    lag=1-(m-1)*(1-gamma)/gamma
    ratio=m-(m-1)/gamma
    check(lag==ratio and lag>0,"polynomial precision margin")
    reject(1-(m-1)*(1-(1-Q(1,m)))/(1-Q(1,m))>0, "critical gamma gives slack")
    # Substitute the rational D=m as an independent scale for log(e+N).
    # Each differentiated uniform interval gives a signed pair of endpoints.
    jump=factorial=1
    for j in range(1,m+1):
        d=Q(1,17*j*m)
        jump*=2/(2*d)
        factorial*=j
    check(jump==(17*m)**m*factorial,"finite smoothing cost")
    reject(jump<=(17*m)**m,"omit factorial")
check(Q(1,4)==Q(2,1)/(2**3),"squared lag integral at unit weight")
reject(phase-1-Q(1,4)>Q(7,4),"overspend exponential recovery")
report("B5  Launch precision and smoothing")
# The time-independent terms admit simpler envelopes only on the given windows.
direct_floor=Q(5,3)
crossover=(direct_floor-1)/Q(31,25)
check(crossover==Q(50,93)<1, "direct crossover before the window ends")
check(direct_floor-1==Q(2,3), "direct endpoint power")
reject(direct_floor>=1+Q(31,25), "extend linear power through the direct window")
check(force-1==Q(37,24)>Q(3,2), "strict margin for logarithmic time")
reject(force-1-Q(37,24)>0, "logarithmic endpoint without slack")
reject(force-1-(Q(37,24)+Q(1,100))>0, "overspend the prepared margin")
report("B6  Error floors and finite windows")
print(f"PASS exact {checks} comparisons and {bad} rejected negative controls")

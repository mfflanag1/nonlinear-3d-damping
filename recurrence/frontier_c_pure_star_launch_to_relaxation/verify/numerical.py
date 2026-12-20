"""Independent finite observables. No stellar mode or orbital certificate is computed."""
from collections import Counter
from cmath import exp
from math import cos, sin, pi, sqrt, fsum, log

counts = Counter()


def pair(name, value, reference, wrong, tol):
    if not (abs(value-reference) <= tol and abs(value-wrong) >= 20*tol):
        raise ArithmeticError((name,value,reference,wrong,tol))
    counts[name] += 1


def simpson(fun,a,b,n=512):
    step=(b-a)/n
    return step/3*sum((1 if i in [0,n] else 2 if i%2==0 else 4)*fun(a+i*step)
                      for i in range(n+1))


def diff(fun,x):
    h=2.0**-14
    return (fun(x-2*h)-8*fun(x-h)+8*fun(x+h)-fun(x+2*h))/(12*h)


# Uniform harmonic oscillator in Cartesian coordinates, explicitly rotate an ellipse.
for omega in (0.72,1.11,1.63):
    a,c=0.12**2,0.31**2
    r2=lambda th,t: a*cos(th/2+omega*t)**2+c*sin(th/2+omega*t)**2
    for t in (0.17,0.38,0.55,1.23):
        field=simpson(lambda u:r2(u,t)*(1+0.5*sin(u)),0,2*pi)/(2*pi)
        constant=(a+c)/2
        pair("rotating tag",field,constant+(c-a)*sin(2*omega*t)/8,
             constant-(c-a)*sin(2*omega*t)/8,1.e-12)
    # Damped time integrals over one full period, as compared to Fourier fractions.
    for eta in (0.5,0.25,0.125,0.0625):
        pole=eta**2+2j*omega
        period=pi/omega
        val=simpson(lambda t:r2(0,t)*exp(-pole*t),0,period,2048)/(1-exp(-pole*period))
        pred=constant/pole+(a-c)/4*(1/(pole-2j*omega)+1/(pole+2j*omega))
        pair("one-period response",val,pred,constant/pole,2.e-9)
    for j in (0.03,0.09,0.2):
        # Integrate the original action after the turn substitution.
        radius,w=0.78,0.46
        def action(om):
            energy=0.5*(w*w+(j/radius)**2+(om*radius)**2)
            gap=sqrt(energy**2-j*j*om*om)
            left,right=(energy-gap)/om**2,(energy+gap)/om**2
            def integrand(y):
                s=left+(right-left)*sin(y)**2
                return sqrt(max(0.,2*energy-om*om*s-j*j/s))*(right-left)*sin(y)*cos(y)/sqrt(s)
            return simpson(integrand,0,pi/2,1536)/pi
        energy=0.5*(w*w+(j/radius)**2+(omega*radius)**2)
        pair("action quadrature",action(omega),(energy/omega-j)/2,energy/(2*omega),2.e-10)
        pair("action derivative",diff(action,omega),(radius**2-energy/omega**2)/2,
             (radius**2+energy/omega**2)/2,1.e-8)

# Numerically invert the half integral against monomials, endpoints regularized.
for n in range(1,8):
    for s in (0.52,0.8,1.17):
        # R=s^(n+1/2), integrate its derivative against the inverse kernel.
        g=lambda x: (n+0.5)*2*x**n/pi*simpson(lambda y:cos(y)**(2*n),0,pi/2,64)
        val=simpson(lambda y:2*sqrt(s)*sin(y)*g(s*sin(y)**2),0,pi/2,256)
        pair("Abel inversion",val,s**(n+0.5),s**(n+0.5)/pi,2.e-9)

# A signed angular compensator removes the first far-field density term.
for eta in (0.03125,0.015625,0.0078125,0.00390625):
    for r in (0.35,0.63,1.0):
        def moment(offset):
            return simpson(lambda u:eta**4/r**2/sqrt(2-eta**2*(u+offset)/r**2),0,1)
        reduced=(moment(0)-moment(3))*r**4/eta**6
        pair("compensated exterior",reduced,-3/(2*2**1.5),moment(0)*r**4/eta**6,0.015)

# A 1D anharmonic well with Omega(E)=1+E in a smooth local phase chart.
# Check the secular material cancellation using finite differences in (time, E, angle).
for t in (2.,5.,11.,21.):
    for E in (0.22,0.42,0.66):
        th=0.37
        om=1+E
        # D_* V_s = Omega * d_theta V_s, with no energy derivative in V_s.
        V=lambda z:0.08*sin(z)
        for dyn in (0.,0.017):
            dA=om*0.08*cos(th)+dyn
            def trial(u,e,z):
                return cos(z-u*(1+e+V(z)))
            deriv=diff(lambda u:trial(u,E,th),t)+om*diff(lambda z:trial(t,E,z),th)
            deriv-=dA*diff(lambda e:trial(t,e,th),E)
            eff=sin(th-t*(om+V(th)))
            pair("corrected phase",deriv,eff*(V(th)-t*dyn),
                 eff*(V(th)-t*dA),2.e-8)

# Compare literal repeated centered differences on a quadrature rule against its symbol.
for n in (1,2,3,5):
    for nu in (1.4,1.9,2.7):
        s=0.64
        knots=[i/13 for i in range(-12,13)]
        h=[(1-t*t)**4 for t in knots]
        total=sum(h)
        h=[v/total for v in h]
        vals=[sin(nu*(s+i/13))+1.75 for i in range(-12*n,12*n+1)]
        for _ in range(n):
            vals=[vals[j]-fsum(v*vals[j-12+i] for i,v in enumerate(h))
                  for j in range(12,len(vals)-12)]
        khat=fsum(w*cos(nu*x) for x,w in zip(knots,h))
        pair("repeated filter",vals[0],(1-khat)**n*sin(nu*s),sin(nu*s),1.e-13)

# A harmonic sum over a bounded ratio of frequencies vs the dropped lower cutoff.
for k in range(5,16):
    m=2**k
    vals=fsum(1/i for i in range(m,2*m))
    pair("frequency overlap",vals,log(2),fsum(1/i for i in range(1,2*m)),1/m)

# The center trace with derivative (s+h)^(-3/2) approaches Hardy saturation.
for k in range(3,10):
    h=2.0**-k
    F2=lambda r:4*((r+h)**-0.5-(1+h)**-0.5)**2
    left=simpson(lambda x:2*x*F2(x*x),0,1,4096)
    right=simpson(lambda x:2*x**5/(h+x*x)**3,0,1,4096)
    base=log((1+h)/h)
    rhs=base+2*h/(1+h)-h*h/(2*(1+h)**2)-1.5
    lhs=4*(base-4*(1-sqrt(h/(1+h)))+1/(1+h))
    pair("central trace",left/right,lhs/rhs,lhs/(4*rhs),3.e-8)

# Two equally weighted labels can exchange their actions without changing the marginal.
for k in range(1,9):
    x,y=k/11,(k+2)/11
    lag=1+k/7
    def entry(a,b):
        return simpson(lambda t:2*(a+(b-a)*t-a)*(b-a)/(2*(1+lag)),0,1)
    observed=0.5*(entry(x,y)+entry(y,x))
    pair("start label needed",observed,(y-x)**2/(2*(1+lag)),0,1.e-14)
for name,count in counts.items():
    print(f"{name:27s} {count:4d} pairs")
print(f"PASS {sum(counts.values())} numerical comparisons and {sum(counts.values())} rejected controls")

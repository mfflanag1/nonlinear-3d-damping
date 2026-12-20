"""Finite exact stress tests of the estimates used in Sections 3, 5, 6 and 7."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def require(ok, message):
    if not ok:
        raise ValueError(message)


def cell(omit_enlargement=False, pointwise=False, drop_j=False):
    # A unit mass in a frequency subwindow of length b/T is admissible.
    # With r=R/T, scale both sides by T. Compare the SQUARED Cauchy costs.
    count = 0
    for T, J, m, n in product((128, 1024), (1, 31), (-63, -1, 5, 63), (-33, 0, 1, 12)):
        b = 1+abs(m-n)
        R = 1+abs(n) if drop_j else J+abs(n)
        require(R >= J and R >= abs(n), "width ratios")
        # Outer averaged input is sqrt(R); pointwise charging would give R.
        require((R**2 if pointwise else R) <= R, "outer residual")
        s = R
        while s < T:
            # Norm squared of the field in the interval is bounded by (s+b)/T/b².
            # 1/(s/T) bounds the inverse pole; factors T cancel in the L1 cost.
            rhs = Q(1, b*b) + (0 if omit_enlargement else Q(1,b*R))
            require(Q(s+b, s*b*b) <= rhs, "window mismatch")
            require(Q((s+b)*R**2, s*s*b*b) <= R*rhs, "inner residual")
            count += 1
            s *= 2
    return count


def conjugate(no_mark=False, reverse=False):
    # The rank bound is a sum of squares. All square roots can be eliminated.
    triples=0
    for J in (1,7,100):
        for path in product((0,1,-2,7,-29,101),repeat=4):
            weight = [J+abs(x) for x in path]
            for i in range(3):
                b=1+abs(path[i]-path[i+1])
                a,c=weight[i:i+2]
                require(c<=a+b,"triangle")
                ratio = Q(a,c) if reverse else Q(c,a)
                require(ratio*Q(1,b*c)<=Q(1,b*a),"matrix orientation")
                require(ratio*Q(1,b*b)<=Q(1,b*b)+Q(1,b*a),"harmonic part")
            for mark in range(4):
                # Telescoping of the conjugated prefix with the weight squared.
                q=prod(Q(weight[i+1],weight[i]) for i in range(mark))
                if no_mark:
                    q=Q(1)
                P=1+max(map(abs,path))
                require((1+abs(path[mark]))**2 <= P*weight[0]*q,"marked prefix")
                triples+=1
    return triples


def moving(omit_chain=False, omit_old=False):
    # x is a local label; use Z(x,tau) = x^2 tau + tau^3.
    # Compare a derivative at fixed frequency with a derivative of the composite.
    for m,n,x,t in product((0,7),(-2,4),(Q(1,3),Q(3,4)),(Q(-1,2),Q(3))):
        h=Q(1,97)
        f=lambda z: z*z*(t-m*z)+(t-m*z)**3
        der=lambda step:(f(x+step)-f(x-step))/(2*step)
        total=(4*der(h)-der(2*h))/3
        tau=t-m*x
        fixed=total+(0 if omit_chain else m*(x*x+3*tau*tau))
        require(fixed==2*x*tau,"composite derivative")
        # The inner modulation tau+n*y has derivative n-m, also on an old copy.
        D=lambda z: t-m*z+n*z
        require((D(x+h)-D(x-h))/(2*h)==n-(0 if omit_old else m),"moving pole")


def fold(drop_speed=False):
    # Squared-turn nested model centered at 0, speeds sqrt(D^2-q^2).
    # Test both the ordinary and the singular reciprocal-slope identities at q=0.
    for u,v in product(range(2,20),repeat=2):
        if v>=u:
            continue
        inverse=1/(Q(1,v)-Q(1,u))
        require(inverse==Q(u*v*(u+v),u*u-v*v),"nested slope")
        weighted=inverse if drop_speed else inverse/(u*v)
        require(weighted==Q(1,u-v),"singular cancellation")


def smoothing(biased=False):
    # Exact interior cancellation of the first moment is needed away from the fold.
    masses = [Q(1,2), Q(1,2)] if not biased else [Q(1,4),Q(3,4)]
    for h in (Q(1,16),Q(1,1024)):
        f = lambda t: 3+7*t+2*t*t
        value = sum(w*f(x) for w,x in zip(masses,(-h,h)))
        require(abs(value-f(0))<=2*h*h,"even smoothing")


print("Squared dyadic window bounds:",cell())
print("Marked path inequalities:",conjugate())
moving()
fold()
smoothing()
cases = [
    ("window mismatch", lambda:cell(omit_enlargement=True)),
    ("outer residual", lambda:cell(pointwise=True)),
    ("width ratios", lambda:cell(drop_j=True)),
    ("marked prefix", lambda:conjugate(no_mark=True)),
    ("matrix orientation", lambda:conjugate(reverse=True)),
    ("composite derivative", lambda:moving(omit_chain=True)),
    ("moving pole", lambda:moving(omit_old=True)),
    ("singular cancellation", lambda:fold(drop_speed=True)),
    ("even smoothing", lambda:smoothing(biased=True)),
]
for name,test in cases:
    try:
        test()
    except ValueError as err:
        require(str(err)==name,"misdirected: "+str(err))
        print("reject",name)
    else:
        raise ValueError("undetected: "+name)
print("Nine controls rejected.")

"""Finite consistency tests of dynamics, support and observations."""
from math import sqrt, log, cos, sin, pi, exp, fsum
from fractions import Fraction as F

def scaling(fault):
    for a in (F(3,2), F(4,5)):
        # Factors for transport, Poisson, mass and squared force norm.
        c = a**(2 if fault else 3)
        pot = a**-2
        if not (c*a**-3==pot*a**2 and a*a*pot==1 and
                c*a**-6==a**-3 and (a*pot)**2*a**-3==a**-5): return False
    return True

def central(fault):
    # Plummer potential. Second derivative of 2sV by a centered difference.
    A = lambda s: -2*s/sqrt(1+s)
    for r in (.5,1.,1.8):
        s=r*r
        h=.0002
        a=(A(s+h)-2*A(s)+A(s-h))/(h*h)
        b=.5*(3/(1+s)**2.5+(0 if fault else 1)/(1+s)**1.5)
        if abs(a-b)>1e-6: return False
    return True

def coercive(fault):
    # Plummer and several energy levels. Direct differentiation of the flux G0'/A1.
    for E in (-.57,-.32):
        V = lambda r: -1/sqrt(1+r*r)
        w = lambda r: sqrt(2*(E-V(r)))
        G = lambda r: (r*w(r))**3
        h=1e-4
        flux = lambda r: (G(r+h)-G(r-h))/(2*h)/(r*r*w(r))
        for r in (.4,.7,1.):
            a = -(flux(r+h)-flux(r-h))/(2*h*G(r))
            b = 3*((1+r*r)**-1.5+(0 if fault else 3)*(1+r*r)**-2.5)/(r*r*w(r)**3)
            if abs(a/b-1)>2e-6: return False
    return True

def velocity(fault):
    # The integral of a translated increasing derivative telescopes to two end caps.
    def deriv(x):
        return (1 if x>0 else -1)/log(3/abs(x)) if x else 0
    n=2048
    vals=[deriv(j/n) for j in range(-n,n+97)]
    for m in (2,20,90):
        a=fsum(abs(vals[i+m]-vals[i]) for i in range(2*n))/n
        b=(fsum(vals[2*n:2*n+m])-(0 if fault else 1)*fsum(vals[:m]))/n
        if abs(a-b)>1e-13 or a>3*m/n: return False
    return True

def cocycle(fault):
    # Finite past pullback under a harmonic reference and a reversible shear step.
    rot = lambda z,t: (cos(t)*z[0]+sin(t)*z[1],-sin(t)*z[0]+cos(t)*z[1])
    shear = lambda z,b: (z[0],z[1]+b*z[0])
    def step(z,i,back=False):
        t=.15
        b=.04/(1+i*i)
        return shear(rot(z,-t),-b) if back else rot(shear(z,b),t)
    def W(z,n):
        for i in reversed(range(n)): z=step(z,i,True)
        return rot(z,.15*n)
    z=(.3,-.7)
    for n in range(1,18):
        b=W(step(z,n),n+1)
        a=rot(W(z,n),-.15 if fault else .15)
        if max(abs(i-j) for i,j in zip(a,b))>1e-12: return False
        z=step(z,n)
    return True

def filament(fault):
    # Angular integration at fixed position and radial speed.
    for t in (1,23,77):
        for alpha in (.1,.8):
            vals=[]
            for i in range(128):
                u=cos(2*pi*i/128+alpha)
                if fault: u=abs(u)
                vals.append(u*cos(.8-1.2*t))
            if abs(fsum(vals))>1e-11: return False
    return True

def radial(fault):
    # Distinct signs of radial acceleration on either side for the same band.
    for j2 in (F(5,2),F(3),F(7,2)):
        for r,m,sign in [(1,1,1),(2,1,1),(4,1,-1),(5,2,-1)]:
            acc=(j2-r*m)/r**3
            if (1 if fault else sign)*acc<=0: return False
    return True

def neck(fault):
    # Cone cut across a 5-dimensional slice, with a gradient in L^p.
    p=10
    exponent=(4 if fault else 5)/(1-5/p)
    for radius in (.1,.02,.003):
        mass=radius**5
        gradient=radius**(5/p-1)
        if abs(mass*gradient**exponent-1)>1e-12: return False
    return True

def stable(fault):
    # Exact kick followed by twist with positive product.
    for a in (.001,.01,.05):
        D=2.
        m,n,o,q=1+D*a,D,a,1.
        ev=1+D*a/2-sqrt(D*a+(D*a)**2/4)
        u,v=1.,(ev-m)/n
        if abs(o*u+q*v-ev*v)>1e-12: return False
        c,d=0.,1.
        for j in range(30):
            c,d=(c*m+d*o,c*n+d*q) if fault else (c*q-d*o,-c*n+d*m)
        if abs((c*u+d*v)*ev**30-v)>1e-11: return False
    return True

def fits(fault):
    # Direct angular average of 1/|r omega-b| vs the concentric comparison.
    n=16384
    for b in (.2,1.5,3.):
        for r in (.8,2.):
            direct=fsum((r*r+b*b-2*b*r*((j+.5)*2/n-1))**-.5 for j in range(n))/n
            target=1/(min(r,b) if fault else max(r,b))
            if abs(direct-target)>1e-7 or direct>1/r+1e-7: return False
    return True

tests={
    "mass":(scaling,"remove one factor of lambda"),
    "period":(central,"omit enclosed mass"),
    "antonov":(coercive,"omit density from the flux identity"),
    "integrated-cusp":(velocity,"retain only one boundary cap"),
    "past-map":(cocycle,"reverse the free angle in the cocycle"),
    "invisible":(filament,"use an even angular factor"),
    "band":(radial,"keep the inner sign on the outer annulus"),
    "neck":(neck,"use four instead of five transverse dimensions"),
    "covector":(stable,"push forward the gradient"),
    "fit":(fits,"replace the larger radius by the smaller"),
}

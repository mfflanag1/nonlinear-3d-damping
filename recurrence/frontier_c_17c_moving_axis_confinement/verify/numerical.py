"""Independent finite numerical tests on analytic toy models. No VP solve."""
import cmath
import math
pi=math.pi
total=0

def test(name,good,bad,value):
    global total
    if not good or bad:
        raise SystemExit('FAIL '+name)
    total+=1
    print(f'{name}   {value}   control rejected')


# Direct Cartesian orbits in a smooth central anharmonic well.
# Pericentre y and apocentre 1 determine the speed. No stellar tables.
def potential(r):
    return r*r/2-r**4/20+r**6/240

def acceleration(x):
    r2=abs(x)**2
    return -(1-r2/5+r2*r2/40)*x

def step(x,v,h):
    a=acceleration(x)
    y=x+v*(h/2)
    w=v+a*(h/2)
    b=acceleration(y)
    z=x+w*(h/2)
    d=v+b*(h/2)
    c=acceleration(z)
    u=x+d*h
    e=v+c*h
    return x+h*(v+2*w+2*d+e)/6,v+h*(a+2*b+2*c+acceleration(u))/6

def orbit(y,sign=1,h=0.00065):
    j=math.sqrt(2*(potential(1)-potential(y))/(1/y**2-1))*sign
    x,v=1+0j,j*1j
    prev=0
    table=[(0,x)]
    for index in range(1,16000):
        x0=x
        x,v=step(x,v,h)
        radial=(x.conjugate()*v).real
        if prev>0 and radial<=0:
            a=prev/(prev-radial)
            t=(index-1+a)*h
            end=x0+a*(x-x0)
            table.append((t,end))
            return table, cmath.phase(end)% (2*pi)
        table.append((index*h,x))
        prev=radial
    raise SystemExit('apocenter not found')

def coefficient(traj,l,j):
    table,angle=traj
    T=table[-1][0]
    nu=(l*2*pi+j*angle)/T
    # j is ±2. The field is the real quadrupole Re z² with radial multiplier.
    def sample(p):
        t,x=p
        z=x if j==2 else x.conjugate()
        return z*z*(1+.3*abs(z)**2)*cmath.exp(-1j*nu*t)/2
    ys=list(map(sample,table))
    return sum((q[0]-p[0])*(a+b)/2 for p,q,a,b in
               zip(table,table[1:],ys,ys[1:]))/T

plus=orbit(.055)
minus=orbit(.055,-1)
x=coefficient(minus,-1,2)
ok=coefficient(plus,1,-2)
wrong=coefficient(plus,-1,-2)
test('signed radial coefficient',abs(x-ok)<1e-10,
     abs(x-wrong)<1e-10,f'magnitude={abs(x):.6f}')
near=[orbit(1-h) for h in (.05,.025,.0125)]
def rate(l):
    cs=[abs(coefficient(traj,l,2)) for traj in near]
    return math.log2(cs[-2]/cs[-1])
p1,p2=rate(1),rate(2)
test('circular suppression',abs(p2-2)<.1,abs(p1-2)<.1,
     f'orders={p1:.4f},{p2:.4f}')

# Solve the H=n3² transport exactly on every latitude. Estimate second variation
# by symmetric snapshots, then integrate against an independent tessellation.
def projected(t,nz=240,nphi=32):
    acc=0.
    for a in range(nz):
        z=-1+(2*a+1)/nz
        for b in range(nphi):
            phi=2*pi*(b+.37)/nphi
            u=(1-z*z)*math.cos(2*(phi-2*z*t))
            v=(z*z-1/7)*(1-z*z)*math.cos(2*phi)
            acc+=u*v
    return acc/(nz*nphi)
t=.002
left,middle,right=(projected(q) for q in (-t,0,t))
dd=(right-2*middle+left)/(t*t)
test('fourth harmonic acceleration',abs(dd+256/2205)<1e-5,
     abs(dd+128/2205)<1e-5,f'd2={dd:.6f}')

# The K=E+lambda Lz² velocity ellipsoid volume can be integrated by velocity
# direction at each radius. Check against its determinant formula.
def isotropic_cut(s):
    return max(s,0)**1.5
def compare_volume(lam):
    n=80
    angular=[(i+.5)/n for i in range(n)]
    direct=pred=reverse=0.
    for i in range(n):
        r=math.sqrt(2)*(i+.5)/n
        weight=r*r*isotropic_cut(1-r*r/2)
        for z in angular:
            a=2*lam*r*r*(1-z*z)
            direct+=weight*sum((1+a*y*y)**(-1.5) for y in angular)/n
            pred+=weight/math.sqrt(1+a)
            reverse+=weight*math.sqrt(1+a)
    return abs(1-pred/direct),abs(1-reverse/direct)
good,bad=compare_volume(.19)
test('phase volume Jacobian',good<5e-5,bad<5e-5,f'error<{5e-5:.0e} wrong>{.1:.1f}' if bad>.1 else 'broken inverse rejected')

# Uniform energy coordinate, independent threshold quadrature.
# Strict slack is secured by opposite height splits on each shell.
n=20000
epsilon=.05
e=[(j+.5)/n for j in range(n)]
rawp=[1-v+epsilon*v*(1-v) for v in e]
rawm=[1-v-epsilon*v*(1-v) for v in e]
def excess(threshold,coeff):
    transfer=[1-v+coeff*epsilon**2*2*v*(1-v)*(1-2*v) for v in e]
    return sum((max(p-threshold,0)+max(m-threshold,0))/2-max(u-threshold,0)
               for p,m,u in zip(rawp,rawm,transfer))/n
minimum=lambda c:min(excess(j/16,c) for j in range(1,16))
good,bad=minimum(.24),minimum(.7)
test('convex threshold slack',good>1e-6,bad>1e-6,f'min={good:.3e} broken={bad:.3e}')

# Smoothed radial shell singularity is integrable against a quadratic remainder.
# This compares a cusp with a non-Osgood Hölder replacement.
def travel(exponent):
    return sum(2.**(-j*(1-exponent))/math.sqrt(j) for j in range(1,3001))
test('endpoint Osgood budget',travel(1)>100,travel(.75)>100,
     f'full={travel(1):.2f} holder={travel(.75):.2f}')
# Launch rank on two sheets. The shell volume below e is e^3.
# Solve for crossings by bisection, then test ranking by averaging volumes.
def volume_split(amplitude):
    correct=single=wrong=0.
    for i in range(1,128):
        e=i/128.
        def crossing(sign):
            lo,hi=0.,1.
            for _ in range(53):
                r=(lo+hi)/2
                if 1-r+sign*amplitude*r*(1-r)>1-e:
                    lo=r
                else:
                    hi=r
            return (lo+hi)/2
        high,low=crossing(1),crossing(-1)
        volume=(high**3+low**3)/2
        correct=max(correct,abs(volume**(1/3)-e))
        single=max(single,abs(high-e))
        wrong=max(wrong,abs(((high+low)/2)**3-volume))
    return correct,single,wrong
coarse,fine=volume_split(.05),volume_split(.025)
rates=[math.log2(x/y) for x,y in zip(coarse,fine)]
test('ranked shell displacement',abs(rates[0]-2)<.02,abs(rates[1]-2)<.02,
     f'balanced={rates[0]:.4f} single={rates[1]:.4f}')

# At each fixed cylindrical radius solve K(v)=s directly by speed bisection.
# The radial norm is normalized by the velocity ball with no angular change.
def implicit_volume(s,R):
    U,a,b=-1.,.16,-.32
    n=640
    direct=0.
    for i in range(n):
        y=(i+.5)/n
        lo,hi=0.,2.
        for _ in range(52):
            v=(lo+hi)/2
            L=(v*R*y)**2
            if (U+v*v/2+a*L)/(1-b*L)<s:
                lo=v
            else:
                hi=v
        direct+=((lo+hi)/2)**3
    direct/=n*(2*(s-U))**1.5
    exact=(1+2*(a+b*s)*R*R)**(-.5)
    frozen=(1+2*a*R*R)**(-.5)
    return abs(direct-exact),abs(direct-frozen)
samples=[implicit_volume(s,R) for s in (-.65,-.3) for R in (.45,.85)]
worst=max(g for g,b in samples)
test('implicit velocity volume',worst<1e-6,min(b for g,b in samples)<1e-6,
     f'max error={worst:.2e}')
print(f'PASS {total} numerical comparisons with {total} failing controls')

"""Serial offline algebra and small falsifiers. None are proof inputs."""
from fractions import Fraction as Q
from itertools import permutations
from math import sin

def check(ok, label):
    if not ok:
        raise ValueError(label)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def population():
    # A finite measure-preserving analogue, not a solution of VP.
    H = list(map(Q,[-6,-5,-4,-3,-2,-1,0]))
    G = list(map(Q,[3,2,1,0,0,0,0]))
    T = [Q(x,1024) for x in (5,4,3,2,1,0,0)]
    P = list(map(Q,[0,0,0,1,0,0,0]))
    Eg = Q(-3)
    Ec = Q(-1)
    k = Q(1,32)
    wrong_sign = hole = 0
    count = 0
    for perm in permutations(range(len(H))):
        def push(B):
            return [B[i] for i in perm]
        def change(B):
            return dot(H,push(B))-dot(H,B)
        def price(B,E):
            return sum(max(x-E,0)*y for x,y in zip(H,push(B)))
        DG,DT,A=change(G),change(T),-change(P)
        check(DG>=price(G,Eg) and DT>=price(T,Ec),"monotone price")
        # No force law is imposed in this finite permutation.
        total=[g+t+k*p for g,t,p in zip(G,T,P)]
        check(change(total)==DG+DT-k*A,"donation sign")
        wrong_sign+=int(change(total)!=DG+DT+k*A)
        if A>0:
            hole+=1
            check(any(p and not g and gh for p,g,gh in zip(push(P),push(G),G)),
                  "a deep placement must leave a core hole")
        count+=1
    check(wrong_sign>0 and hole>0,"empty control")
    print(f"Population permutations {count}. Wrong sign failed {wrong_sign}. "
          f"Deep placements paid for a core hole {hole}.")

def energy():
    # Test the shell virial factors and the translation comparison.
    masses = [Q(1,4),Q(1,3),Q(5,12)]
    radii = [Q(1),Q(3),Q(5)]
    n2=sum(a*b/max(r,s) for a,r in zip(masses,radii)
           for b,s in zip(masses,radii))
    prev=0
    vir=0
    for m,r in zip(masses,radii):
        vir+=(prev+m/2)*m/r
        prev+=m
    check(2*vir==n2 and vir!=n2,"shell self-field half weight")
    speed2 = Q(3,5)
    ham = speed2/2-n2/2
    check(4*ham+n2==2*speed2-2*vir,"virial")
    check(4*ham+2*n2!=2*speed2-2*vir,"virial wrong norm")
    for shift in (Q(1,2),Q(2),Q(6)):
        cross=sum(m/max(shift,r) for r,m in zip(radii,masses))
        check(cross<=sum(m/r for r,m in zip(radii,masses)),"translation")
    # Explicit Abelian radial parabola, M=1/2, r'=1/sqrt(r).
    for j in range(2,9):
        r0=4**j
        t=Q(2,3)*(8**j-1)
        check((1+3*t/2)**2==r0**3,"parabolic time")
        ballistic = Q(r0 - 1)
        check((1+3*ballistic/2)**2 != r0**3,"unit-speed extrapolation")
    print("Shell work, virial half weight, translation and parabolic flight controls passed.")

def boost():
    # Manually prescribed mass shell, zero self-coupling for a probe.
    # Exact energy of crossing a moving spherical shell. This is a sign
    # check on d_t U and a control against freezing U, not a VP fixture.
    mass=Q(1)
    radius=Q(1)
    probe=Q(9,10)
    out=Q(141,100)
    shell=Q(1,5)
    e0=out**2/2-mass/radius
    dt=(radius-probe)/(out-shell)
    rt=radius+shell*dt
    e1=out**2/2-mass/rt
    check(e0<0<e1 and e1-e0==mass*(1/radius-1/rt),"boost work")
    check(e0-(e1-e0)<0 and e0!=e1,"frozen and reversed work")
    print("Moving-shell probe crossed from negative to positive energy. "
          "Freezing and reversing the work failed.")

def beta_moment():
    # Direct polynomial moment identities on a unit velocity ball.
    m1=1-Q(5,7)
    m2=1-2*Q(5,7)+Q(5,9)
    var=m2-m1*m1
    check((m1,m2,var)==(Q(2,7),Q(8,63),Q(20,441)),"velocity law")
    check(2*Q(5,7)*Q(3,5)==Q(6,7),"radial fourth moment")
    check(m1!=1-Q(3,5) and var>0,"unweighted or zero variance")
    print("Velocity moments passed. Rejected uniform-volume weight and suppressed variance.")

def kernels():
    # Scalar spectral density constant on [-1,1] and equal to zero elsewhere.
    # A midpoint rule is used only as a diagnostic of the factor 2.
    t=80.
    n=4096
    p=f=0.
    for j in range(n):
        x=(j+.5)*t/n
        p+=2/(1+x*x)*t/n
        f+=8*(sin(x/2)/x)**2*t/n
    check(abs(f-2*p)<0.04 and abs(f-p)>2.,"Poisson to time")
    print(f"Scalar spectral screen Poisson={p:.5f}, time={f:.5f}. "
          "The missing factor of two was rejected.")

def singular_slice():
    # k=2 toy strip [-1,1]. Weight (2+x)(1-x)(1+x), vector (1,x).
    # The subtracted matrix divided by x has polynomial entries of
    # degrees <=4. Use the closed five-node Newton-Cotes rule on
    # symmetric pairs with strictly positive abscissas, recovering
    # the value of the pair at zero by even quartic interpolation.
    def paired(x, freeze_frequency=False, freeze_vector=False):
        def numerator(y):
            d=(2 if freeze_frequency else 2+y)*(1-y)*(1+y)
            v=Q(0) if freeze_vector else y
            return d,d*v,d*v*v
        return tuple((p-m)/x for p,m in zip(numerator(x),numerator(-x)))

    def integrate(**options):
        pairs=[paired(Q(j,4),**options) for j in range(1,5)]
        # Interpolate in x^2 through x=1/4,1/2,3/4.
        origin=[dot(row,(Q(3,2),-Q(3,5),Q(1,10))) for row in zip(*pairs[:3])]
        return tuple(dot(row,(7,32,12,32,7))/90 for row in zip(origin,*pairs))

    # Direct monomial integrals of 1-2x-x^2, d and x*d respectively.
    target=Q(4,3),Q(8,3),Q(4,15)
    check(integrate()==target,"paired PV integration")
    check(integrate(freeze_frequency=True)!=target,"frequency variation omitted")
    check(integrate(freeze_vector=True)!=target,"rank-one variation omitted")
    print("Polynomial strip PV matched all three entries. "
          "Freezing the frequency or the trace vector failed.")

if __name__=="__main__":
    print("DIAGNOSTIC ONLY. Manufactured measures, permutations and test laws.")
    population()
    energy()
    boost()
    beta_moment()
    kernels()
    singular_slice()

# Diagnostic only. No comparison or computed bound is a proof input.
checks = 0


def paired(name, correct, broken):
    global checks
    if not correct or broken:
        raise RuntimeError(f"{name} at {checks + 1}: expected acceptance and rejection")
    checks += 1


from fractions import Fraction as Q
from math import comb


def potential(e, k):
    # Here e is relative to cutoff and the caller supplies a rational
    # square root r of the binding, e=-r^2 or e>0.
    return e[1]**(2*k.numerator//k.denominator + 2)/(k+1)


def defect(E, height_root, k):
    h = height_root**(2*k.numerator//k.denominator)
    return k/(k+1)*h*height_root**2 + E[0]*h + potential(E,k)


def strip(E, x, k, h):
    # Change the height integration variable to binding v^2.
    p = 2*k.numerator//k.denominator
    def prim(v):
        return E[0]*v**p + Q(p,p+2)*v**(p+2)
    lo, hi = sorted((E[1],x))
    return abs(prim(hi)-prim(lo))


states = [(-Q(i,5)**2,Q(i,5)) for i in range(8)] + [(Q(i,5),Q(0)) for i in range(1,4)]
for k in [Q(3,2),Q(2)]:
    p = 2*k.numerator//k.denominator
    start = checks
    for E in states:
        for shifted in states:
            u = E[0]-shifted[0]
            if not u:
                continue
            for i in range(9):
                x = Q(i,5)
                h = x**p
                value = defect(E,x,k)
                if h:
                    paired('oriented strip', strip(E,x,k,h) == value,
                           strip(E,x,k,h) == value - h*abs(u))
                    shifted_value = defect(shifted,x,k)
                    rhs = value-u*h+potential(shifted,k)-potential(E,k)
                    paired('tilt sign', shifted_value == rhs, shifted_value == rhs+2*u*h)
                if x == shifted[1] and value > 0:
                    # At the shifted minimizer the height interval has no far part.
                    far = abs(E[0]+max(x,E[1])**2) > 2*abs(u) or (
                          E[1] != x and abs(E[0]+min(x,E[1])**2) > 2*abs(u))
                    paired('remove near part', not far and defect(shifted,x,k) == 0,
                           value <= 2*defect(shifted,x,k))
    print('binding and tilt k', k, checks-start, 'pairs')

# Differentiate I=(v^2+omega^2*r^2+j^2/r^2)/(4*omega)-j/2 along
# a time-dependent quadratic well with residual force -h*r.
for i in range(1,18):
    r, v, j = Q(i,7), Q(i+2,5), Q(3,4)
    o, slope, h = Q(i+3,8), Q(2,9), Q(i,19)
    E = (v**2+o**2*r**2+j*j/r**2)/2
    accel = j*j/r**3-(o**2+h)*r
    chain = ((o*r/2-j*j/(2*o*r**3))*v+v/(2*o)*accel
             + (r*r/4-(v*v+j*j/r**2)/(4*o**2))*slope)
    W = (o*slope*(r*r-E/o**2)-v*h*r)/(2*o)
    paired('orbit mean', W == chain, W+slope*E/(2*o**2) == chain)
    paired('inward force', W == chain, W+v*h*r/o == chain)

# Independent polynomial kernel moments. kappa=30t^2(1-t)^2 on [0,1].
def moment(n):
    return 30*sum(Q((-1)**i*comb(2,i),n+3+i) for i in range(3))


for p in range(1,12):
    primitive = Q(1,p)-Q(10,p+3)+Q(15,p+4)-Q(6,p+5)
    paired('causal multiplier series', p*primitive == moment(p), p*primitive == moment(p-1))

# Balancing the two spatial regions and the two frequency ranges.
alpha = Q(1,3)
gain = alpha/2
paired('shell summation', alpha == (1-alpha)/2, alpha == Q(1,2)-alpha)
cut = Q(1,6)
beta = 1+cut
paired('clock split', beta == Q(3,2)-gain-cut, beta == Q(3,2)-cut)
length = Q(3,5)
paired('endpoint', length*(beta+Q(1,2)) == 1, length*(Q(5,4)+Q(1,2)) <= 1)
paired('passage exponent', 1+length/2 == Q(13,10), 1+length/2 == Q(9,7))
print('spatial gain',gain,'split',cut,'work length',length,'support power',1+length/2)

# Work from powers in the blockwise L2 estimate. Use exponents of
# delta (so N has exponent -a) and square-sum the number of blocks.
a, b = Q(9,149), Q(5,9)
target = Q(122,149)
bad = ((2+b)+1)/2
paired('height interpolation', bad == Q(16,9), bad == Q(7,4))
paired('circle split', Q(3,2)+Q(2,3)/4 == 2-Q(2,3)/2, Q(3,2) == 2-Q(2,3)/2)


def margins(g, tau):
    blocks = (2-tau)*a
    W = g-blocks
    return (1-g-3*a, a-blocks/2,
            1+bad*a-Q(3,2)*W-blocks/2,
            1-2*b*a-Q(5,4)*W-blocks/2)


paired('three active constraints', margins(target, Q(0)) == (0,0,0,0),
       margins(target-Q(1,500), Q(0)) == (0,0,0,0))
for g in (Q(7,10), Q(4,5), Q(817,1000), Q(81879,100000)):
    tau = target-g
    paired('strict margin', min(margins(g,tau)) > 0, min(margins(target,tau)) > 0)
    print('gamma',g,'tau',tau,'margins',*(str(x) for x in margins(g,tau)))

# For the odd initial direction use analytic velocity moment quadrature
# on the unit velocity ball. Two methods for the w^2 moment weighted
# by (1-|v|^2)^n. Both divide out pi.
for n in range(1,12):
    direct = 4*sum(Q((-1)**i*comb(n,i),3*(5+2*i)) for i in range(n+1))
    radial = Q(4,15)
    for i in range(1,n+1):
        radial *= Q(2*i,5+2*i)
    paired('initial current', direct == radial and direct>0, direct == 3*radial)
print(f'PASS 14B exact: {checks} comparisons and {checks} rejected controls')

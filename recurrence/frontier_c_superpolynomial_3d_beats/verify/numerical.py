"""Floating point checks of two independent representations, no proof inputs."""
from math import ceil, cos, exp, fsum, log, pi, sin, sqrt


def require(ok):
    if not ok:
        raise ArithmeticError('diagnostic failed')


# Apply the two Jacobi stencils on a finite logarithmic annulus, without
# using the completed squares or computing the derivative of the weight.
def rayleigh(u, r, start, width):
    last = ceil(start*exp(width))
    def g(l):
        if l <= start or l >= last:
            return 0.
        return l**(1-r/2)*sin(pi*log(l/start)/width)
    def q(l):
        return sqrt(((l+1)**2-u*u)/((2*l+1)*(2*l+3)))
    def rows():
        prev, cur = 0., 0.
        for l in range(start,last+1):
            nxt = g(l+1)
            low, high = q(l-1)*prev, q(l)*nxt
            yield -2*(low+high)*(l**r*high-(l-1)**r*low)
            prev, cur = cur, nxt
    den = fsum(l**(r-3)*g(l)**2 for l in range(start,last))
    return fsum(rows())/den


for u, r in ((2,4),(2,5),(2,8),(5,8)):
    width = 6.5
    small = rayleigh(u,r,20,width)
    large = rayleigh(u,r,240,width)
    limit = u*u-0.25*(r-1)**2+r*(pi/width)**2
    require(abs(large-limit) < 0.05 and abs(large-limit)<abs(small-limit))
    print(f'power annulus u={u} r={r} quotients={small:.4f},{large:.4f} limit={limit:.4f}')
    if r == 8:
        require((large < 0) == (u == 2))
print('fixed small longitude loses coercivity, higher symmetry restores positive sample')

# Integrate a sectoral signal on the sphere in a rotated frame.
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def norm(l, phase, a, b, count):
    total = 0.
    for j in range(count):
        z = (2*j+1)/count-1
        rad = sqrt(1-z*z)
        for k in range(4*l+1):
            t = 2*pi*k/(4*l+1)
            n = (rad*cos(t),rad*sin(t),z)
            zeta = complex(dot(n,a),dot(n,b))**l
            value = zeta.real+(zeta*complex(cos(l*phase),-sin(l*phase))).real
            total += value**2
    return sqrt(total/(count*(4*l+1)))


l = 12
ref = norm(l,0,(1,0,0),(0,1,0),80)
a, b = (3/5,4/5,0), (-12/25,9/25,4/5)
peak = norm(l,2*pi/l,a,b,360)
trough = norm(l,pi/l,a,b,360)
quarter = norm(l,pi/(2*l),a,b,360)
require(abs(peak/ref-1)<1e-4 and trough/ref < 1e-12)
require(abs(quarter/ref - 1/sqrt(2))<1e-4)
# A single rigid rotor has no such contrast between the same epochs.
single0 = norm(l,0,a,b,360)/2
single1 = norm(l,0,tuple(-x for x in a),tuple(-x for x in b),360)/2
require(abs(single0-single1)<1e-12 and single1>ref/3)
print(f'rotated degree {l} signal relative norms {peak/ref:.4f}, {quarter/ref:.4f}, {trough/ref:.4f}')
print('single rigid rotor fails the peak versus trough test')

# Evaluate a radial time mean on a harmonic comparison orbit of
# apocenter a. The kernel is the free radial multipole Green function.
def sample_mean(ell,a,frac):
    n=4096
    samples=[a*sin((k+0.5)*pi/(2*n)) for k in range(n)]
    x=frac*a
    return fsum((min(x,y)/max(x,y))**ell/((2*ell+1)*max(x,y))
                for y in samples)/n


for frac in (0.125,0.5):
    one=sample_mean(12,1,frac)
    two=sample_mean(12,1/8,frac)
    require(one>0 and abs(two/one-8)<1e-11)
    # A signed pair with equal radial means can cancel the radial signal.
    require(abs(one-two/8)<1e-13 and abs(one+two/8)>one)
    print(f'radial leg fraction {frac:.3f}: mean scale ratio {two/one:.2f}, tuned opposite signs cancel')


# With zero overlap the change in squared orbital mean is invisible.
def variation(x,y):
    return abs((x+y)**2-(x-y)**2)


require(abs(variation(0.3,-0.7)-0.84)<1e-13 and variation(0.,-0.7)==0.)
print('Radial cross term: nonzero for two means, absent with disjoint supports')

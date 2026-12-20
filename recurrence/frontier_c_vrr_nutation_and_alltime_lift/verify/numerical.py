"""Independent floating point probes. No numerical value is used by the paper."""
import math as m
from random import Random

def pair(name, err, bad, tol):
    if not 0 <= err < tol < bad:
        raise ValueError((name, err, bad, tol))
    print(f"PASS {name} | error < {tol:.0e}, control > {tol:.0e}")


# Eccentric radial turns: a softened test potential, no fitted stellar inputs.
# Integrate a whole radial cycle including the moving azimuth, then compare
# against the subtracted formula. The chosen turning radii determine E and J.
def well(y):
    return -2*y/m.sqrt(1+y)
def cycle(y0, y1):
    slope = (well(y1)-well(y0))/(y1-y0)
    j = m.sqrt(slope*y0-well(y0))
    def K(y):
        return (well(y0)+slope*(y-y0)-well(y))/((y-y0)*(y1-y))
    base = 1/m.sqrt(K(0.0))
    direct = sub = 0.0
    n = 4096
    for i in range(n):
        y = y0+(y1-y0)*m.sin(m.pi*(i+0.5)/(2*n))**2
        w = 1/m.sqrt(K(y))
        direct += j*w/y
        sub += j*(w-base)/y
    return direct*m.pi/n, sub*m.pi/n
for i, y0 in enumerate((0.03, 0.17, 0.75)):
    advance, corr = cycle(y0, 2.0)
    pair("apsidal integral "+str(i+1)+", omit half turn",
         abs(advance-m.pi-corr), abs(advance-corr), 2e-7)


# Full Newton convolution of a toroidal source. The local Laplacian is
# evaluated by second differences in cylindrical coordinates. Integration
# on the symmetry axis removes the azimuth without multipole formulas.
def pot(s, z):
    r2 = ((s-2.0)/0.47)**2 + (z/0.36)**2
    return max(0.0, 1-r2)**7
def field(zobs, n):
    good, bad = [], []
    step, h = 1.2/n, 1.2/(2*n)
    for i in range(n):
        s = 1.4+step*(i+0.5)
        for j in range(n):
            z = -0.6+step*(j+0.5)
            b = pot(s, z)
            if b == 0 and ((s-2)/0.47)**2+(z/0.36)**2 > 1.1:
                continue
            u, v = pot(s+h,z), pot(s-h,z)
            flat = (u+v+pot(s,z+h)+pot(s,z-h)-4*b)/h**2
            lap = flat + (u-v)/(2*h*s)
            factor = -0.5*step**2*s/m.hypot(s,z-zobs)
            good.append(lap*factor)
            bad.append(flat*factor)
    return abs(m.fsum(good)), abs(m.fsum(bad))
for z in (0.25, 0.65):
    err, bad = field(z, 224)
    pair("toroidal cancellation at z="+str(z)+", omit curvature", err, bad, 1e-6)


# Independently integrate the paired angular L² distance on a product rule
# exact for fourth moments; minimize over a fixed set of proper rotations.
rng = Random(19517)
def rotate(v, q):
    x,y,z = v
    t,a,b,c = q
    u,v,w = 2*(b*z-c*y), 2*(c*x-a*z), 2*(a*y-b*x)
    return x+t*u+b*w-c*v, y+t*v+c*u-a*w, z+t*w+a*v-b*u
samples = []
for z,w in ((-m.sqrt(3/5),5/18),(0.,4/9),(m.sqrt(3/5),5/18)):
    for j in range(12):
        phi, r = m.pi*j/6, m.sqrt(1-z*z)
        samples.append(((r*m.cos(phi),r*m.sin(phi),z),w/12))
def quadratic(v):
    x,y,_ = v
    return x*x-y*y, x*x-1/3
def cost(q, marker):
    val = []
    for v,w in samples:
        a,b = quadratic(v)
        c,d = quadratic(rotate(v,q))
        val.append(w*((a+c)**2+marker*(b-d)**2))
    return m.sqrt(m.fsum(val)*15/2)
q0 = (m.sqrt(0.5),0,0,m.sqrt(0.5))
minimum = cost(q0,1)
for _ in range(600):
    q = [rng.gauss(0,1) for _ in range(4)]
    q = tuple(t/m.hypot(*q) for t in q)
    minimum = min(minimum, cost(q,1))
lower = 2/m.sqrt(2+2/3)
pair("SO(3) trace bound, remove exterior component",
     max(0, lower-minimum), lower-cost(q0,0), 1e-9)
print("sampled minimum %.5f, analytic floor %.5f" % (minimum, lower))


# Definite integration of the weighted free primitive on a nonresonant torus.
freq, t_end = 1.87, 19.5
def primitive(t):
    n = 12000
    return -t_end/n*m.fsum((1-(i+.5)/n)*m.sin(freq*(t+t_end*(i+.5)/n))
                            for i in range(n))
h, t = 1e-5, 0.4
d = (primitive(t+h)-primitive(t-h))/(2*h)
target = m.sin(freq*t)-(m.cos(freq*t)-m.cos(freq*(t+t_end)))/(freq*t_end)
pair("finite primitive, reverse integration sign", abs(d-target), abs(d+target), 1e-5)

# Oscillation test for the limiting pendulum. Compare the turning time
# to the complete elliptic integral by a separate quadrature.
def swing(alpha, sign):
    angular, speed = m.pi/4, 0.
    step, g = 0.0004, 0.7
    qtr = m.fsum(1/m.sqrt(1-0.5*m.sin((j+0.5)*m.pi/8192)**2)
                 for j in range(4096))*m.pi/8192/m.sqrt(2*g*abs(alpha))
    peak = 0.
    for _ in range(round(4*qtr/step)):
        speed -= step*alpha*m.sin(2*angular)/2
        angular += sign*step*g*speed
        speed -= step*alpha*m.sin(2*angular)/2
        peak = max(peak, abs(speed))
    expected_direction = 0 if alpha>0 else m.pi/2
    end_shift = abs(angular-m.pi/4)+abs(speed)
    # Contrast at one quarter period distinguishes the reversed-flow control.
    ang, v = m.pi/4, 0.
    for _ in range(round(qtr/step)):
        v -= step*alpha*m.sin(2*ang)/2
        ang += sign*step*g*v
        v -= step*alpha*m.sin(2*ang)/2
    return max(abs(peak-m.sqrt(abs(alpha)/g)),end_shift,abs(ang-expected_direction))
for alpha in (0.8,-1.2):
    pair("radial libration "+str(alpha)+", reverse precession",
         swing(alpha,1),swing(alpha,-1),0.001)

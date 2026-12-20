"""Independent numerical tests in a Kepler chart and on radial observables."""
import math as m


def pair(name, good, bad, tol):
    if not 0 <= good < tol < bad:
        raise ValueError((name, good, bad, tol))
    print(f"PASS {name} | error < {tol:.0e}, control > {tol:.0e}")


# Eccentric anomaly from Kepler's equation, starting at pericenter.
def anomaly(theta, e):
    u = theta
    for _ in range(10):
        u -= (u-e*m.sin(u)-theta)/(1-e*m.cos(u))
    return u


def orbit(r, w, lag):
    # Unit semimajor axis. Vary J with w to keep the frequency fixed.
    X, Y = 1-r, r*w
    e = m.hypot(X,Y)
    u = anomaly(m.atan2(Y,X)-Y+lag, e)
    R = 1-e*m.cos(u)
    return R, e*m.sin(u)/R


def jacobi(r, w, lag):
    h = 0.00001
    return tuple((a-b)/(2*h) for a,b in
                 zip(orbit(r,w+h,lag), orbit(r,w-h,lag)))


# Check the time-derivative relation using only perturbed trajectories.
r, w = 0.7, 0.42
errs, bads, rank = [], [], []
for i in range(301):
    lag = (i+0.43)*m.tau/301
    g, h = jacobi(r,w,lag)
    dt = 0.0001
    d = (jacobi(r,w,lag+dt)[0]-jacobi(r,w,lag-dt)[0])/(2*dt)
    errs.append(abs(d-h))
    bads.append(abs(d+h))
    rank.append(m.hypot(g,h))
pair("Jacobi time derivative, reversed lag", max(errs), max(bads), 3e-6)
assert min(rank)>0.05
N = 16000
G = [abs(jacobi(r,w,(i+0.5)*m.tau/N)[0]) for i in range(N)]
for cut in [0.05, 0.02, 0.01]:
    frac = sum(g<cut for g in G)/N
    mass = m.fsum(g**(-2) for g in G if g>=cut)/N
    # A rank-zero frozen column fails the small-value test.
    pair("lag sublevel %.2g, frozen column"%cut, frac, 1.0, 4*cut)
    print("scaled lag fraction %.4f, scaled inverse-square average %.4f" %
          (frac/cut, mass*cut))
    assert 0.01 < mass*cut < 5

# The anomaly integral from the paper versus integration by parts in
# eccentric anomaly. A circular control removes the first harmonic.
def probes(e):
    c, ip, y = [], [], []
    for i in range(4096):
        x = m.tau*(i+0.5)/4096
        u = anomaly(x, e)
        c.append((1-e*m.cos(u))*m.cos(x))
        ip.append(-e*m.sin(x)*m.sin(x-e*m.sin(x)))
        y.append(m.sin(x)*(1-e*m.cos(u)))
    return tuple(m.fsum(v)/4096 for v in (c,ip,y))
c, ip, y = probes(0.57)
assert c < -0.1
pair("eccentric first moment, circular replacement",
     abs(c-ip)+abs(y), abs(c-probes(0.0)[0]), 1e-11)
print("first radial harmonic %.7f" % c)

# Near and far pulses in the same test; time offsets are prescribed
# separately so that a phase sign reversal fails at the focus.
def packet(t, focus, sign, halfwidth=0.02):
    v = 0j
    norm = 0
    for i in range(1000):
        x = (i+0.5)/500-1
        b = m.exp(-1/(1-x*x))
        norm += b
        for center in (0.85,1.15):
            phase = (center+halfwidth*x)*(t-sign*focus)
            v += b*complex(m.cos(phase),m.sin(phase))
    return v/(2*norm)
T = 900
pair("paired phase focus, opposite shifts",
     abs(packet(T,T,1)-1), abs(packet(T,T,-1)-1), 1e-8)
pair("paired cancellation, missing half-period",
     abs(packet(T+m.pi/0.3,T,1)), abs(packet(T,T,1)), 1e-8)

# Translation averaging in Fourier space. Signed radial coefficients
# of opposite sign test the case a negative sinc can improve the fit.
def angular(s):
    return m.fsum(2+2*m.cos(s*((i+0.5)/4096-1)) for i in range(8192))/8192
worst = 1
for s in (0.1,1.0,3.75,4.49,6.7,11.2,17.0):
    val = angular(s)
    worst = min(worst,val/4)
    assert abs(val-2-2*m.sin(s)/s) < 2e-6
pair("translation floor, insist on equality to centered distance",
     max(0,(1-1/m.pi)/2-worst),1-worst,1e-3)
print("sampled minimum squared ratio %.5f" % worst)

# Oscillatory integral with a stationary point. The source contains w.
# Removing it changes the quadratic-phase Gaussian power from 3/2 to 1/2.
def quad(t, source):
    n = 60000
    acc = 0.
    for i in range(n):
        u = (i+0.5)*7/n
        b = u*u if source else 1
        acc += m.exp(-u*u)*b*m.cos(t*u*u)
    return acc*14/n
for t in (25, 100):
    goal = (m.sqrt(m.pi)/2*(1-1j*t)**(-1.5)).real
    pair("exterior stationary point "+str(t)+", omit velocity factors",
         abs(quad(t,True)-goal),abs(quad(t,False)-goal),1e-9)

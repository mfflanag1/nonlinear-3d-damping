"""One causal impulse on an eccentric Kepler patch, real velocity
kicks versus Eulerian differentiation, echo center versus detuning.
The output observable is integral r^2 A'(r) b(r) dr, A(r)=exp(-r).
No nonlinear dynamics are inferred. Ignore a common angular volume.
"""
import numpy as np


def gauss(n, mid, width):
    x, w = np.polynomial.legendre.leggauss(n)
    return mid+width*x, w*width


def anomaly(M, e):
    u = M
    for _ in range(6):
        u = u-(u-e*np.sin(u)-M)/(1.-e*np.cos(u))
    return u


def impulse(s, t, n=110, angles=96, mode="all", scale=1.):
    l = -1
    A, da = gauss(n,1.,.235)
    T, de = gauss(12,.44,.16)
    M = np.arange(angles)*2*np.pi/angles
    e = T[:,None]
    U = anomaly(M,e)
    X, Y = e*np.cos(U), e*np.sin(U)
    result = np.zeros(4, complex)
    for a, weight in zip(A, da):
        r = a*(1-X)
        w = np.sqrt(a)*Y/r
        om = a**(-1.5)
        W = weight*np.sqrt(a)*e*de[:,None]/angles
        z, u = (a-1)/.235,(e-.44)/.16
        # polynomial cutoffs for finite quadrature tests
        def f(q):
            return (1-q*q)**7
        def df(q):
            return -14*q*(1-q*q)**6
        H = f(z)*f(u)
        Ha = df(z)*f(u)/.235
        He = f(z)*df(u)/.16
        aw, ew = 2*a*a*w,(1-e*e)*a*w/e
        Yw, Xw = r/np.sqrt(a)-a*w*Y, 2*r*w
        Mw = (X*Yw-Y*Xw)/(e*e)-Yw
        omw = -3*w/np.sqrt(a)
        R = a*(1-e*np.cos(anomaly(M+om*(t-s),e)))
        phase = np.exp(1j*l*(M-om*s))
        obs = W*r*r*phase*np.exp(-R/(scale**(2/3)))/scale**(4/3)
        lead = np.sum(obs*(-1j*l*s*omw*H))
        plain = np.sum(obs*(aw*Ha+ew*He+1j*l*Mw*H))
        if mode == "echo":
            result[:2] += [lead,plain]
            continue
        # Velocity kick at fixed position and angular momentum, then
        # recompute orbital elements and Kepler's equation from scratch.
        def reading(h):
            k = w+h*r*r
            a1 = 1/(1/a+w*w-k*k)
            x1, y1 = 1-r/a1, r*k/np.sqrt(a1)
            e1 = np.hypot(x1,y1)
            M1 = np.arctan2(y1,x1)-y1
            R1 = a1*(1-e1*np.cos(anomaly(M1+(t-s)*a1**(-1.5),e1)))
            return np.sum(W*H*phase*np.exp(-R1/(scale**(2/3))))/scale**(4/3)
        delta = 2.e-6
        kick = (reading(-delta)-reading(delta))/(2*delta)
        # Integration by parts inserts YH + 4/3 H, since ds is absent.
        if mode == "all":
            H0 = H
            H = (2/3)*a*Ha+(4/3)*H
            scaled = (reading(-delta)-reading(delta))/(2*delta)
            H = H0
        else:
            scaled = 0.
        result += [lead,plain,kick,scaled]
    return result


s,t = 2.7,6.3
lead,plain,kick,scaled = impulse(s,t)
err = abs(lead+plain-kick)/abs(kick)
h = 4.e-5
def pull(u):
    return impulse(s*u,t*u,mode="kick",scale=u)[2]
comm = abs((pull(1+h)-pull(1-h))/(2*h)-scaled)/abs(scaled)
print(f"kick rel={err:.2e} omission={abs(lead/kick):.4f} commutator rel={comm:.2e} wrong Jacobian={abs(kick/scaled):.4f}")
assert err < 2.e-7 and comm < 2.e-5 and min(abs(lead/kick),abs(kick/scaled))>.1
for s in (28,56,112,168,224):
    main = abs(impulse(s,2*s,mode="echo",n=400)[0])/s
    off = abs(impulse(s,1.6*s,mode="echo",n=400)[0])/s
    print(f"s={s:3d} leading echo/s={main:.6e} off ratio={off/main:.5e}")
    if s == 168:
        ref = main
assert abs(ref/main-1)<.012 and off/main<.03 and main>1.e-6

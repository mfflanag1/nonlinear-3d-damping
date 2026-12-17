"""Physical Hamiltonian integrations versus the terminal material arc.
Local u=r-3, w. Synthetic test of the comparison, no Poisson equation.
"""
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.fft import fft, ifft, fftfreq

J = 0.5
tau = 2*np.pi
N = 2048
xi = tau*np.arange(N)/N
x, y = np.cos(xi), -np.sin(xi)
height = 0.12
v = y + height*x
I = (x*x+v*v)/2


def derivative(f):
    return ifft(1j*fftfreq(f.size, d=1/f.size)*fft(f)).real


def shifted_primitive(h):
    s, weights = np.polynomial.legendre.leggauss(24)
    z = y[:, None] + (h*x)[:, None]*(s+1)/2
    rad = x[:, None]**2+z*z
    eta_w = (rad/2-J)*x[:, None]/rad
    bracket = (eta_w @ weights)*h*x/2
    return h*x*x/2-bracket, max(abs(bracket))


S, box = shifted_primitive(height)
ratio = box/shifted_primitive(height/2)[1]
err = max(abs(derivative(S)-(I-J)*(v*derivative(x)-x*derivative(v))/(2*I)))
print(f"shift slope error={err:.2e}, vertical ratio={ratio:.5f}")
assert err < 5.e-11 and 3.7 < ratio < 4.4

# Translation loop with a moving anchor, then a twist, folding the oval.
d, c = 183., 14.0
rate = c+d*(I-J)
u1, w1 = x*np.cos(rate)+v*np.sin(rate), v*np.cos(rate)-x*np.sin(rate)
ok = np.ones(N, dtype=bool)
for s in np.linspace(0, tau, 501):
    a, b = .163*(1-np.cos(s)), .163*np.sin(s)
    rr = np.hypot(x+a, v+b)
    ok &= (rr > .78) & (rr < 1.33)
print(f"staying components={sum(ok & ~np.roll(ok,1))}, staying={ok.sum()}, exits={(~ok).sum()}")
assert sum(ok & ~np.roll(ok,1)) >= 2 and (~ok).any()
sample = np.arange(0, N, 19)

def integrate(segment, state, tf):
    def rhs(t, state):
        u, w, _, _ = state.reshape(4,-1)
        if segment == 0:
            a, b = .163*(1-np.cos(t)), .163*np.sin(t)
            da, db = b, .163*np.cos(t)
            du, dw = da+u*0, db+w*0
            H = da*w-db*u
        else:
            a = b = da = db = 0
            i = (u*u+w*w)/2
            speed = c+d*(i-J)
            du, dw = speed*w, -speed*u
            H = c*i+d*(i-J)**2/2
        dalpha = ((w-b)*(du-da)-(u-a)*(dw-db))/((u-a)**2+(w-b)**2)
        return np.concatenate((du,dw,w*du-H,dalpha))
    out = solve_ivp(rhs, [0,tf], state, method='DOP853', atol=1.e-14, rtol=1.e-13)
    assert out.success
    return out.y[:,-1]


start = np.concatenate([x[sample],v[sample],np.zeros(2*len(sample))])
z = integrate(1, integrate(0,start,tau),1.)
u, w, act, alpha = z.reshape(4,-1)
assert max(abs(u-u1[sample])) < 3.e-10
cost = S[sample]+act-J*alpha+(x[sample]*v[sample]-u*w)/2
# Direct terminal arc integration on the full folded material curve.
slope = (I-J)*(w1*derivative(u1)-u1*derivative(w1))/(u1*u1+w1*w1)
assert abs(np.mean(slope)) < 1.e-11
freq = fftfreq(N,d=1/N)
freq[0] = 1.
arc = ifft(fft(slope)/(1j*freq)).real
good = np.ptp(cost-arc[sample])
lost = np.ptp(cost+J*alpha-arc[sample])
wrap = np.ptp(cost+J*(alpha-np.angle(np.exp(1j*alpha)))-arc[sample])
print(f"arc error={good:.3e}, no winding={lost:.4f}, principal loss in periods={wrap/(tau*J):.5f}")
assert good < 1.e-9 and lost > 10 and wrap > 8.
turns = np.unwrap(np.angle(np.r_[u1-1j*w1, u1[0]-1j*w1[0]]))
assert abs(turns[-1]-turns[0]-tau) < 1.e-10 and np.min(np.diff(turns)) < 0
a = F(1,6)
assert 3*a==F(1,2) and 2+a/2 == F(25,12) and 3*(a-F(1,100)) < F(1,2)
print("PASS moving reference, short segments, degree, and clock exponents")

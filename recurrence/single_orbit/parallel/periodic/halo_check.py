"""Algebra and quadrature diagnostics for HALO.md and POWER.md, not a VP simulation."""
import os
if os.getpriority(os.PRIO_PROCESS, 0) < 10:
    raise SystemExit("niceness 10 or higher required")

import numpy as np


def anomaly(e, theta):
    u = theta
    for _ in range(12):
        u = u - (u - e*np.sin(u) - theta)/(1-e*np.cos(u))
    return u


def radius(a, e, theta):
    return a*(1-e*np.cos(anomaly(e,theta)))


# Finite-difference unit tangent metric, and a deliberately incorrect angle scale.
angles = np.linspace(-np.pi, np.pi, 101)
worst, wrong, inter = 0., 0., 0.
h = 2.e-6
for a in [.5, 1., 2.3]:
    for e in [.1, .45, .7]:
        for v in [1., .8, .3, 0.]:
            re = (radius(a,e+h,v*angles)-radius(a,e-h,v*angles))/(2*a*h)
            rt = (radius(a,e,v*(angles+h))-radius(a,e,v*(angles-h)))/(2*a*h*e)
            norm = np.sqrt(re**2+(1-e**2)*rt**2)
            inter = max(inter, norm.max())
            wrong = max(wrong, np.sqrt(re**2+rt**2).max())
            if v == 1.:
                worst = max(worst,abs(norm-1).max())
assert worst < 2.e-8 and inter < 1.+2.e-8 and wrong > 1.2
print(f"Kepler projection: unit error {worst:.3g}, intermediate max {inter:.9f}, wrong metric {wrong:.5f}")


# Differentiate a forced Kepler trajectory in physical variables and compare
# with the fast-time transformed vector field. No integration in fast time.
def chart(r,w,L):
    E = .5*(w*w+L/r**2)-1/r
    a = -.5/E
    e = np.sqrt(1-L/a)
    u = np.arctan2(r*w/np.sqrt(a),1-r/a)
    return np.array([-1.5*np.log(a),e,u-e*np.sin(u)])


def fast(t,r,w,L):
    x,e,theta = chart(r,w,L)
    tau = t*np.exp(x)
    return np.array([tau,x,e,theta-tau])


res, control = [], []
for t in [.5, 2., 12.]:
    for r,w,L in [(1.1,.24,.8), (1.7,-.22,.96), (.91,.12,1.16)]:
        F = .02*np.sin(t+r)
        drift = L/r**3-1/r**2+F
        du = (fast(t+h,r+h*w,w+h*drift,L)-fast(t-h,r-h*w,w-h*drift,L))/(2*h)
        tau, x, _, _ = fast(t,r,w,L)
        col = (chart(r,w+h,L)-chart(r,w-h,L))/(2*h)
        col[2] -= tau*col[0]
        pred = F*col/(np.exp(x)+tau*F*col[0])
        res.append(np.max(abs(pred-du[1:]/du[0])))
        control.append(np.max(abs(F*col/np.exp(x)-du[1:]/du[0])))
assert max(res) < 1.e-7 and max(control) > 1.e-3
print(f"Fast-time equation: error {max(res):.3g}, missing denominator correction {max(control):.3g}")


# Mixed angular determinant from numerical differentiation on genuine Kepler orbits.
def theta(r,L,a=1.):
    e = np.sqrt(1-L/a)
    u = np.arccos((1-r/a)/e)
    return u-e*np.sin(u)


r = np.linspace(.68,1.32,120)
L=.72
d=2.e-5
fd=(theta(r+d,L+d)-theta(r+d,L-d)-theta(r-d,L+d)+theta(r-d,L-d))/(4*d*d)
y=-1+2/r-L/r**2
pred=1/(2*r**2*y**1.5)
rel=max(abs(fd/pred-1))
assert rel<2.e-5 and pred.min()>0
print(f"Mixed angle derivative: relative error {rel:.3g}")


# Sine transform on the entire moving radial interval by midpoint quadrature.
# The control repeats one angular-momentum column, eliminating transversality.
r=np.linspace(.2,1.8,900,endpoint=False)+.8/900
L=np.linspace(.45,.94,500,endpoint=False)+.245/500
e=np.sqrt(1-L)
u=np.arccos(np.clip((1-r[:,None])/e,-1,1))
ph=u-e*np.sin(u)
good,bad=[],[]
for m in [16,32,64,128]:
    matrix=np.sqrt((1.6/900)*(.49/500))*np.sin(m*ph)
    good.append(np.sqrt(np.linalg.eigvalsh(matrix.T@matrix)[-1]))
    bad.append(np.sqrt(len(L))*np.linalg.norm(matrix[:,250]))
assert good[-1] < .6*good[0] and bad[-1] > .8*bad[0]
print("Angular operator: "+" ".join(f"{z:.5f}" for z in good))
print("Repeated-column control: "+" ".join(f"{z:.5f}" for z in bad))


# Dyadic resonance budget with and without the extra half powers from angular integration.
m=np.arange(1,150001,dtype=float)
def bound(z,p):
    return z*z*np.sum(np.exp(-z/m)*m**(-p))
z=np.array([8.,32.,128.,512.])
sums=np.array([bound(a,3) for a in z])
without=np.array([bound(a,2) for a in z])
assert sums.max()<1.01 and without[-1]>40*without[0]
print(f"Echo budget: max {sums.max():.6f}, no angular gain growth {without[-1]/without[0]:.2f}")

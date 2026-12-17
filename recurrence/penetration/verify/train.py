"""Independent orbit orientation quadrature and finite-width train.
The spatial test is an apocenter bump times a traceless matrix field.
This computes the transported source, not a nonlinear N-body realization.
"""
import numpy as np
from scipy.special import roots_legendre
pi=np.pi

# Resolve the distribution of a fixed vertical axis in a random orbit frame.
z,w=roots_legendre(10)
t=np.arange(24)*2*pi/24
X=np.sqrt(1-z[:,None]**2)*np.cos(t)
Y=np.sqrt(1-z[:,None]**2)*np.sin(t)
D=X*X-Y*Y
S=2*X*Y
def sphere(f): return np.sum(w[:,None]*f)/48
assert abs(sphere(1+D/2)-1)<1.e-13
e=.44
s,v=roots_legendre(220)
# Kepler eccentric anomaly, physical time weighting.
u=np.pi*(1+s)
r=(1-e*np.cos(u))/(1-e)
co=(np.cos(u)-e)/(1-e*np.cos(u))
si=np.sqrt(1-e*e)*np.sin(u)/(1-e*np.cos(u))
c1=c2=ref=0.
for i in range(len(r)):
    test=(3*(X*co[i]+Y*si[i])**2-1)/2
    a=v[i]/2*(1-e*np.cos(u[i]))*np.exp(-((r[i]-r.max())/.13)**2)
    c1+=a*sphere(test*(1+D/2))
    c2+=a*sphere(test*(1+S/2))
    ref+=a*(co[i]**2-si[i]**2)/10
assert c1>.01 and abs(c1-ref)<1e-12 and abs(c2)<1e-12
print(f'outer {c1:.7f} tensor error {abs(c1-ref):.2e} sine {abs(c2):.2e}')
# Average over q, including the width of the band. Compare a fixed fractional width.
x,w=roots_legendre(401)
w*=np.exp(-1/(1-x*x))
w/=sum(w)
for power in (4.1,5.,6.42):
    for n in [4,16,64]:
        s=2*pi*np.arange(n)+.04
        def spread(width):
            freq=(1+width*x)**power
            def reading(t): return np.cos(t[:,None]*freq)@w
            return reading(s)-reading(s+pi/2)
        good=spread(.002/n)
        wide=spread(.04)
        print(f'alpha {power:.2f} N {n} minimum difference {min(good):.5f} last wide {abs(wide[-1]):.5f}')
        assert min(good)>.92 and abs(wide[-1])<.8
print('PASS rotation integration, lag witness and dephasing in a broad band')

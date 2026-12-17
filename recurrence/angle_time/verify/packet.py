"""Oscillatory launch measurement before feedback. The signals here stream
in the true frozen star. Compute orbit Fourier coefficients by shooting
and compare with the frequency-strip limit. No nonlinear field solver."""
from osc import Model
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
import numpy as np

M=Model(1.5)
m=2
a=.41
c0=6.2
def coeff(c):
    E=M.Eder(a,c)[0]
    assert E<M.e0
    T,g=M.period(a,c,True)
    w=2*np.pi/T
    def rhs(t,y):
        return 2*y[1],2*E-M.P(y[0]).item()
    sol=solve_ivp(rhs,[0,T],[a,0],method="DOP853",t_eval=T*np.arange(256)/256,
                  rtol=3e-12,atol=1e-14)
    assert sol.success
    V=np.exp(-sol.y[0]/2)
    q=np.fft.fft(V)[m]/256
    # phase volume per unit inner turn and dc, omitting fixed factors
    J=T*(2*E-M.P(a))*(M.P(c)-2*E)/(2*(c-a))
    return m*w,-m*w*g[1]/T,q.real*J
z,d,amp=coeff(c0)
y,wt=leggauss(22)
L=4.
p=wt*np.exp(-1/(1-y**2))
limit=1j*amp/abs(d)*np.sum(p/(y-1j*L))
assert abs(limit)>.01
print(f"resonant frequency {z:.8f}  derivative {d:.8f}  predicted {limit.real:.8f}")
good=[]
bad=[]
print("S    rescaled launch    relative error   detuned")
for S in [64,256,1024,4096]:
    # Taylor-predicted shell in c. The orbit integrals use the actual frequency.
    data=np.array([coeff(c0+t/(S*d)) for t in y])
    r=data[:,0]
    def measure(x):
        return 1j/abs(d)*np.dot(p*data[:,2],1/(S*(r-x)-1j*L)+1/(S*(-r-x)-1j*L))
    good.append(abs(measure(z)/limit-1))
    bad.append(abs(measure(z+.13)/limit))
    print(f"{S:4d}  {measure(z):.7f} {good[-1]:.3e} {bad[-1]:.3e}")
assert good[-1]<1e-3 and good[-1]<good[0]/20 and bad[-1]<.02
print("PASS nonzero stellar packet coefficient with a fixed-frequency detuning control")

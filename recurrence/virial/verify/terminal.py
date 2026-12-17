"""Time direction in the terminal equation. One radial orbit and a
smooth decaying primitive, integrated directly using real velocities.
Compare the damped advancing convolution with both spectral signs."""
import numpy as np
from scipy.integrate import solve_ivp
from osc import Model

m=Model(1.6,.012)
a,c=.31,5.2
T=m.period(a,c,True)[0]
E=m.Eder(a,c)[0]
n=2048
omega=2*np.pi/T
def rec(t,v):
    return [2*v[1],2*E-m.P(v[0]).item()]
sol=solve_ivp(rec,(0,T),[a,0],method="DOP853",rtol=3e-12,
              atol=2e-14,dense_output=True)
assert sol.success
s,u=sol.sol(T*np.arange(n)/n)
V=1/(1+s)
B=-2*u/(1+s)**2
G=np.fft.fft(V)/n
modes=np.fft.fftfreq(n)*n*omega
assert abs(np.mean(V*B))<1e-9
# kernel of C S(-t) J acting on the derivative V' and tested by V'
j=np.fft.fft(B)/n
kernel=np.fft.ifft(n*j*G.conjugate())
assert abs(kernel[97]-np.mean(np.roll(B,-97)*V))<1e-12
time=T*np.arange(n)/n
err=[]
wrong=[]
for a,b in [(.9,.08),(1.,.012),(1.94,.033),(2.12,.044)]:
    z=a*omega-1j*b
    # evaluate at t=0 on the half-line against exp(-izt), sum periods
    direct=-T*np.mean(np.exp(-1j*z*time)*kernel)/(1-np.exp(-1j*z*T))
    prediction=np.sum(modes*abs(G)**2/(modes-z))
    bad=np.sum(modes*abs(G)**2/(modes-z.conjugate()))
    e=abs(prediction-direct)/abs(direct)
    e1=abs(bad-direct)/abs(direct)
    err.append(e)
    wrong.append(e1)
    print(f"lambda/Om {a:.2f} beta {b:.3f} direct={direct:.8g} relative={e:.2g} opposite={e1:.4g}")
assert max(err)<4e-5 and min(wrong)>.05
print("PASS final-time sign and lower boundary against a forward real-orbit integral")

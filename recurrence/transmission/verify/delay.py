"""Two plane senses recover a translated one-sided coefficient after folding.
Fourier integration discards a shrinking band around zero. The incorrect
one-sense reconstruction leaves a bias even though the hole contracts.
"""
import numpy as np

u=np.linspace(-18.,18.,12001)
du=u[1]-u[0]
t=np.linspace(-1.,0,401)
dt=t[1]-t[0]
chi=np.sin(np.pi*t)**6
phi=.471
A=chi*np.exp(-1.4j*t)
# Unit convention uses a band variable in cycles/T.
phase=np.exp(2j*np.pi*np.outer(u,t))
direct=dt*(A@chi)
k=phase.conj()@chi*dt
a=phase@A*dt
for shift in (0.,-1.25,-28.):
    c=a*np.exp(2j*np.pi*u*shift)
    C=c-np.exp(-4j*phi)*np.conj(c)
    mult=k*np.exp(-2j*np.pi*u*shift)
    allfreq=du*(C@mult)
    wrong=du*(C[u>0]@mult[u>0])
    print('shift %6.2f   full error %.3e   one sense %.6f' %
          (shift,abs(allfreq-direct),abs(wrong-direct)))
    assert abs(allfreq-direct)<1e-10
    assert abs(wrong-direct)>.012
    err=[]
    for hole in (.2,.05,.01):
        keep=abs(u)>hole
        err.append(abs(du*(C[keep]@mult[keep])-direct))
    print('  hole losses '+' '.join('%.4e'%v for v in err))
    assert err[-1]<.01
print('PASS one-sided recovery at displaced windows and wrong-plane control')

"""Recover E(I,j) by inverting radial phase area along two shrinking rays.
Both have the same harmonic energy, but different fourth-order shifts."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from orbits import Star
w=1/np.sqrt(3.)
def energy(s,N,J,t):
    j=t*J
    target=.5*t*(N-J)
    r0=np.sqrt(j/w)
    def gap(e):
        def p2(r): return 2*(e-(1+s.U(r)))-(j/r)**2
        assert p2(r0)>0
        a=brentq(p2,.01*r0,r0)
        b=brentq(p2,r0,10.*r0)
        def f(x):
            r=a+(b-a)*np.sin(x)**2
            return np.sqrt(max(0.,p2(r)))*(b-a)*np.sin(2*x)
        area=quad(f,0,np.pi/2,epsabs=1.e-15)[0]/np.pi
        return area-target
    return brentq(gap,.93*t*w*N,1.05*t*w*N,xtol=1.e-15)
for k in [1.04,1.5,2.1,3.47]:
    star=Star(k)
    b4=-star.n/120.
    values=[]
    for J in [.18,.75]:
        expected=b4*(3-J**2)/(2*w*w)
        data=[]
        for t in [.008,.004,.002]:
            e=energy(star,1.,J,t)
            data.append((e-t*w)/t**2)
        ext=2*data[-1]-data[-2]
        assert abs(ext-expected)<3e-5
        values.append(ext)
        print('k %.2f j %.2f expected %.6g extrapolated %.6g'%(k,J,expected,ext))
    assert abs(values[0]-values[1])>.01
    E=-.71
    pos=star.passage(E,.028)
    neg=star.passage(E,-.028)
    assert abs(pos[1]+neg[1])<1.e-10 and abs(pos[1]-neg[1])>.001
print('PASS equal harmonic actions separate at the next order and signed precession reverses.')

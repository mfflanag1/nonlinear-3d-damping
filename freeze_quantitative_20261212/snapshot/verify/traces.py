"""Test the trace of smooth even and odd data by direct Cartesian propagation.
The highest magnetic components use both velocity and position. No radial
amplitude formula for the nonzero-j trajectory is used."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from star import Star


def check(k,e):
    g=Star(k)
    x,w=roots_legendre(144)
    apo=brentq(lambda r:g.ym(r)[0]-e,0,g.R)
    s=(x+1)/2
    r=apo*(1-s*s)
    speed=np.sqrt(2*(g.ym(r)[0]-e))
    dt=w*apo*s/speed
    T0=2*dt.sum()
    for m in (2,4,6):
        # Reference moment along the radial orbit, with initial velocity on +y.
        radial=(1j**m)*np.sum(dt*speed**m)/dt.sum()
        assert abs(radial)>.01
        samples=[]
        for fraction in (.08,.04,.02,.01,.005):
            j=fraction*g.jc(e)[1]
            a,b=g.roots(e,j)
            z=np.array([np.sqrt(a),0.,0.,0.,j/np.sqrt(a),0.])
            T,angle=g.orbit(e,j)
            flow=g.traj(z,T,False,True)
            end=flow(T)
            # The velocity direction after a period is more stable than the
            # location near the center. Reconstruct its apsidal advance.
            sweep=np.arctan2(-end[3],end[4])%(2*np.pi)
            assert abs(sweep-angle)<2.e-6
            state=flow(T*s)
            X=state[0]+1j*state[1]
            V=state[3]+1j*state[4]
            phase=np.exp(-1j*m*(sweep-np.pi)*s)
            even=np.sum(w*phase*V**m)/2
            odd=np.sum(w*phase*X*(V**(m-1))*(1+abs(X)**2))/2
            # Odd moment has a nontrivial integrand on both radial branches.
            absolute=np.sum(w*abs(X*V**(m-1))*(1+abs(X)**2))/2
            assert absolute>1.e-4
            samples.append((abs(even/radial-1),abs(odd)/absolute,abs(T/T0-1)))
        v=np.array(samples)
        assert np.all(v[-1]<.1*v[0]), (m,v)
        assert v[-1,0]<.001 and v[-1,1]<.04 and v[-1,2]<.0005
        print('k, e, m, relative even error, odd fraction, period error',
              k,e,m,*[float(x) for x in v[-1]])
        print('odd fractions on five descending j values',v[:,1])


if __name__=='__main__':
    for k,e in [(1.25,.28),(1.5,.26),(2.5,.17)]:
        check(k,e)
    print('PASS direct velocity-dependent radial traces on finite samples.')

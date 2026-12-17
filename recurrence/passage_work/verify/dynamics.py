"""Use actual moving particles in a smooth prescribed force pulse.
The test is Hamiltonian but the prescribed extra field is not self-consistent.
"""
import numpy as np
from scipy.integrate import solve_ivp
from orbits import Orbit

def measure(k,d):
    model=Orbit(k,2.3*d)
    E0 = model.u0+.46
    ell = .78*d*d
    omega = model.freq(E0,ell)
    amin,_ = model.turns(E0,ell)
    def rhs(t,Y,apply):
        x,y,vx,vy,W = Y
        r = np.hypot(x,y)
        # Field of size d on radius d, displaced towards the outgoing leg.
        b = r*np.exp(-.5*((t-1.05*d)/d)**2-.18*(r/d)**2)
        fac = (-model.slope(r)+apply*b)/r
        return vx,vy,x*fac,y*fac,b*(vx*x+vy*y)/r
    def flow(args,t1,t2,apply,**kw):
        sol = solve_ivp(lambda t,y:rhs(t,y,apply),(t1,t2),args,
                        method="DOP853",rtol=2.e-12,atol=5.e-15,**kw)
        assert sol.success
        return sol
    center = [amin,0.,0.,np.sqrt(ell)/amin,0.]
    before = flow(center,0.,-8*d,0).y[:,-1]
    before[4] = 0.
    reference = flow(before,-8*d,10*d,0)
    pulse = flow(before,-8*d,10*d,1,max_step=.22*d)
    x,y,vx,vy,W = pulse.y[:,-1]
    gain = model.pot(np.hypot(x,y))+.5*(vx*vx+vy*vy)-E0
    assert abs((x*vy-y*vx)**2/ell-1)<1.e-9
    assert abs(gain-W)<1.e-10 and gain>.1*d*d
    assert abs(reference.y[4,-1]/gain-1)<.01
    # Measure two pericenters in Cartesian time. Compare with the frozen
    # energy after the pulse and with the original frequency.
    def inner(t,Y):
        return np.dot(Y[:2],Y[2:4])
    inner.direction = 1.
    after = flow(pulse.y[:,-1],10*d,5*np.pi/omega,0,events=inner)
    assert len(after.t_events[0])==2
    new = 2*np.pi/np.diff(after.t_events[0])[0]
    theory = model.freq(E0+gain,ell)
    drift = (omega-new)/(d*d)
    print(f"k={k:.1f} d={d:.6f} work/d^2={gain/d**2:.6f} phase/d at 1/d={drift:.6f}",
          f"frequency error={abs(theory-new):.2e} old={abs(omega-new):.2e}")
    assert abs(theory-new)<1.e-8 and .04<drift<4.
    return drift

for k in (1.2,2.6):
    out = [measure(k,2.**-q) for q in (5,6,7)]
    assert max(out)/min(out)<1.05
print("PASS Cartesian work, angular momentum, shifted period and no-drift control")

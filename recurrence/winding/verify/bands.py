"""Two separated frequency bands against an escaping radial tracer.
The outside tracer has positive energy. Integrate unwrapped pair angles
and compare to independently timed Cartesian apses in the frozen star.
"""
from radialclock import Star, np, solve_ivp, brentq, solve

def run(k):
    star=Star(k)
    J=.4
    from scipy.interpolate import CubicSpline
    grid=np.linspace(0.,1.,10001)
    mass=CubicSpline(grid,-star.R*grid**2*star.sol(star.R*grid)[1]/star.g)
    def acc(r):
        m=1. if r>=1 else mass(r)
        return (J**2-r*m)/r**3
    rc=brentq(acc,.001,.999)
    def W(r): return float(star.U(r))+J**2/(2*r*r)
    assert W(rc)<-1.
    def trace(r,w):
        def rhs(t,y):return y[1],acc(y[0])
        out=solve_ivp(rhs,(0.,T),[r,w],t_eval=ts,method='DOP853',
                      rtol=2e-10,atol=3.e-12)
        assert out.success
        return out.y[0]+1j*out.y[1]
    def lifted(points):
        changes=np.angle(points[1:]*points[:-1].conj())
        assert abs(changes).max()<.8
        return changes.sum()
    T=110.
    ts=np.linspace(0.,T,440001)
    far=trace(2.,1.2)
    assert W(2.)+1.2**2/2>0 and far[-1].real>65.
    def band(E,advance):
        freq,_=solve(star,J,E,0.)
        # Start at apocenter, or take the opposite end of the diameter.
        r=brentq(lambda x:W(x)-E,*((.001,rc) if advance else (rc,10.)))
        q=trace(r,0.)
        diff=lifted(far-q)-lifted(rc-q)
        assert abs(lifted(far-q)-lifted(far-rc))<2*np.pi
        assert abs(lifted(rc-q)+T*freq)<2*np.pi
        return diff,freq
    a,u=band(-.46,False)
    b,v=band(-.29,False)
    c,_=band(-.46,True)
    # Even after allowing an arbitrary common orientation change,
    # at least one band must detect half the pair discrepancy.
    gap=abs(a-b)/2
    control=abs(a-c)/2
    print('k %.2f far %.4f gap %.5f period estimate %.5f equal-energy %.5f'%(
        k,far[-1].real,gap,T*abs(u-v)/2,control))
    assert gap>14 and control<3 and abs(gap-T*abs(u-v)/2)<2*np.pi
for k in (1.2,2.,3.):
    run(k)
print('PASS separated exterior bands detect differential winding even with an escaping probe, equal energies fail')

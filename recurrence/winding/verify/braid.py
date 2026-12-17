"""Relative angles from independent time and material parameters on an actual polytrope.
Integrate three tracers in time. Separately advect a short arc joining the outer two.
"""
from radialclock import Star,np,solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

def delta(z):
    angles=np.angle(z[1:]*z[:-1].conj())
    assert np.max(abs(angles))<1.5
    return angles.sum()

def experiment(k):
    star=Star(k)
    radii=np.linspace(.1,4.,6000)
    J=.35
    f=CubicSpline(radii,star.sol(radii)[1]+J**2/radii**3)
    center=brentq(f,.45,1.1)
    a,b=1.32,2.6
    q=center+.03
    def acc(t,r):
        assert r.min()>.10 and r.max()<4
        return f(r)+.00006*np.sin(t*.314)*r
    def rhs(t,X):return np.r_[X[3:],acc(t,X[:3])]
    t=np.linspace(0.,176.,4401)
    three=solve_ivp(rhs,(0.,176.),[a,b,q,0.,0.,0.],t_eval=t,method='DOP853',
                    rtol=2.e-11,atol=1.e-13)
    assert three.success
    z=three.y[:3]+1j*three.y[3:]
    angle=delta(z[1]-z[2])-delta(z[0]-z[2])
    # Advance a fine material segment using a symplectic second order method.
    # A short initial transverse excursion is included to test both coordinates.
    n=2049
    r=np.linspace(a,b,n)
    w=.012*np.sin(np.linspace(0.,np.pi,n))
    path0=delta(r+1j*w-q)
    h=.01
    w+=.5*h*acc(0.,r)
    for m in range(17600):
        r+=h*w
        w+=h*acc((m+1)*h,r)
    w-=.5*h*acc(176.,r)
    arc=r+1j*w
    change=delta(arc-z[2,-1])-path0
    direct=np.angle((arc[-1]-z[2,-1])/(arc[0]-z[2,-1]))-path0
    tangents=np.diff(arc)
    # Lower bound the minimum by a grid with the length times angular mesh subtracted.
    mesh=np.pi/1024
    variation=min(abs((tangents*np.exp(1j*s)).real).sum()
                  for s in mesh*np.arange(1024))-mesh*abs(tangents).sum()
    print('k %.1f time %.6f arc %.6f principal %.6f variation lower %.4f'%(
           k,angle,change,direct,variation))
    assert abs(angle-change)<.06 and abs(angle-direct)>10 and variation>3.
    # A stationary harmonic oscillator gives no growing relative increment.
    z0=np.array([a,b,q])-center
    stiff=solve_ivp(lambda t,X:np.r_[X[3:],-X[:3]],(0.,176.),np.r_[z0,0.,0.,0.],
                    t_eval=t,method='DOP853',rtol=1.e-10,atol=1.e-12)
    za=stiff.y[:3]+1j*stiff.y[3:]
    assert abs(delta(za[1]-za[2])-delta(za[0]-za[2]))<1.e-7
for k in (1.3,2.,2.9):
    experiment(k)
print('PASS two paths to lifted rotation, a principal branch misses turns and a harmonic well has no shear')

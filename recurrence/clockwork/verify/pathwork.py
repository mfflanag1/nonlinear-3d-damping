"""Two independent ways to measure work on a stellar orbit.
Direct quadrature in time along the ODE and a radial two-leg harmonic test.
"""
from periods import Orbit,solve_ivp,np,roots_legendre,brentq
def trial(k,l):
    star=Orbit(k)
    E=star.e0-.43
    p,a,b=star.cycle(E,l)
    freq=2*np.pi/p
    def ode(t,z):
        s,d=z
        return 2*d,2*E-star.radial(s)
    sol=solve_ivp(ode,[0,p+.01],[a*a,0.],rtol=2.e-12,atol=4.e-14,
                  method='DOP853',dense_output=True,max_step=p/74)
    assert sol.success
    # Radial field F= r*(a smooth temporal polynomial), over many periods.
    y,w=roots_legendre(250)
    time=(1+y)*p/2
    s,d=sol.sol(time)
    wave=lambda t,x:np.exp(-x*.14)*(np.sin(freq*t+.2)+.81*np.cos(2*freq*t)+.31)
    direct=(w/2)@(d*wave(time,s))
    # For each radius solve for *one* crossing time by a scalar root.
    # The return time follows by reflection. Integrate in r, no radial speed.
    phi=(1+y)*np.pi/2
    r=a+(b-a)*np.sin(phi/2)**2
    dr=w*(b-a)*np.pi/4*np.sin(phi)
    out=np.array([brentq(lambda x:sol.sol(x)[0]-q*q,0,p/2) for q in r])
    coeff=lambda r2,n:np.exp(-r2*.14)*(.5j*np.exp(-.2j) if n==1 else .405)
    val=0
    alt=0
    for n in [1,2]:
        f=r*coeff(r*r,n)
        val+=2*np.real((dr*f)@(np.exp(-1j*n*freq*out)-np.exp(1j*n*freq*out)))/p
        alt+=2*np.real((dr*f)@(np.exp(-1j*n*freq*out)+np.exp(1j*n*freq*out)))/p
    error=abs(direct-val)
    print('k %.2f j %.5g work %.7g error %.3g add legs %.4g'%(k,np.sqrt(l),direct,error,abs(direct-alt)))
    assert error<3.e-7 and abs(direct-alt)>.08 and direct>.05
for k in (1.13,2.5,3.1):
    for l in (0.,1.e-6,.36**2):trial(k,l)
print('PASS radial two-leg measurement equals time work, adding return and outward legs fails')

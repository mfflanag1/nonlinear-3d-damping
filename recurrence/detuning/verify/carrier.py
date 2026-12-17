"""Moving resonance test for the forced transport lemma in Kepler frequency units."""
import numpy as np
from scipy.integrate import solve_ivp
def O(E): return (-2*E)**1.5
def run(lam,speed):
    # E_c = E_0 + a*lambda*t and y=(E-E_c)/sqrt(lambda).
    # Integrate through a large number of local periods. Record
    # the actual angular source integral independently of energy.
    root=lam**.5
    q,p=np.meshgrid(np.linspace(-.05,.05,8),np.linspace(-.08,.08,9))
    p=p.ravel()
    q=q.ravel()+np.arcsin(.22)
    def flow(r,Z):
        phi,y,g=np.split(Z,3)
        s=np.sin(phi)
        Ec=-.312+speed*root*r
        return np.r_[(O(Ec+root*y)-O(Ec))/root,s-speed,s]
    end=48.
    sol=solve_ivp(flow,(0.,end),np.r_[q,p,p*0],atol=1.e-11,rtol=2.e-11,method='DOP853',
                  t_eval=np.linspace(0,end,201))
    assert sol.success
    phi,y,g=np.split(sol.y,3)
    assert np.max(abs(y[:,-1]-p+speed*end-g[:,-1]))<1.e-8
    # Lebesgue phase volume of the rectangle divided by the circle length.
    volume=.1*.16*root/(2*np.pi)
    return np.min(g[:,-1])/end, np.sqrt(volume*np.mean((g[:,-1]/end)**2)),np.max(abs(phi))
for lam in (1.e-8,1.e-10,1.e-12):
    gain,mass,dist=run(lam,.22)
    fail,err,drift=run(lam,0.)
    print(f'lambda {lam:.1e} mean-source minimum {gain:.6f} norm / lambda^1/4 {mass/lam**.25:.6f} fixed carrier ratio {err/mass:.4f}')
    assert gain>.20 and dist<.5 and abs(mass/lam**.25-.22*np.sqrt(.016/(2*np.pi)))<.0003 and err/mass<.04
print('PASS trapped tube and integrated source scale, fixed carrier fails')

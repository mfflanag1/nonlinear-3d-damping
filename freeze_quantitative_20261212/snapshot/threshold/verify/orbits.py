"""Stress the folded slow curve against Cartesian propagation.
This uses actual Lane-Emden stars. No interval enclosure is claimed.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'verify'))
from star import Star
from scipy.optimize import brentq
from scipy.special import roots_legendre
import numpy as np


def require(cond, data):
    if not cond:
        raise ArithmeticError(data)


def from_edge(g, energy):
    """Compute the radial shape without an angular small difference."""
    e=1-energy
    r=brentq(lambda r:g.ym(r)[0]-e,0,g.R)
    phi,w=roots_legendre(100)
    s=(r*np.sin((1+phi)*np.pi/4))**2
    Q=2*(g.ym(np.sqrt(s))[0]-e)/(r*r-s)
    Q0=2*energy/(r*r)
    return np.sqrt(energy)*np.sum(w*(Q**(-.5)-Q0**(-.5))/s)/(w@Q**(-.5))


def period_sweep(g,e,j):
    a,b=g.roots(e,j)
    phi=(g.nodes+1)*np.pi/2
    s=a+(b-a)*np.sin(phi/2)**2
    ya=g.ym(np.sqrt(a))[0]
    Y=g.ym(np.sqrt(s))[0]
    Q0=2*(ya-e)/b
    D=2*((Y-ya)/(s-a)+(ya-e)/b)/(b-s)
    Q=Q0+s*D
    if np.any(Q<=0):raise ArithmeticError('Q')
    H=-np.pi/2*(g.wt@(D/(np.sqrt(Q*Q0)*(np.sqrt(Q)+np.sqrt(Q0)))))
    return (np.pi/2)*(g.wt@Q**(-.5)),np.pi+j*H


def orbit(g, energy, sigma):
    e=1-energy
    guess=sigma*np.sqrt(energy)/(2*from_edge(g,energy))
    def error(j):
        T,A=period_sweep(g,e,j)
        return 2*(A-np.pi)/T-sigma
    j=brentq(error,.65*guess,1.4*guess,xtol=1e-14)
    r,b=np.sqrt(g.roots(e,j))
    T,A=period_sweep(g,e,j)
    return r,b,j,T


def direct(g,u,sigma):
    r,b,j,T=orbit(g,u,sigma)
    sol=g.traj(np.array([r,0.,0.,0.,j/r,0.]),T,False,True)
    state=sol(T)
    vel_sweep=np.arctan2(-state[3],state[4])%(2*np.pi)
    mismatch=abs(2*(vel_sweep-np.pi)/T-sigma)/sigma
    require(mismatch<4.e-5, ('return',mismatch))
    require(abs(np.linalg.norm(sol(T/2)[:3])-b)<2.e-7, 'outer radius')
    # Compare a full trajectory integral of a solid harmonic with the
    # real outgoing-arc formula from the supplement. On the latter
    # branch reconstruct the sweep backwards from apocenter.
    x,w=roots_legendre(144)
    state=sol(T*(x+1)/2)
    C=state[0]+1j*state[1]
    q=np.sum(w*C**2*np.exp(-1j*sigma*T*(x+1)/2))/2
    require(abs(q.imag)<5.e-7,'reflection')
    z,v=roots_legendre(118)
    phi=(z+1)*np.pi/2
    def sq(f):
        s=r*r+(b*b-r*r)*np.sin(f/2)**2
        ym=g.ym(np.sqrt(s.ravel()))[0].reshape(s.shape)
        # At a nested node within 1e-8 of the outer root the numerator
        # is cancellation dominated. Use its l'Hopital limit there.
        hit=b*b-s<1.e-8*(b*b-r*r)
        gap=np.where(hit,1.,b*b-s)
        Q=(2*s*(ym+u-1)-j*j)/((s-r*r)*gap)
        Q[hit]=(g.ym(b)[1]/b-j*j/(b*b))/(b*b-r*r)
        require(np.all(Q>0), 'turning kernel')
        return s,Q
    s,Q=sq(phi)
    phi2=phi[:,None]+(np.pi-phi[:,None])*(z+1)/2
    # Use the radial variable for the smooth part and the tangent
    # substitution for the singular leading 1/s term.
    s2,Q2=sq(phi2)
    R=1/np.sqrt(Q2)
    a0=r*b/j
    remainder=(np.pi-phi)/2*((j*(R-a0)/s2-sigma*R/2)@v)
    main=np.pi-2*np.arctan2(b*np.sin(phi/2),r*np.cos(phi/2))
    phase=np.pi-main-remainder
    estimate=(np.pi/(2*T))*np.sum(v*s*np.cos(phase)/np.sqrt(Q))
    err=abs(q.real-estimate)/(1+abs(q.real))
    print('energy, relative slow-rate error, scaled cosine test error',u,mismatch,err)
    require(err<5.e-5,err)


for k in (1.05,1.5,2.5,3.12):
    g=Star(k)
    g.nodes,g.wt=roots_legendre(160)
    us=np.linspace(.075,.96,61)
    values=np.array([from_edge(g,u) for u in us])
    peak=np.argmax(values)
    require(0<peak<len(us)-1 and np.min(np.diff(values[:peak+1]))>0 and
            np.max(np.diff(values[peak:]))<0,'edge shape')
    sigma=.002
    radii=np.array([orbit(g,u,sigma)[:2] for u in us])
    i=np.argmin(radii[:,0])
    require(abs(i-peak)<=1 and np.all(np.diff(radii[:,1])>0),'finite frequency')
    require(np.max(np.diff(radii[:i+1,0]))<0 and np.min(np.diff(radii[i:,0]))>0,'fold')
    rhs=1/(8*values**2)
    require(np.max(abs(radii[:,0]**2/(sigma**2*rhs)-1))<.02,'edge discrepancy')
    print('k, edge peak, sampled minimizer, worst relative squared-radius discrepancy',
          k,us[peak],us[i],np.max(abs(radii[:,0]**2/(sigma**2*rhs)-1)))
    # Find two noncircular energies giving the same pericenter at the same sigma.
    radius=np.sqrt(radii[i,0]*min(radii[0,0],radii[-1,0]))
    fun=lambda u:orbit(g,u,sigma)[0]-radius
    low=brentq(fun,us[0],us[i],xtol=1.e-9)
    high=brentq(fun,us[i],us[-1],xtol=1.e-9)
    c1,c2=orbit(g,low,sigma),orbit(g,high,sigma)
    print('paired energies, common peri and distinct apos',low,high,radius,c1[1],c2[1])
    require(abs(c1[0]-c2[0])/radius<1.e-5 and c2[1]>1.1*c1[1],'pair')
    direct(g,low,sigma)
    direct(g,high,sigma)
print('PASS sampled folds, both paired branches and independent time integrals')


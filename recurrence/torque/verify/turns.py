"""Stellar orbits crossing the reference radius. Work in R=M=1 units."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq

class Star:
    def __init__(self,k):
        n=self.n=k+1.5
        def eq(r,Y):
            return Y[1],-2*Y[1]/r-max(0.,Y[0])**n
        def edge(r,Y):
            return Y[0]
        edge.terminal=True
        sol=solve_ivp(eq,(1.e-7,4000),[1-1.e-14/6,-1.e-7/3],
            events=edge,method='DOP853',rtol=4.e-14,atol=2.e-16,dense_output=True)
        assert sol.success
        self.R=R=sol.t_events[0][0]
        self.g=g=-R*sol.y[1,-1]
        self.c=R**2*g**(n-1)
        self.sol=sol.sol
    def U(self,r):
        r=np.asarray(r)
        return np.where(r>=1,-1/np.maximum(1.,r),-1-self.sol(np.minimum(r,1)*self.R)[0]/self.g)
    def j(self,E,r):
        return r*np.sqrt(2*(E-self.U(r)))
    def orbit(self,E,j,count=172):
        def gap(r):
            return 2*r*r*(E-self.U(r))-j*j
        assert gap(1)>0
        a=brentq(gap,1.e-8,1.,xtol=1e-15)
        b=brentq(gap,1.,-1/E,xtol=1e-15)
        x,w=roots_legendre(count)
        ang=(1+x)*np.pi/4
        r=a+(b-a)*np.sin(ang)**2
        weight=w*(np.pi/2)*(b-a)*np.sin(2*ang)/np.sqrt(gap(r))
        return np.array([weight@r,weight@(j/r)])

from scipy.special import beta
def defect(star,E,d):
    n=star.n
    p=1-d
    c=star.c
    # y=(U(1)-U)/d and missing mass divided by c*d^(n+1).
    def edge(s,Y):
        r=1-d*s
        return (1-c*d**(n+1)*Y[1])/r**2, r*r*max(Y[0],0.)**n
    shell=solve_ivp(edge,(0.,1.),[0.,0.],rtol=2e-13,atol=1e-15,dense_output=True,method='DOP853')
    j2=2*p*p*(E+1+d*shell.y[0,-1])
    def cross(t,Y): return np.linalg.norm(Y[:2])-1
    cross.terminal=True
    def path(t,Y):
        x,v=Y[:2],Y[2:4]
        r=np.linalg.norm(x)
        u=max(0.,(1-r)/d)
        q=shell.sol(u)[1]
        m=1-c*d**(n+1)*q
        return np.r_[v,-x*m/r**3,q*np.sqrt(j2)*np.array([x[1],-x[0]])/r**3]
    y0=[p,0.,0.,np.sqrt(j2)/p,0.,0.]
    tr=solve_ivp(path,(0.,10.),y0,rtol=6.e-14,atol=1.e-16,events=cross,method='DOP853')
    assert len(tr.t_events[0])==1
    ax,ay=tr.y[-2:,-1]*c*d**(n+1)
    return -2*np.arctan2(ay,j2/p-1+ax)

def kappa(star,E):
    # At fixed E, inner-turn derivative at contact is j/eccentricity.
    e=1+2*E
    H=2*np.pi*(-2*E)**(-1.5)
    c=star.c/(star.n+1)/e*np.sqrt(2*(1+e)/e)*beta(.5,star.n+2)
    return (c/H)**(1/(star.n+1.5))*np.sqrt(1+e)/e

if __name__=='__main__':
    for k in (1.09,2.,3.33):
        star=Star(k)
        for E in (-.35,-.29):
            h=1.e-4
            H=2*np.pi*(-2*E)**(-1.5)
            q=(defect(star,E,h)/H)**(1/(k+3))
            direct=q/(star.j(E,1)-star.j(E,1-h))
            ratio=direct/kappa(star,E)
            assert abs(ratio-1)<.003
            print(f'k={k:.2f} E={E:.2f} kappa {kappa(star,E):.5f} path ratio {ratio:.6f}')
    # Coarea near the inner turn using signed Kepler depth as an equivalent coordinate.
    # Fix transverse speed in a small box. Solve for radial speed at strip boundaries.
    y=np.linspace(1.136,1.19,110)
    t,w=roots_legendre(80)
    def strip(r,h):
        lo,hi=[],[]
        for p in [1+h,1-h]:
            lo.append(np.sqrt(np.maximum(0.,(r*y/p)**2-2/p-2*star.U(r)-y**2)))
        v0,v1=lo
        v=v0[:,None]+(v1-v0)[:,None]*(1+t)*.5
        E=.5*(v**2+y[:,None]**2)+star.U(r)
        J=r*y[:,None]
        p=J**2/(1+np.sqrt(1+2*E*J**2))
        grad=np.hypot(v,y[:,None]*(1-r*r/p**2))/abs(-1/p**2+J**2/p**3)
        assert np.all(v1>=v0)
        return np.mean(y*(v1-v0)*(grad@w)*.5)/h,np.mean(y*(v1-v0))/h
    bad=[]
    for h in [1e-3,1e-5,1e-7]:
        q=[strip(1+t*h,h) for t in (-.8,0.,.4,1.2,3.,8.)]
        good=max(v[0] for v in q)
        bad.append(q[1][1])
        print(f'width {h:.1e} weighted max {good:.5f} missing gradient {bad[-1]:.4f}')
        assert 2<good<3
    assert bad[-1]>90*bad[0]
    print('PASS Lane-Emden precession normalization, weighted velocity strips and divergent control')

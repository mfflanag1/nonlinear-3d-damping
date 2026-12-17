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

if __name__=='__main__':
    for k in [1.04,1.5,2.27,3.18]:
        star=Star(k)
        for E,r in [(-.82,.12),(-.49,.39),(-.32,.57),(-.14,.73)]:
            j=star.j(E,r)
            def diff(u):
                de=(star.orbit(E+u,j)-star.orbit(E-u,j))/(2*u)
                dj=(star.orbit(E,j+u)-star.orbit(E,j-u))/(2*u)
                return np.stack([de,dj],axis=1)
            a=diff(4.e-5)
            b=diff(2.e-5)
            err=abs(a-b).max()/np.linalg.norm(a)
            defect=abs(a[0,1]+a[1,0])
            H,advance=star.orbit(E,j)
            jac=-2*np.pi*np.linalg.det(a)/H**3
            print(f'k {k:.2f} E {E:.2f} H_E {a[0,0]:.4f} Delta_j {a[1,1]:.4g} det {jac:.4g} residual {defect:.2e} vacuum error {2*np.pi-advance:.3g}')
            assert min(a[0,0],a[1,1],-jac)>0 and err<3e-5 and defect<1e-4
            assert 2*np.pi-advance>1.e-6
    print('PASS penetrating energy and angular derivatives, mixed derivatives and false Kepler law')

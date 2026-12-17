"""Small angular momenta, including flights through the Lane-Emden edge."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

pi=np.pi


class Star:
    def __init__(self,k):
        self.k=k
        def rhs(r,z):
            return z[1],3.*max(1.-z[0],0.)**(k+1.5)-2*z[1]/r
        def edge(r,z):
            return 1.-z[0]
        edge.terminal=True
        sol=solve_ivp(rhs,[1.e-8,300.],[5.e-17,1.e-8],dense_output=True,events=edge,
                      method='DOP853',rtol=3.e-14,atol=1.e-15)
        self.R=R=sol.t_events[0][0]
        self.M=R*R*sol.y[1,-1]
        self.esc=1+self.M/R
        r=np.linspace(0,R,max(16000,int(R*4500)))
        self.phi=CubicSpline(r,sol.sol(r)[0],bc_type=((1,0.),(1,self.M/R**2)))

    def W(self,x,d=0):
        r=np.asarray(x)
        ext=np.maximum(self.R,r)
        vac=self.M/ext**2 if d else self.esc-self.M/ext
        return np.where(r<=self.R,self.phi(r,d),vac)

    def periods(self,E,j,n=72):
        def gap(s):
            return 2*s*(E-self.W(np.sqrt(s)))-j*j
        # A positive interior sample. These test orbits all have small j.
        lo=E
        top=max(self.R,self.M/(self.esc-E))
        assert gap(lo)>0
        a=brentq(gap,0.,lo,xtol=2.e-18)
        b=brentq(gap,lo,top**2*1.01,xtol=1.e-15)
        z,w=roots_legendre(n)
        s=a+(b-a)*np.sin(pi*(z+1)/4)**2
        h=np.sqrt((s-a)*(b-s)/gap(s))
        H=pi*.5*(w@h)
        i0=np.sqrt(a*b)/j if j else np.sqrt(b/(2*E))
        B=pi*.5*(w@((h-i0)/s))
        return H,B,a,b

    def direct(self,E,j):
        def V(r):
            return self.W(r)+.5*(j/r)**2-E
        p=brentq(V,1.e-10,np.sqrt(E),xtol=1.e-16)
        def field(t,z):
            r=np.linalg.norm(z[:2])
            acc=self.phi(r,1)/r if r<self.R else self.M/r**3
            return np.r_[z[2:],-acc*z[:2]]
        def inside(t,z):
            return np.dot(z[:2],z[2:])
        inside.direction=1
        inside.terminal=2
        sol=solve_ivp(field,[0.,2.e4],[p,0.,0.,j/p],method='DOP853',
                      events=inside,rtol=1.e-12,atol=2.e-14)
        x,y,u,v=sol.y_events[0][1]
        return sol.t_events[0][1],np.arctan2(-y,-x)/j,np.hypot(v+j/p,u)


def main():
    for k in [1.08,1.5,2.9]:
        star=Star(k)
        print(f"k {k:.2f}, stellar radius {star.R:.6f}, escape {star.esc:.7f}")
        for E in (.012,.52,.95,1+.10*(star.esc-1)):
            j=.04*E
            H,B,a,b=star.periods(E,j)
            t,s,ctrl=star.direct(E,j)
            def nu(e): return pi/star.periods(e,j)[0]
            d=min(.00005,.001*(star.esc-E))
            rate=(nu(E-d)-nu(E+d))/(2*d)
            err=max(abs(t/H-1),abs(s-B))
            print(f"E {E:.6f}, nu {pi/H:.6f}, B {B:.5f}, -nu_E {rate:.5f}, "
                  f"flight error {err:.1e}, uncorrected rotation {abs(j*s):.1e}")
            assert rate>.02 and err<2.e-6 and abs(j*s)>1.e-5 and ctrl>1.e-6
    print("PASS stellar frequencies and angular subtraction against Cartesian flights")


if __name__=='__main__':
    main()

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


def chart(star,E,d):
    j=star.j(E,1-d)
    H,De=star.orbit(E,j,88)
    shift=defect(star,E,d)
    return (shift/H)**(1/(star.n+1.5)),H,De,j
def true_path(star,E,d):
    q,H,De,j=chart(star,E,d)
    # Solve real time Newton motion in the plane and track the eccentricity vector.
    def rhs(t,Y):
        a=np.linalg.norm(Y[:2])
        m=1 if a>=1 else -star.R*a*a*star.sol(star.R*a)[1]/star.g
        return np.r_[Y[2:],-m*Y[:2]/a**3]
    sol=solve_ivp(rhs,(0.,H),[1-d,0.,0.,j/(1-d)],rtol=3.e-13,
                   atol=2.e-15,dense_output=True,method='DOP853')
    assert sol.success
    th=np.r_[0.,np.geomspace(1.e-6,.15,50)]
    pos=sol.sol(H*th/(2*np.pi))[:2]
    end=sol.y[:2,-1]
    return q,H,pos,np.arctan2(end[1],end[0])
if __name__=='__main__':
    for k in (1.06,2.,3.36):
        star=Star(k)
        E=-.294
        q,H,_,angle=true_path(star,E,.31)
        _,_,De,j=chart(star,E,.31)
        expected=H*q**(k+3)
        print(f'k {k:.2f} angle defect {expected:.6e} direct error {abs(angle+expected):.2e} integral error {abs(2*np.pi-De-expected):.2e}')
        assert max(abs(angle+expected),abs(2*np.pi-De-expected))<3.e-8
        assert abs(angle-expected)>expected>1.e-7
        for d in (.05,.0125,.003125):
            q,H,Z,_=true_path(star,E,d)
            def shifted(E1):
                depth=brentq(lambda r: chart(star,E1,r)[0]-q,.85*d,1.15*d,xtol=1.e-12)
                return true_path(star,E1,depth)
            eps=3.e-5
            p,m=shifted(E+eps),shifted(E-eps)
            twist=np.pi*(1/p[1]-1/m[1])/eps
            grad=np.linalg.norm((p[2]-m[2])/(2*eps),axis=0)
            turn=grad[0]
            fixedj=star.j(E,1-d)
            def inner(E1):
                return brentq(lambda p:star.j(E1,p)-fixedj,.80,1.)
            wrong=abs(inner(E+eps)-inner(E-eps))/(2*eps)
            W=grad/np.sqrt(q+abs(np.linalg.norm(Z,axis=0)-1))
            print(f'   d {d:.6f} dE Omega {twist:.5f} position at turn {turn:.5f} weighted max {max(W):.4f} fixed j {wrong:.4f}')
            assert -2.8<twist< -1.8 and max(W)<80 and turn<10*d and wrong>1.
        assert wrong>25*turn
    print('PASS Lane-Emden Kepler-vector sign, twisting frequency and fixed-q versus fixed-j derivatives')

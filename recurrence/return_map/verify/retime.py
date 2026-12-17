"""Compare phase-retimed derivatives to fixed physical-time variational ODEs."""
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from osc import Model

class Lift:
    def __init__(self,k):
        self.h=h=Model(k)
        self.e0=h.e0
        def crit(r):
            U,m,_=h.star.values(r)
            return 2*(h.e0-U)-m/r
        self.c=brentq(crit,.001,h.star.R)**2
        self.m=2*self.c*(h.e0-h.star.values(np.sqrt(self.c))[0])
    def F(self,s):
        return 2*self.e0*s-self.h.B(s)
    def X(self,s):
        return np.sign(s-self.c)*np.sqrt(self.m-self.F(s))
    def S(self,x,u,v):
        return brentq(lambda s:self.X(s)-x,min(1.e-8,.5*u),min(v+1.,self.h.star.R**2))
    def q(self,s):
        return 2*self.X(s)/(self.h.P(s)-2*self.e0)
    def point(self,u,v,f):
        lo,hi=self.X(u),self.X(v)
        a,d=(hi+lo)/2,(hi-lo)/2
        s=self.S(a+d*np.cos(f),u,v)
        E=self.h.Eder(u,v)[0]
        L=2*E*u-self.h.B(u)
        p=-np.sign(np.sin(f))*np.sqrt(max(0.,2*E*s-L-self.h.B(s)))
        z=np.arcsin(self.X(s)/np.sqrt(self.m))
        return np.array([s,p,E,L,z])
    def lag(self,u,v,phi,adv):
        # Integrate the clock directly away from endpoints, replacing full cycles
        # by the independently shot turning time.
        n=int(adv/(2*np.pi))
        rem=adv-2*np.pi*n
        T,_=self.h.period(u,v)
        d=(self.X(v)-self.X(u))/2
        z,w=leggauss(36)
        t=0.
        if rem>0:
            t1,t2=phi,phi+rem
            for a,b in zip(np.linspace(t1,t2,5)[:-1],np.linspace(t1,t2,5)[1:]):
                th=.5*(a+b)+.5*(b-a)*z
                vals=[]
                for f in th:
                    s,p=self.point(u,v,f)[:2]
                    vals.append(-d*np.sin(f)*self.q(s)/(2*p))
                t+=.5*(b-a)*np.dot(w,vals)
        return n*T+t
    def test(self,u,v,f,adv):
        X,Y=self.point(u,v,f),self.point(u,v,f+adv)
        s,p,E,L,z=X
        xm,xp=self.X(u),self.X(v)
        rho,beta=(xp+xm)/2,(xp-xm)/2
        A2=2*(self.e0-E)*(v-u)**2/(4*(u+v))
        C2=self.m-rho**2-A2
        D2=C2-beta**2
        c=beta*np.cos(f)
        H=np.sqrt(self.F(s))
        drho=(A2-rho*c)/H
        dbeta=(D2*np.cos(f)-rho*beta)/H
        dphi=-C2*np.sin(f)/(H*beta)
        du,dv=self.q(u)*(drho-dbeta),self.q(v)*(drho+dbeta)
        def both(e):
            j,l,k=u+du*e,v+dv*e,f+e*dphi
            return np.r_[self.point(j,l,k),self.point(j,l,k+adv),self.lag(j,l,k,adv)]
        eps=3e-5
        J=(both(-2*eps)-8*both(-eps)+8*both(eps)-both(2*eps))/(12*eps)
        dur=self.lag(u,v,f,adv)
        _,R,M=self.h.shoot(s,p,E,dur,False,True)
        assert max(abs(R-Y[:2]))<1.e-6
        g=self.q(Y[0])*np.sqrt(self.F(Y[0]))
        frozen=M[0]@J[:3]/g
        retimed=frozen+2*Y[1]*J[-1]/g
        ci=beta*np.cos(f+adv)
        target=(A2-rho*(c+ci)+D2*np.cos(adv)+beta**2*np.sin(f)*np.sin(f+adv))/(H*np.sqrt(self.F(Y[0])))
        assert abs(J[4]-1)<1e-6 and abs(J[9])<=1+1e-6
        assert abs(J[9]-target)<1e-6 and abs(retimed-target)<.002, (retimed,target,J)
        return target,frozen,abs(retimed-target)
if __name__=='__main__':
    for k in (1.01,1.5,2.5,3.45):
        lift=Lift(k)
        z=[]
        for u,v,f,adv in [(1.13,5.17,.41,.84),(.07,12.15,2.7,1.62),(1.31,8.2,4.57,2.22)]:
            for j in (0,3,17):
                z.append(lift.test(u,v,f,adv+2*np.pi*j))
        a,b,c=np.abs(z).T
        print(f"k={k:.2f} retimed max={max(a):.6f} fixed-delay max={max(b):.3f} ODE error={max(c):.2g}")
        assert max(b)>2 and max(a)<1

"""Independent stellar calculation in central depth units. No network or project solver."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp, simpson
from scipy.special import roots_jacobi, roots_legendre, beta
from scipy.optimize import brentq
pi=np.pi
class Primary:
    def __init__(self,k,nr=640,nv=110,ns=360):
        self.k=k
        self.n=n=k+1.5
        self.amp=1/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
        def poiss(r,z):
            U,M=z
            return (M/(r*r),r*r*max(0.,1-U)**n)
        def stop(r,z):
            return z[0]-1
        stop.terminal=True
        h=1.e-6
        sol=solve_ivp(poiss,(h,3000),(h*h/6,h**3/3),
                         method='DOP853',dense_output=True,events=stop,
                         atol=2.e-15,rtol=8.e-14)
        assert sol.status==1
        self.R=R=sol.t[-1]
        self.M=M=sol.y[1,-1]
        self.e=-M/R
        self.r=r=np.linspace(0,1.2*R,nr+1)
        self.V=V=sol.sol(np.clip(r,h,R))[0]
        V[0]=0.
        V[r>R]=1+M/R-M/r[r>R]
        x,w=roots_jacobi(70,.5,1.5)
        self.y=(1+x)/2
        self.wy=w/8
        self.conv=16*pi*pi*2**1.5/6
        x,w=roots_legendre(nv)
        self.z,self.w=(x+1)/2,w/2
        self.ts=np.linspace(0,1+min(.02,.08*M/R),ns+1)
        self.pref=self.cbrt(V)
        self.iref=CubicSpline(self.pref,self.ts)
    def cbrt(self,V):
        # Integration in potential, with both endpoint powers absorbed in the weights.
        assert np.all(np.diff(V)>0) and self.ts[-1]<V[-1]
        inv=CubicSpline(V,self.r**2)
        S=self.ts[1:,None]*self.y
        val=(inv(S)/S)**1.5@self.wy
        return np.r_[0.,self.ts[1:]*(self.conv*val)**(1/3)]
    def pull(self,V):
        return CubicSpline(self.ts,self.iref(self.cbrt(V)))
    def law(self,t,q):
        out=np.maximum(1-t,0)**self.k
        for u,m in zip(q,(.48,.68,.87)):
            if u:
                a=(t-m)/.075
                ok=abs(a)<1
                out[ok]+=u*np.exp(1-1/(1-a[ok]**2))
        return self.amp*out
    def volume_raw(self,V,t):
        # Separate direct quadrature in radius for a threshold displacement test.
        root=brentq(lambda r:CubicSpline(self.r,V)(r)-t,0,self.r[-1])
        x,w=roots_legendre(210)
        z=(1+x)/2
        r=root*(1-z*z)
        kin=np.maximum(t-CubicSpline(self.r,V)(r),0.)
        return 2*self.conv*root*(w@(z*r*r*kin**1.5))
    def step(self,V,q,full=False,freeze=False):
        r=self.r
        pull=self.pull(V)
        edge=1. if freeze else brentq(lambda t:pull(t)-1.,.97,self.ts[-1])
        vmax=np.sqrt(2*np.maximum(edge-V,0.))[:,None]
        v=vmax*self.z
        E=V[:,None]+.5*v*v
        t=E if freeze else pull(np.minimum(edge,E))
        F=self.law(t,q)
        assert np.min(F)>-1.e-13
        W=4*pi*v*v*vmax*self.w
        rho=(W*F).sum(axis=1)
        def cum(g):
            return CubicSpline(r,g).antiderivative()(r)
        M=cum(4*pi*r*r*rho)
        phi=cum(4*pi*r*rho)
        phi[1:]-=M[1:]/r[1:]
        if not full:
            return phi
        kinetic=(W*.5*v*v*F).sum(axis=1)
        # True Newton pair energy via the cumulative mass, not the virial shortcut.
        H=simpson(4*pi*(r*r*kinetic-M*r*rho),x=r)
        powers=[simpson(4*pi*r*r*(W*F**p).sum(axis=1),x=r)
                for p in (2.,1+1/self.k)]
        return np.array([M[-1],H,*powers])
    def solve(self,q,freeze=False):
        V=self.V.copy()
        ys=[];gs=[]
        for j in range(50):
            Z=self.step(V,q,freeze=freeze)
            G=Z-V
            if max(abs(G))<1.e-12:
                return V,self.step(V,q,True,freeze)
            ys.append(Z);gs.append(G)
            if len(gs)>6:
                ys.pop(0);gs.pop(0)
            if len(gs)>1:
                DG=np.array(gs[:-1])-G
                a=np.linalg.lstsq(DG.T,-G,rcond=1.e-10)[0]
                V=Z+a@(np.array(ys[:-1])-Z)
            else:
                V=Z
        raise AssertionError('primary iteration')
    def control_matrix(self):
        # Direct integration in unperturbed velocity and radius, unprojected input.
        r,V=self.r,self.V
        vmax=np.sqrt(2*np.maximum(1-V,0.))[:,None]
        v=vmax*self.z
        W=4*pi*v*v*vmax*self.w
        t=V[:,None]+.5*v*v
        F=self.law(t,[])
        U=self.e-1
        p=1+1/self.k
        A=[]
        for b in np.eye(3):
            f=self.law(t,b)-F
            A.append([simpson(4*pi*r*r*(W*f*w).sum(axis=1),x=r)
                      for w in (1,t+U,2*F,p*F**(p-1))])
        return np.array(A).T

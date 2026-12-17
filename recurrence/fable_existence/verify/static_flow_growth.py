"""Lemma on the static flow: for a smooth spherical potential with nonnegative density the derivative of the flow grows subexponentially (linearly is seen),
also when the centre is empty or the density vanishes there. CONTROL: a repulsive core (negative density), whose rest point at the centre is unstable, so growth is exponential.
The rest point at the centre and 17 random orbits, one half with energy close to the central value, one third nearly radial."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import CubicSpline
r=np.linspace(0,12,24001); bump=lambda x:np.where(abs(x)<1,np.exp(1-1/np.maximum(1-x*x,1e-300)),0.)
def pot(rho):
    m=cumulative_trapezoid(4*np.pi*r**2*rho,r,initial=0); g=np.zeros_like(r); g[1:]=m[1:]/r[1:]**2; dg=np.zeros_like(r); dg[1:]=4*np.pi*rho[1:]-2*g[1:]/r[1:]; dg[0]=4*np.pi/3*rho[0]
    U=cumulative_trapezoid(g,r,initial=0); return CubicSpline(r,g),CubicSpline(r,dg),CubicSpline(r,U-U[-1]-m[-1]/r[-1]),m[-1]
T=(25,50,100,200)
for name,rho in (("empty centre r<0.5",.2*bump((r-1.25)/.75)),("density ~ r^2 at the centre",.1*r**2*bump(r/2)),("CONTROL repulsive core",.2*bump((r-1.25)/.75)-.15*bump(r))):
    g,dg,U,M=pot(rho); rng=np.random.default_rng(3); top=float(U(0)); Em=float(U(2.2)); lo=min(top,float(U(r[(r<2.2)]).min())); worst=np.zeros(len(T))
    def rhs(t,y):
        x=y[:3]; D=y[6:].reshape(6,6); R=np.sqrt(x@x); n=x/max(R,1e-300); q=g(R)/R if R>1e-9 else dg(0.); H=q*np.eye(3)+(dg(R)-q)*np.outer(n,n); return np.concatenate([y[3:6],-q*x,D[3:].ravel(),(-H@D[:3]).ravel()])
    for k in range(18):
        E=top+(Em-top)*(1e-4+rng.random()**(3 if k%2 else 1)); rr=2.2*rng.random()
        while float(U(rr))>=E: rr*=.8
        a=np.pi/2*rng.random()*(1 if k%3 else 1e-3); sp=np.sqrt(2*(E-float(U(rr))))
        z=[rr,0,0,sp*np.cos(a),sp*np.sin(a),0] if k else [0.]*6
        s=solve_ivp(rhs,(0,T[-1]),np.concatenate([z,np.eye(6).ravel()]),t_eval=T,rtol=1e-8,atol=1e-10,method='DOP853'); worst=np.maximum(worst,[np.linalg.norm(c[6:].reshape(6,6),2) for c in s.y.T])
    print(f"{name}: sup |D Phi_s| at s={T}: "+" ".join(f"{w:.2e}" for w in worst)+"   local powers "+" ".join(f"{q:.2f}" for q in np.diff(np.log(worst))/np.log(2)))

"""l=2 continuum of the isotropic star: frequencies |n Om_r + m Om_phi|, m in {0,+-2}, over all occupied orbits E<=E0.
Lowest branches: b1 = 2Om_phi-Om_r (0 for radial orbits, so the continuum starts at 0: no mode can lie below it);
b2 = 2(Om_r-Om_phi); b3 = Om_r; b4 = 2Om_phi.  A mode outside the continuum needs an interior gap max b1 < min(b2,b3,b4).
(First version of this script omitted b2.  That was an error; it is corrected here.)  Code units U=-theta, E0=0. Floating point screen only."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def star(n):
    f=lambda x,y:[y[1],-max(y[0],0.)**n-2*y[1]/x]
    s=solve_ivp(f,[1e-6,400],[1-1e-12/6,-1e-6/3],events=[lambda x,y:y[0]],rtol=1e-11,atol=1e-13,dense_output=True,max_step=.5)
    return s.sol,s.t_events[0][0]
gx,gw=np.polynomial.legendre.leggauss(400); wq=(gx+1)*np.pi/2; ww=gw*np.pi/2
def freqs(sol,X,E,L,rc):
    g=lambda r:2*(sol(r)[0]+E)-L*L/r**2
    a=brentq(g,L/np.sqrt(2*(1+E))*(1-1e-9) if 1+E>0 else 1e-9,rc) ; hi=X*(1+0) ; b=brentq(g,rc,hi) if g(hi)<0 else hi
    q=(a+b)/2-(b-a)/2*np.cos(wq); v=np.sqrt(np.maximum(g(q),1e-300)); J=(b-a)/2*np.sin(wq)*ww
    T=2*np.sum(J/v); return 2*np.pi/T, 2*np.sum(L/q**2*J/v)/T
print("   k     max b1     min b2     min b3     min b4   interior gap (max b1, min others)")
for k in (1.05,1.1,1.25,1.5,1.6,1.75,2.0,2.5,3.0,3.4):
    n=k+1.5; sol,X=star(n); r=np.linspace(2e-3,X*(1-1e-9),6001); t,d=sol(r); Ec=-t-0.5*r*d; occ=Ec<0
    rc=r[occ]; Om=np.sqrt(-d[occ]/rc); kap=np.sqrt(np.maximum(t[occ],0)**n-d[occ]/rc); Lc=Om*rc**2; Ecc=Ec[occ]
    B=[[2*Om-kap],[2*(kap-Om)],[kap],[2*Om]]
    for E in np.concatenate([-np.geomspace(1e-6,0.9,14)]):           # generic orbits on an (E, L/L_c) grid
        i=np.argmin(abs(Ecc-E)); 
        for x in (.02,.05,.1,.2,.35,.5,.65,.8,.9,.97):
            L=x*Lc[i]
            try: o,p=freqs(sol,X,E,L,rc[i])
            except ValueError: continue
            for j,b in enumerate((2*p-o,2*(o-p),o,2*p)): B[j].append(np.array([b]))
    b=[np.concatenate(q) for q in B]; mx=b[0].max(); mn=[q.min() for q in b[1:]]
    print(f"{k:5.2f} {mx:10.6f} {mn[0]:10.6f} {mn[1]:10.6f} {mn[2]:10.6f}   {'yes' if mx<min(mn) else 'no'}  ({mx:.4f},{min(mn):.4f})")

"""Section 8 of the paper: every orbit of the polytrope f_0 has radial frequency >= sqrt(M_0/R_0^3), so the star and the connecting matter
have no orbit at or below the frequency of a shell outside the star. Lane-Emden star of index n=k+3/2, units xi.
Also checks the identity -dY_1/dsigma = 4 pi rho + m/r^3. Control: a potential with a hollow center (mean density not decreasing) violates the bound."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
xg,wg=np.polynomial.legendre.leggauss(200); u=np.pi/2*(xg+1); wu=np.pi/2*wg
def freq(U,E,L,R):                                  # radial frequency from turning points of 2(E-U)-L^2/r^2
    g=lambda r:2*(E-U(r))*r*r-L*L; r=np.linspace(1e-6,R,4001); v=g(r); i=np.nonzero(v>0)[0]
    if len(i)<3: return None
    lo=brentq(g,r[i[0]-1],r[i[0]]) if i[0]>0 else 0.; hi=brentq(g,r[i[-1]],r[i[-1]+1]) if i[-1]<4000 else R
    s=(lo*lo+hi*hi)/2-(hi*hi-lo*lo)/2*np.cos(u); ds=(hi*hi-lo*lo)/2*np.sin(u)
    return np.pi/np.sum(wu*ds/(2*np.sqrt(np.maximum(g(np.sqrt(s)),1e-300))))
def star(n):
    f=lambda x,y:[y[1],-max(y[0],0)**n-2*y[1]/x]; e=lambda x,y:y[0]; e.terminal=True
    s=solve_ivp(f,[1e-4,900],[1-1e-8/6,-1e-4/3],rtol=1e-11,atol=1e-13,events=e,dense_output=True); R=s.t_events[0][0]
    return (lambda r:-s.sol(np.maximum(r,1e-4))[0]),R,-R*R*s.sol(R)[1],s
for k in (1.05,1.5,2.0,2.5,3.0,3.4):
    U,R,M,s=star(k+1.5); b=np.sqrt(M/R**3); lo=9.; cnt=0
    for E in -1+np.linspace(0.02,1.,40):
        r=np.linspace(1e-3,R,2000); Lm=np.sqrt(max(np.max(2*(E-U(r))*r*r),0))
        for q in np.linspace(0.02,0.995,30):
            w=freq(U,min(E,-1e-12),q*Lm,R)
            if w: lo=min(lo,w/b); cnt+=1
    r=np.linspace(.05,.95,7)*R; h=1e-4; Y=lambda S:-4*U(np.sqrt(S))-2*np.sqrt(S)*(-s.sol(np.sqrt(S))[1]); S=r*r
    err=np.max(abs(-(Y(S+h)-Y(S-h))/(2*h)-(np.maximum(s.sol(r)[0],0)**(k+1.5)-s.sol(r)[1]/r)))
    print(f"k={k}: {cnt} orbits, min Omega/sqrt(M/R^3) = {lo:.4f}, identity error {err:.1e}")
U=lambda r:np.where(r<.8,0.,(r-.8)**2*40.)-40*.04; w=freq(U,-1.59,0.02,1.0)   # hollow: flat potential inside 0.8
print(f"control, hollow center: Omega/sqrt(M/R^3) = {w/np.sqrt(2*40*.2):.4f}")

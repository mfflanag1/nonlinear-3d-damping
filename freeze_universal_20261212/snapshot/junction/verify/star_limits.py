"""Independent stellar checks of matched turns and scaled kernels."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'verify'))
from star import Star
from scipy.optimize import brentq
import numpy as np
def check(ok,msg):
    if not ok:raise ArithmeticError(msg)
def rate(g,a,b):
    ya,yb=g.ym(np.sqrt([a,b]))[0]
    e=(b*yb-a*ya)/(b-a)
    J=2*a*(ya-e)
    phi=(g.nodes+1)*np.pi/2
    s=a+(b-a)*np.sin(phi/2)**2
    Y=g.ym(np.sqrt(s))[0]
    Q0=2*(ya-e)/b
    D=2*((Y-ya)/(s-a)+(ya-e)/b)/(b-s)
    Q=Q0+s*D
    check(np.min(Q)>0,'Q')
    h=-(g.wt@(D/(np.sqrt(Q*Q0)*(np.sqrt(Q)+np.sqrt(Q0)))))/(g.wt@Q**(-.5))
    return np.sqrt(J)*h,1-e
def edge(g,u):
    b=brentq(lambda x:g.ym(x)[0]-1+u,0,g.R)**2
    return edge_coeff(g,u,b)
def edge_coeff(g,u,b):
    phi=(g.nodes+1)*np.pi/2
    s=b*np.sin(phi/2)**2
    Q=2*(g.ym(np.sqrt(s))[0]-1+u)/(b-s)
    return (g.wt@((Q**(-.5)-np.sqrt(b/(2*u)))/s))/(g.wt@Q**(-.5))
def check_cut(g,B):
    a=B/16.
    sig=2*rate(g,a,B)[0]
    y=brentq(lambda b:4*rate(g,a,b)[0]-sig,.16*B,.4*B,xtol=2e-14)
    r=brentq(lambda z:4*rate(g,z,B)[0]-sig,.12*a,.45*a,xtol=2e-14)
    return y/B,r/a
def inner(g,alpha,m,jrel):
    e=1-alpha
    j=g.jc(e)[1]*jrel
    T=g.orbit(e,j)[0]
    sig=m*rate(g,*g.roots(e,j))[0]
    a,b=g.roots(e,j)
    # Integrate Cartesian motion from the outer turn. The test angle is
    # in this frame and never uses a small difference of large sweeps.
    sol=g.traj(np.array([np.sqrt(b),0.,0.,0.,j/np.sqrt(b),0.]),T,False,True)
    F=np.sqrt(2*alpha)*edge(g,alpha)
    errs=[]
    for ratio in [.19,.42,.7,.87]:
        r=sig/(m*F*ratio)
        check(np.sqrt(a)<r<np.sqrt(b),'scaled radius')
        tau=brentq(lambda t:np.linalg.norm(sol(t)[:2])-r,0.,T/2)
        x,y=sol(tau)[:2]
        actual=np.cos(m*np.arctan2(y,x)-sig*tau)/np.sqrt(2*(g.ym(r)[0]-e)-j*j/r**2)
        limit=np.cos(m*np.arcsin(ratio))/np.sqrt(2*alpha*(1-ratio**2))
        errs.append(abs(actual-limit)*np.sqrt(2*alpha))
    return max(errs)
def cone(g,s,larger):
    # Fix the circular squared radius of one label and solve for the
    # opposite endpoint in the other label with that same frequency.
    r=np.sqrt(s)
    Y,M=g.ym(r)
    p=g.g*r**3*Y**g.n/M
    hcirc=(2*np.pi/np.sqrt(1+p)-np.pi)/(2*np.pi*np.sqrt(r**3/(M*(1+p))))
    if larger:
        x=brentq(lambda v:rate(g,v,s)[0]-.5*hcirc,.15*s,.4*s,xtol=2.e-15)
        a,b=x,s
    else:
        x=brentq(lambda v:rate(g,s,v)[0]-2*hcirc,2.5*s,5.5*s,xtol=2.e-15)
        a,b=s,x
    ya,yb=g.ym(np.sqrt([a,b]))[0]
    e=(b*yb-a*ya)/(b-a)
    j=np.sqrt(2*a*(ya-e))
    return j/g.jc(e)[1]
for k in [1.05,1.5,2.5,3.12]:
    g=Star(k)
    cuts=np.array([check_cut(g,v*3/g.g) for v in [.04,.01,.0025]])
    print('k',k,'matched b/B and a4/a2',np.round(cuts,7).tolist())
    check(np.max(abs(cuts[-1]-.25))<.001,'turn ratio')
    check(np.max(abs(cuts[-1]-.25))<.15*np.max(abs(cuts[0]-.25)),'convergence')
    con=np.array([[cone(g,v*3/g.g,b) for b in (True,False)] for v in [.02,.005,.00125]])
    print('j/jc at the two limiting cuts',np.round(con,7).tolist())
    check(np.max(abs(con[-1]-.8))<.004 and np.max(abs(con[-1]-.8))<.2*np.max(abs(con[0]-.8)),'circular')
    for m in (2,4,6):
        err=[max(inner(g,a,m,j) for a in [.23,.55,.82]) for j in [.008,.004,.002]]
        print('m',m,'worst scaled errors',np.round(err,8).tolist())
        check(err[-1]<.0015 and err[-1]<.16*err[0],('convergence',err))
print('PASS stellar turn matching and the Cartesian shrinking-radius kernel for three longitudes')

"""Signed action response on two separated radial annuli.
Quadrature conventions from slow/verify/planes.py. No nonlinear evolution.
"""


import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq
from scipy.special import eval_jacobi
pi=np.pi

def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2

def star(k):
    N=k+1.5
    def eq(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**N]
    def stop(r,y):return y[0]
    stop.terminal=True
    e=1.e-6
    sol=solve_ivp(eq,(e,150),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=np.linspace(0,R,32001)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[0]=1.
    return R,CubicSpline(grid,vals)

def bump(t):
    return 0. if abs(t)>=1 else np.exp(1.-1./(1.-t*t))

def solve(k,R,Y,n,dim):
    N=k+1.5
    norm=1/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
    orders=np.arange(dim)
    def basis(r):
        return (r/R)[:,None]**2*eval_jacobi(orders,0,4,(2*r/R-1)[:,None])
    r,wr=gauss(160,0,R)
    B=basis(r)
    der=2*B/r[:,None]+(2/R)*(r/R)[:,None]**2*(orders+5)/2*eval_jacobi(
        np.maximum(0,orders-1),1,5,(2*r/R-1)[:,None])*(orders>0)
    def gram(x,w):return x.T@(w[:,None]*x)
    # Unit surface L2 harmonic. Exterior decaying tail u(R)*(R/r)^3.
    field=(gram(der,r*r*wr)+6*gram(B,wr)+3*R*np.ones((dim,dim)))/(4*pi)
    response=gram(B,wr*r*r*N*Y(r)**(N-1)/(4*pi))
    en,we=gauss(n,0,1)
    frac,wf=gauss(n,0,1)
    theta,wtheta=gauss(64,0,pi)
    rows=[]
    for e,de in zip(en,we):
        rc=brentq(lambda r:Y(r)+r*Y(r,1)/2-e,0,R,xtol=2.e-14)
        jc2=-rc**3*Y(rc,1)
        for l,dl in zip(frac,wf):
            j2=jc2*l
            def turn(x):return 2*x*x*(Y(x)-e)-j2
            rp=brentq(turn,0,rc,xtol=2.e-14)
            ra=brentq(turn,rc,R,xtol=2.e-14)
            rad=(rp+ra)/2-(ra-rp)*np.cos(theta)/2
            dt=wtheta*(ra-rp)*np.sin(theta)*rad/np.sqrt(turn(rad))
            Tr=dt.sum()
            mean=dt@basis(rad)/Tr
            mu=4*pi*pi*Tr*de*dl*jc2
            p=k*norm*e**(k-1)
            wp=norm*bump((rp-.96)/.62)*bump((ra-.96)/.62)*bump((l-.89)/.109)
            wm=norm*bump((rp-2.56)/.81)*bump((ra-2.56)/.81)*bump((l-.93)/.069)
            wp*=bump((e-.70)/.299)
            wm*=bump((e-.18)/.179)
            advance=dt@(np.sqrt(j2)/rad**2)
            rows.append([mu,p,wp,wm,np.sqrt(j2),advance,*mean])
    rows=np.array(rows)
    mu,p,wp,wm,j,adv=rows[:,:6].T
    avg=rows[:,6:]
    assert abs((p@mu)/(wr@(N*r*r*Y(r)**(N-1)))-1)<.01
    from scipy.linalg import eigh
    Bmat=field-response
    Hp=gram(avg,mu*wp/(16*pi))
    Hm=gram(avg,mu*wm/(16*pi))
    mom=mu*j*j
    def top(s):
        val,vec=eigh(Hp-s*Hm,Bmat,subset_by_index=[dim-1,dim-1])
        return val[0],vec[:,0]
    def obj(s):return top(s)[0]*(mom@p)+mom@(wp-s*wm)
    s=brentq(obj,0,2*obj(0)/(mom@wm),xtol=1.e-13)
    lam,u=top(s)
    zeta=(wp-s*wm)/lam
    active=(wp+wm)>0
    detuning=min(abs(np.exp(2j*adv[active])-1))
    err=abs(mom@(p+zeta))/(mom@p)
    wrong=(mom@(p+(wp+s*wm)/lam))/(mom@p)
    # Independent averaging over normals recovers the quadrupole factor.
    z,w=gauss(6,-1.,1.)
    theta=np.arange(8)*pi/4
    harmonic=(1-z[:,None]**2)*np.cos(2*theta)
    factor=np.sum(w[:,None]*harmonic**2)/(2*8)*15/(16*pi)/4
    residual=gram(avg,mu*zeta*factor)@u
    base=Bmat@u
    defect=np.linalg.norm(residual-base)/np.linalg.norm(base)
    print("k=%.6f n=%d dim=%d active=%d,%d detuning %.5f"%
          (k,n,dim,sum(wp>0),sum(wm>0),detuning))
    print("  s=%.8g lambda=%.8g   moment %.2e   response %.2e   wrong sign %.4f"%
          (s,lam,err,defect,wrong))
    assert lam>0 and err<1.e-8 and defect<1.e-7 and wrong>1.5
    assert detuning>.02 and min(adv[active])>pi and max(adv[active])<2*pi
    return np.array([s,lam])

for k in (1.2,(1+np.sqrt(6))/2,2.5):
    R,Y=star(k)
    a=solve(k,R,Y,44,26)
    b=solve(k,R,Y,68,34)
    print("  relative changes: s %.3e   lambda %.3e"%tuple(abs(a/b-1)))
    assert max(abs(a/b-1))<.02
print("PASS signed eigenvalue, independently averaged response, momentum and wrong-sign control.")

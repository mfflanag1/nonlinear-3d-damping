"""Falsification tests for endpoint rank, normal phase derivative, focus times and resonances."""
import numpy as np
from scipy.optimize import brentq,root
from star import Star

def diff(fun,a,step):
    basis=np.eye(len(a))
    return np.stack([(fun(a+h*row)-fun(a-h*row))/(2*h) for h,row in zip(step,basis)],axis=-1)

def mixed(g,e,tau,frac=.52,mode=(-1,2)):
    j=g.jc(e)[1]*frac
    z=g.state(e,j)
    T,Delta=g.orbit(e,j)
    period=g.traj(z,T,False)
    assert np.max(np.abs(g.actions(period)-[e,j]))<2.e-9
    ang=np.arctan2(period[1],period[0])
    assert abs(np.exp(1j*ang)-np.exp(1j*Delta))<3.e-7
    assert abs(np.linalg.norm(period[:3])-z[0])<3.e-7
    a=g.traj(z,-T*tau)
    y=a[:3]
    M=a[6:].reshape(6,6);B=M[:3,3:]
    S=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
    assert np.max(abs(M.T@S@M-S))<1.e-7
    # Direct launch-velocity perturbations provide a separate check on the Jacobi columns.
    Bfd=diff(lambda v:g.traj(np.r_[z[:3],v],-T*tau,False)[:3],z[3:],[2.e-6]*3)
    assert np.max(abs(Bfd-B))<5.e-6
    # Analytic chain prediction vs four nonlinear boundary-value solves in R^3.
    freq=lambda q:g.freq(*q)@np.array(mode)
    grad=diff(freq,np.array([e,j]),[2.e-5,1.e-5])
    R=np.linalg.norm(y)
    c=y[0]/R
    pred=(grad@diff(g.actions,z,[1.e-6]*6)[:,3:])@np.linalg.inv(B)
    pred=pred@np.array([-y[1],y[0],0.])/(-y[1]/R)/(z[0]*R)
    # Recover the same derivative from the radial variation perpendicular
    # to the frequency gradient in (w,j), using finite velocity differences.
    M2=Bfd[:2,:2]@np.diag([1.,1./z[0]])
    rr=y[:2]/R
    polar=np.array([rr,[-rr[1]/R,rr[0]/R]])@M2
    g2=grad@np.array([[-z[3],-j/z[0]**2],[0.,1.]])
    Z=polar[0]@np.array([g2[1],-g2[0]])/np.linalg.norm(g2)
    second=Z*np.linalg.norm(g2)/np.linalg.det(polar)/(-y[1]/R)/(z[0]*R)
    assert abs(second-pred)<5.e-5*(1+abs(pred))
    def phase(dx,dy):
        x=z[:3]+[0.,0.,dx]
        target=y+[0.,0.,dy]
        v0=z[3:]+np.linalg.solve(B,target-y-M[:3,:3]@(x-z[:3]))
        def residual(v):return g.traj(np.r_[x,v],-T*tau,False)[:3]-target
        sol=root(residual,v0,tol=1.e-10)
        assert np.max(abs(residual(sol.x)))<1.e-9
        return freq(g.actions(np.r_[x,sol.x]))
    def fd(h):return sum(i*l*phase(h*i,h*l) for i in [-1,1] for l in [-1,1])/(4*h*h)
    h=.002*min(R,z[0])
    est=(4*fd(h)-fd(2*h))/3
    err=abs(pred-est)/(1+abs(pred))
    print('mixed',g.k,'mode',mode,'e',e,'delay/T',tau,'detB',np.linalg.det(B),'prediction',pred,'shooting',est,'scaled error',err)
    assert abs(pred)>.001 and err<.005

def focus(g,e,fraction):
    j=g.jc(e)[1]*fraction
    z=g.state(e,j);T,delta=g.orbit(e,j)
    a=g.traj(z,-2.01*T,True,True)
    t=np.linspace(.0,2*T,30001)
    vals=a(-t).T
    B=vals[:,6:].reshape(-1,6,6)[:,:3,3:]
    det=np.linalg.det(B)
    q=lambda b:g.freq(*b)@np.array([-1.,2.])
    grad=diff(q,np.array([e,j]),[2.e-5,1.e-5])
    dw,dj=grad@np.array([[-z[3],-j/z[0]**2],[0,1]])
    v=np.array([dj,-dw/z[0],0])/np.hypot(dw,dj)
    Z=np.einsum('ni,nij,j->n',vals[:,:3]/np.linalg.norm(vals[:,:3],axis=1)[:,None],B,v)
    assert np.all(np.isfinite(Z))
    for label,data in [('det',det),('direction',Z)]:
        y=abs(data)/max(abs(data))
        runs=[float(np.mean(y<w)) for w in [.1,.01,.001,.0001]]
        print('sublevel',g.k,e,fraction,label,'fractions',runs,'crossings',np.sum(data[1:]*data[:-1]<0))
        assert runs[0]>runs[-1] and max(abs(data))>.0001 and runs[-1]<.25

def resonance(g):
    e=.035
    jc=g.jc(e)[1]
    ratio=lambda m:g.orbit(e,jc*m)[1]/(2*np.pi)
    lo,hi=ratio(.02),ratio(.96)
    assert .5<lo<hi<1
    n,m=next((n,m) for m in range(3,41) for n in range(2,m) if lo+.015<n/m<hi-.015)
    f=brentq(lambda a:ratio(a)-n/m,.02,.96,xtol=1.e-11)
    j=jc*f
    grad=diff(lambda b:g.freq(*b)@np.array([-n,m]),np.array([e,j]),[2.e-5,1.e-5])
    z=g.state(e,j)
    T,angle=g.orbit(e,j)
    returned=g.traj(z,m*T,False)
    defect=max(abs(returned-z))
    print('interior resonance',g.k,(-n,m),'j/jc',f,'gradient',grad,'Cartesian cycle error',defect)
    assert defect<2.e-5 and np.linalg.norm(grad)>.01
    em=next((v for v in (4,6,8,10) if any(lo+.015<l/v<hi-.015 for l in range(2,v))))
    en=next(l for l in range(2,em) if lo+.015<l/em<hi-.015)
    ef=brentq(lambda a:ratio(a)-en/em,.02,.96,xtol=1.e-11)
    assert abs(g.freq(e,jc*ef)@np.array([-en,em]))<1e-6
    mixed(g,e,.37,ef,(-en,em))
    # Independent return angles via Cartesian evolution on nearly radial orbits.
    slopes=[]
    for f in [.025,.0125,.00625]:
        j=f*jc;T,A=g.orbit(e,j);z=g.state(e,j)
        p=g.traj(z,T,False)
        D=np.arctan2(p[1],p[0])%(2*np.pi)
        slopes.append((2*D-2*np.pi)/(T*j))
    print('radial edge pattern speed / j',slopes)
    assert min(slopes)>0 and abs(slopes[-2]/slopes[-1]-1)<.005
def degenerate(g):
    # At exactly zero angular momentum two transverse Jacobi directions coincide.
    # At exactly circular motion the epicyclic period is computed by linearization.
    for name,e in (('radial-vacuum',0.),('radial',.48),('circular',.22),('origin',1.)):
        r,jc=g.jc(e) if e<1 else (0.,0.)
        if name=='circular':
            z=np.array([r,0.,0.,0.,jc/r,0.])
            freq=np.sqrt(g.g*g.ym(r)[0]**g.n+g.ym(r)[1]/r**3)
            T=2*np.pi/freq
            assert abs(g.orbit(e,.999*jc)[0]/T-1)<.003
        elif name=='origin':
            z=np.zeros(6);T=np.pi/np.sqrt(g.g/3)
        else:
            z=np.array([0.,0.,0.,np.sqrt(2*(1-e)),0.,0.])
            # Independent radial period with the outer square root removed.
            ra=g.R if e==0 else brentq(lambda r:g.ym(r)[0]-e,0,g.R)
            yy,wt=np.polynomial.legendre.leggauss(96)
            x=(yy+1)/2
            T=np.sum(wt*2*ra*x/np.sqrt(2*(g.ym(ra*(1-x*x))[0]-e)))
        sol=g.traj(z,-2.1*T,True,True)
        M=sol(-T)[6:].reshape(6,6)
        if name=='origin':
            assert max(abs(M[:3,3:]).ravel())<1.e-8
            assert np.max(abs(M[3:,3:]+np.eye(3)))<1.e-9
        elif name.startswith('radial'):
            assert np.linalg.norm(sol(-T)[:6]+z)<1.e-6
            assert abs(M[1,4])+abs(M[2,5])<1.e-6
        ts=np.linspace(.0,2*T,20001)
        frames=sol(-ts)[6:].T.reshape(-1,6,6)[:,:,3:]
        Q=np.linalg.qr(frames)[0]
        values=np.abs(np.linalg.det(Q[:,:3,:]))
        sample=[float(np.mean(values<d)) for d in (1e-3,1e-5,1e-7)]
        assert sample[0]>sample[-1] and sample[-1]<.1
        print('exact',name,'T',T,'normalized focus fractions',sample)
    # Independent numerical check of the two-action determinant at three locations.
    for e,jf in ((.0002,.02),(.22,.47),(.55,.96)):
        j=g.jc(e)[1]*jf
        f=lambda a:g.freq(*a)
        A=diff(f,np.array([e,j]),[5.e-5,2.e-5])
        B=diff(f,np.array([e,j]),[2.5e-5,1.e-5])
        d0,d1=np.linalg.det(A),np.linalg.det(B)
        print('action determinant in (e,j)',e,jf,d0,d1)
        assert abs(d0-d1)<.01*(1+abs(d1)) and abs(d1)>.001

if __name__=='__main__':
    for k in (1.25,1.5,2.5):
        g=Star(k)
        print('k R M',k,g.R,g.M)
        resonance(g)
        mixed(g,.15,.23)
        mixed(g,.33,1.31)
        if k==1.5:
            degenerate(g)
            focus(g,.0008,.009)
            focus(g,.23,.998)
            focus(g,.88,.45)
    print('PASS sampled geometry checks only. No sign or global constant certified.')


"""Exactly periodic breathing shell outside a point-like star of mass 1 (spherical, exact gravity, bounded densities).
For each angular momentum L_j the shell fills the inside of an invariant torus r=R_j(psi,phi), phi=omega t, all with the SAME frequency Omega=1:
   (Omega d_psi + omega d_phi)^2 R = L^2/R^3 - (1+mu(phi,R))/R^2,   mu(phi,r)=kappa sum_j c_j area{inside of torus j at phase phi, radius<r}.
Unknowns: all R_j and kappa, at prescribed amplitude. Spectral in psi, phi, and in the area integral."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, gmres, eigs
from scipy.optimize import brentq
G=(5**.5-1)/2
class Shell:
    def __init__(s,nL=5,Np=33,Nf=17,alpha=1+1/(6+G),e=(.2,.4),ratios=None):   # ratios: several nested tori per L, Omega_i=omega*ratio_i
        assert Np%2 and Nf%2; s.nL,s.Np,s.Nf=nL,Np,Nf; s.om=1/alpha; x,w=np.polynomial.legendre.leggauss(nL); lo,hi=np.sqrt(1-e[1]**2),np.sqrt(1-e[0]**2)
        s.L=(lo+hi)/2+(hi-lo)/2*x; s.c=w/2/(2*np.pi*(1-s.L)); s.Om=np.ones(nL)
        if ratios is not None: k=len(ratios); s.Om=np.repeat(s.om*np.array(ratios),nL); s.L=np.tile(s.L,k); s.c=np.tile(s.c,k)/k; s.nL=nL=nL*k
        s.psi=2*np.pi*np.arange(Np)/Np
        s.m=np.fft.fftfreq(Np,1/Np); s.n=np.fft.fftfreq(Nf,1/Nf); m2,n2=s.m,s.n; s.md,s.nd=m2,n2
        s.D=1j*(s.Om[:,None,None]*m2[None,:,None]+s.om*n2[None,None,:]); s.chi=(np.arange(Np)+.5)*np.pi/Np; s.Sk=np.sin(np.outer(np.arange(1,Np+1),s.chi))
    def kepler(s):                                                          # Omega=1: semimajor axis 1
        R=np.empty((s.nL,s.Np,1))
        for j,L in enumerate(s.L):
            a=s.Om[j]**(-2/3); e=np.sqrt(1-L*L/a); E=s.psi.copy()
            for _ in range(60): E-=(E-e*np.sin(E)-s.psi)/(1-e*np.cos(E))
            R[j,:,0]=a*(1-e*np.cos(E))
        return R
    def DR(s,R): nf=R.shape[2]; D=s.D[:,:,:nf] if nf==s.Nf else s.D[:,:,:1]; return np.fft.ifft2(D*np.fft.fft2(R,axes=(1,2)),axes=(1,2)).real
    def area(s,R):                                                          # returns data for area(chi) of every (j,phi)
        P=s.DR(R); Rh=np.fft.fft(R,axis=1)/s.Np; Rp=np.fft.ifft(1j*s.md[None,:,None]*Rh*s.Np,axis=1).real; q=np.fft.fft(P*Rp,axis=1)/s.Np
        nf=R.shape[2]; Rh=np.moveaxis(Rh,1,2); q=np.moveaxis(q,1,2); m=s.md
        ev=lambda c,x: np.einsum('jfm,jfkm->jfk',c,np.exp(1j*x[...,None]*m)).real
        ext=[]
        for x0 in (0.,np.pi):
            x=np.full((s.nL,nf,1),x0)
            for _ in range(12): x=x-ev(1j*m*Rh,x)/ev(-m*m*Rh,x)
            ext.append(x)
        a,b=ext; b=np.where(b<a,b+2*np.pi,b); ra,rb=ev(Rh,a),ev(Rh,b); c,h=(ra+rb)/2,(rb-ra)/2; ch=s.chi[None,None,:]; tgt=c-h*np.cos(ch)
        out=[]
        for sg in (1,-1):                                                   # rising branch (a,b), falling branch (b-2pi,a)
            lo,hi=(a,b) if sg==1 else (a,b-2*np.pi); t=ch/np.pi; x=lo+(hi-lo)*t*np.ones((s.nL,nf,s.Np)); l,u=lo*np.ones_like(x),hi*np.ones_like(x)
            for it in range(60):
                g=ev(Rh,x)-tgt; l=np.where(g<0,x,l); u=np.where(g<0,u,x); d=ev(1j*m*Rh,x); xn=x-g/np.where(abs(d)<1e-14,1e-14,d)
                bad=(xn-l)*(xn-u)>0; xn=np.where(bad,(l+u)/2,xn); done=np.max(abs(xn-x))<1e-14; x=xn
                if done: break
            out.append(x)
        with np.errstate(divide='ignore',invalid='ignore'): Qc=np.where(m==0,0,q/(1j*np.where(m==0,1,m)))
        Q=lambda x: q[...,:1].real*x+ev(Qc,x); A=Q(out[0])-Q(out[1]); tot=2*np.pi*q[...,:1].real
        co=2/s.Np*np.einsum('kc,jfc->jfk',s.Sk,A-tot*ch/np.pi); co[...,-1]/=2; return c,h,tot,co
    def mu(s,R,src=None):                                                   # sum_j c_j area_j(phi,r) at r=R_i(psi,phi), without kappa
        c,h,tot,co=s.area(R if src is None else src); r=np.moveaxis(R,2,0).reshape(R.shape[2],-1); out=np.zeros_like(r); k=np.arange(1,s.Np+1)
        for j in range(s.nL):
            y=(c[j]-r)/h[j]; ch=np.arccos(np.clip(y,-1,1)); out+=s.c[j]*(tot[j]*ch/np.pi+np.einsum('fk,ftk->ft',co[j],np.sin(ch[...,None]*k)))
        return np.moveaxis(out.reshape(R.shape[2],s.nL,s.Np),0,2)
    def res(s,R,kap): nf=R.shape[2]; D=s.D[:,:,:nf] if nf==s.Nf else s.D[:,:,:1]; acc=np.fft.ifft2(D*D*np.fft.fft2(R,axes=(1,2)),axes=(1,2)).real; return acc-s.L[:,None,None]**2/R**3+(1+kap*s.mu(R))/R**2
    def sym(s,X): Y=np.roll(X[:,::-1,::-1],(1,1),(1,2)); return (X+Y)/2
    def precond(s,Re,kap):                                                  # inverse of the single particle operator at the equilibrium, per (j,n)
        F=np.fft.fft(np.eye(s.Np),axis=0); Fi=np.fft.ifft(np.eye(s.Np),axis=0); hh=1e-5; mu=s.mu(Re); dm=(s.mu(Re+hh,Re)-s.mu(Re-hh,Re))/(2*hh)
        W=3*s.L[:,None]**2/Re[:,:,0]**4-2*(1+kap*mu[:,:,0])/Re[:,:,0]**3+kap*dm[:,:,0]/Re[:,:,0]**2; s.inv=np.empty((s.nL,s.Nf,s.Np,s.Np),complex)
        Rp=np.fft.ifft(1j*s.md[None,:]*np.fft.fft(Re[:,:,0],axis=1),axis=1).real
        for j in range(s.nL):
            for f in range(s.Nf):
                B=(Fi*(1j*(s.Om[j]*s.md+s.om*s.nd[f]))**2)@F+np.diag(W[j])
                if s.nd[f]==0: v=Rp[j]/np.linalg.norm(Rp[j]); B=B+np.outer(v,v)
                s.inv[j,f]=np.linalg.inv(B)
    def prec(s,X): return np.fft.ifft(np.einsum('jfab,jbf->jaf',s.inv,np.fft.fft(X,axis=2)),axis=2).real
    def equil(s,kap,step=0.01):                                             # equilibrium by continuation in kappa
        k0,R=getattr(s,'last',(0.,s.kepler())); n=max(1,int(np.ceil(abs(kap-k0)/step)))
        for i in range(1,n+1): R=s.equil1(k0+(kap-k0)*i/n,R)
        s.last=(kap,R); return R
    def equil1(s,kap,R):
        nf=s.Nf
        for _ in range(8):
            r0=s.res(R,kap)
            s.eqres=np.max(abs(r0))
            if s.eqres<1e-11: break
            s.Nf=1; s.nd0=s.nd; s.nd=np.zeros(1); s.precond(R,kap); pr=s.prec; ev=lambda X:(X+np.roll(X[:,::-1],1,1))/2
            op=LinearOperator((R.size,)*2,matvec=lambda v:ev(pr((s.res(R+1e-6*v.reshape(R.shape),kap)-s.res(R-1e-6*v.reshape(R.shape),kap))/2e-6)).ravel())
            d,_i=gmres(op,-ev(pr(r0)).ravel(),rtol=1e-5,maxiter=1,restart=30); R=R+ev(d.reshape(R.shape)); s.Nf=nf; s.nd=s.nd0
        return R
    def full(s,Re): return np.repeat(Re,s.Nf,axis=2)
    def linear(s,kap,want_vec=False):                                       # top eigenvalue of the response at frequency omega, 1 = mode
        Re=s.equil(kap); s.precond(Re,kap); F0=s.full(Re); cf=np.cos(s.om*0+2*np.pi*np.arange(s.Nf)/s.Nf); sf=np.sin(2*np.pi*np.arange(s.Nf)/s.Nf); N=s.nL*s.Np; h=1e-5
        def mv(v):
            v=v.ravel(); X=v[:N].reshape(s.nL,s.Np,1)*cf+v[N:].reshape(s.nL,s.Np,1)*sf; Y=-s.prec(kap*(s.mu(F0,F0+h*X)-s.mu(F0,F0-h*X))/(2*h)/F0**2)
            return np.concatenate([(2*(Y*cf).mean(2)).ravel(),(2*(Y*sf).mean(2)).ravel()])
        w,V=eigs(LinearOperator((2*N,)*2,matvec=mv),k=1,which='LR',tol=1e-7,ncv=12,v0=np.concatenate([np.tile(np.cos(s.psi),s.nL),np.tile(-np.sin(s.psi),s.nL)]))
        if not want_vec: return w[0].real
        v=V[:,0]; v=(v/v[np.argmax(abs(v))]).real; X=v[:N].reshape(s.nL,s.Np,1)*cf+v[N:].reshape(s.nL,s.Np,1)*sf; X=s.sym(X); return w[0].real,Re,X/np.max(abs(X))
    def solve(s,a,mode,R,kap,Re,tol=1e-12,its=8):            # Newton-Krylov for (R,kappa) at amplitude a
        nm=np.sum(mode**2); F0=s.full(Re); hist=[]
        G_=lambda R: np.sum((R-F0)*mode)/nm-a
        for it in range(its):
            r0=s.sym(s.res(R,kap)); g0=G_(R); hist.append(max(np.max(abs(r0)),abs(g0)))
            if hist[-1]<tol or not np.isfinite(hist[-1]) or hist[-1]>1e3: break
            h=1e-5
            def mv(v):
                X=s.sym(v[:-1].reshape(R.shape)); dk=v[-1]; J=(s.res(R+h*X,kap+h*dk)-s.res(R-h*X,kap-h*dk))/(2*h); return np.append(s.sym(s.prec(J)).ravel(),np.sum(X*mode)/nm)
            d,info=gmres(LinearOperator((R.size+1,)*2,matvec=mv),-np.append(s.sym(s.prec(r0)).ravel(),g0),rtol=1e-5,maxiter=1,restart=30); R=R+s.sym(d[:-1].reshape(R.shape)); kap+=d[-1]
        return R,kap,hist

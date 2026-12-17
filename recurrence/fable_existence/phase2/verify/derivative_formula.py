"""Checks the derivative lemma (label dT) and the comparison of harmonics (label An) of periodic/main.tex. One torus Q(psi,phi) in a prescribed moving field y=a cos(phi) g(r), frequencies (Omega,omega) fixed.
(1) area change for y -> y+h z by recomputing the torus (central difference) against int 1{Q<r} eta, D eta=-d_psi W, <q eta>+<z n_Q>=0.
(2) the continuity identity omega d_phi(area change) = - sum over crossings (P eta + Q_psi W)/|Q_psi|.   (3) kernel bound |a_n(z)|<=a_1(|z|).
Controls: no mean part, sign of the mean part reversed, divisor with the wrong sign of omega."""
import numpy as np
N=(65,33); Om=1.0; om=1/(1+1/(6+(5**.5-1)/2)); L=.94; M=1.; a=.02
m=np.fft.fftfreq(N[0],1/N[0])[:,None]; n=np.fft.fftfreq(N[1],1/N[1])[None,:]; ps=2*np.pi*np.arange(N[0])/N[0]; ph=2*np.pi*np.arange(N[1])/N[1]; D=1j*(Om*m+om*n)
F,Fi=lambda X:np.fft.fft2(X)/X.size,lambda c:np.fft.ifft2(c*c.size).real
g=lambda r:np.exp(-((r-1.05)/.35)**2); gp=lambda r:-2*(r-1.05)/.35**2*g(r); Y=lambda R:a*np.cos(ph)*g(R); Yr=lambda R:a*np.cos(ph)*gp(R)
z=lambda R:(1+.7*np.cos(ph)+.4*np.cos(2*ph))*np.sin(3*R)+.5*np.cos(ph)*R; zr=lambda R:(1+.7*np.cos(ph)+.4*np.cos(2*ph))*3*np.cos(3*R)+.5*np.cos(ph)
Z=lambda R:-((1+.7*np.cos(ph)+.4*np.cos(2*ph))*np.cos(3*R)/3)+.25*np.cos(ph)*R**2      # r-antiderivative of z
f=lambda R,h:L**2/R**3-M/R**2-Y(R)-h*z(R); fr=lambda R,h:-3*L**2/R**4+2*M/R**3-Yr(R)-h*zr(R)
sym=lambda X:(X+np.roll(X[::-1,::-1],(1,1),(0,1)))/2
def torus(h,Q):                                                             # Newton, dense on the even subspace
    mm,nn=np.meshgrid(m.ravel(),n.ravel(),indexing='ij'); keep=(mm>0)|((mm==0)&(nn>=0)); C=np.array([np.cos(np.add.outer(i*ps,j*ph)).ravel() for i,j in zip(mm[keep],nn[keep])]).T
    lam=-(Om*mm[keep]+om*nn[keep])**2; 
    for _ in range(12):
        r=sym(Fi(D*D*F(Q))-f(Q,h)).ravel()
        if abs(r).max()<1e-12: break
        Q=Q-(C@np.linalg.lstsq(C*lam-fr(Q,h).ravel()[:,None]*C,r,rcond=None)[0]).reshape(N)
    return Q,abs(r).max()
e=np.sqrt(1-L*L); E=ps.copy()
for _ in range(60): E-=(E-e*np.sin(E)-ps)/(1-e*np.cos(E))
Q,r0=torus(0,np.repeat((1-e*np.cos(E))[:,None],N[1],1)); hh=2e-4; Qp,r1=torus(hh,Q); Qm,r2=torus(-hh,Q); print('torus residuals %.0e %.0e %.0e, moves in phi by %.3f'%(r0,r1,r2,np.ptp(Q,axis=1).max()))
fine=2*np.pi*np.arange(40000)/40000; up=lambda X:np.fft.ifft(np.concatenate([np.fft.fft(X,axis=0)[:33],np.zeros((40000-65,N[1]),complex),np.fft.fft(X,axis=0)[33:]])*40000/65,axis=0).real
dpsi=lambda X:Fi(1j*m*F(X)); P=Fi(D*F(Q)); Qs,Ps=dpsi(Q),dpsi(P); rr=np.array([.8,.95,1.1,1.22])
def area(Q): q=up(Q); w=up(Fi(D*F(Q)))*up(dpsi(Q)); return np.array([[smooth(q[:,j],w[:,j],r) for j in range(N[1])] for r in rr])
def smooth(q,w,r):                                                          # integral of w over {q<r} with linear cut cells
    q2,w2=np.roll(q,-1),np.roll(w,-1); d=q2-q; t=np.clip((r-q)/np.where(d==0,1,d),0,1); h=2*np.pi/len(q); both=(q<r)&(q2<r)
    cut1=(q<r)&(q2>=r); cut2=(q>=r)&(q2<r); return h*(np.sum((w+w2)[both])/2+np.sum((w*t+(w2-w)*t*t/2)[cut1])+np.sum((w2*(1-t)+(w-w2)*(1-t)**2/2)[cut2]))
dA=(area(Qp)-area(Qm))/(2*hh)
W=Z(Q); Wc=F(W); den=Om*m+om*n; safe=np.where(m==0,1,den); eta=Fi(np.where(m==0,0,-m*Wc/safe)); nQ,nP=-Ps/(Qs**2+Ps**2),Qs/(Qs**2+Ps**2)
Dn=Fi(D*F(nQ)),Fi(D*F(nP)); An=nP,fr(Q,0)*nQ; q=-((Dn[0]-An[0])*Qs+(Dn[1]-An[1])*Ps)/(Qs**2+Ps**2); par=np.max(abs(Qs*(Dn[1]-An[1])-Ps*(Dn[0]-An[0])))
e0=-(np.mean(q*eta)+np.mean(z(Q)*nQ))/np.mean(q); bad=Fi(np.where(m==0,0,-m*Wc/np.where(m==0,1,Om*m-om*n)))
lin=lambda et:np.array([[smooth(up(Q)[:,j],up(et)[:,j],r) for j in range(N[1])] for r in rr]); err=lambda et:np.max(abs(lin(et)-dA))/np.max(abs(dA))
print('Dn-An parallel to K_psi: %.0e   mean of q %.4f (Kepler value -3M^2/(J+L)^4 = %.4f)'%(par,np.mean(q),-3.)); print('relative error of the area change: formula %.1e | without mean part %.1e | mean part reversed %.1e | wrong divisor %.1e'%(err(eta+e0),err(eta),err(eta-e0),err(bad+e0)))
tot=eta+e0; lhs=om*np.fft.ifft(1j*n*np.fft.fft(lin(tot),axis=1),axis=1).real; qf,vf,qsf=up(Q),up(P*tot+Qs*W),up(Qs); rhs=np.zeros_like(lhs)
for i,r in enumerate(rr):
    for j in range(N[1]): s=qf[:,j]-r; k=np.where(s*np.roll(s,-1)<0)[0]; t=s[k]/(s[k]-np.roll(s,-1)[k]); rhs[i,j]=-np.sum((vf[k,j]*(1-t)+np.roll(vf[:,j],-1)[k]*t)/abs(qsf[k,j]*(1-t)+np.roll(qsf[:,j],-1)[k]*t))
print('continuity identity, relative error %.1e'%(np.max(abs(lhs-rhs))/np.max(abs(lhs))))
rng=np.random.default_rng(1); pf=np.linspace(0,np.pi,4001)[1:-1]; worst=max(abs(np.sum(x*np.sin(k*pf)))/(k*np.sum(abs(x)*np.sin(pf))) for k in range(2,9) for x in (rng.standard_normal((300,8))@np.cos(np.outer(np.arange(8),pf)))); print('largest |a_n(z)|/a_1(|z|) for n=2..8 over random z: %.3f (must be below 1)'%worst)

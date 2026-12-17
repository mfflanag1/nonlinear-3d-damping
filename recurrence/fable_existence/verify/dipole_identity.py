"""Pointwise and integrated tests of the two identities behind the dipole theorem.  U' = M/r^2 + p(r), psi = p(r) x1/r, r^2 p = m(r), S=S(E,L).
(1) grad psi . grad_v S = D(S_E psi + G),  G = (M/L) S_L e1,  e = (v x L)/M - x/r   (D = v.grad_x - grad U.grad_v)
(2) rho_G = d1 rho_S + (x1/r) m(r) int (S_L/L) dv,  given S=0 near L=0.   Wrong-sign / wrong-vector controls must fail."""
import numpy as np
M=1.3
m=lambda r:0.2*(1+np.tanh(3*(r-1.5)))/2; p=lambda r:m(r)/r**2
# potential by quadrature: U=-M/r+P(r), P'=p
rr=np.linspace(.2,6,200001); Pt=np.concatenate([[0],np.cumsum((p(rr[1:])+p(rr[:-1]))/2*np.diff(rr))]); P=lambda r:np.interp(r,rr,Pt)
U=lambda r:-M/r+P(r); dU=lambda r:M/r**2+p(r)
g=lambda E,L:np.exp(-((E+.35)/.2)**2)*L**4*np.exp(-((L-1)/.3)**2)
def parts(z):
    x,v=z[:3],z[3:]; r=np.linalg.norm(x); Lv=np.cross(x,v); L=np.linalg.norm(Lv); E=v@v/2+U(r); h=1e-5
    SE=(g(E+h,L)-g(E-h,L))/2/h; SL=(g(E,L+h)-g(E,L-h))/2/h; e=np.cross(v,Lv)/M-x/r
    return x,v,r,Lv,L,E,SE,SL,e
def T(z,sgn=1,vec=0):
    x,v,r,Lv,L,E,SE,SL,e=parts(z); return SE*p(r)*x[0]/r+sgn*M/L*SL*(e[0] if vec==0 else x[0]/r)
def Dop(F,z,h=2e-4):
    x,v=z[:3],z[3:]; r=np.linalg.norm(x); w=np.concatenate([v,-dU(r)*x/r]); return (F(z+h*w)-F(z-h*w))/2/h
def src(z,h=1e-5):
    x,v=z[:3],z[3:]; psi=lambda y:p(np.linalg.norm(y))*y[0]/np.linalg.norm(y); Sf=lambda q:g(q@q/2+U(np.linalg.norm(x)),np.linalg.norm(np.cross(x,q)))
    I=np.eye(3)*h; return sum((psi(x+I[i])-psi(x-I[i]))*(Sf(v+I[i])-Sf(v-I[i])) for i in range(3))/4/h/h
rng=np.random.default_rng(0); d=[[],[],[]]; s=[]
for _ in range(400):
    x=rng.normal(size=3); x*=rng.uniform(.8,2.4)/np.linalg.norm(x); z=np.concatenate([x,rng.normal(size=3)*.6]); a=src(z); s.append(abs(a))
    for k,F in enumerate((T,lambda q:T(q,-1),lambda q:T(q,1,1))): d[k].append(abs(Dop(F,z)-a))
print("identity (1): max source %.3e | max error %.2e | controls: wrong sign %.2e, wrong vector %.2e"%(max(s),max(d[0]),max(d[1]),max(d[2])))
# (2) velocity quadrature at points x = r*(1,0,0) (then d1 = d/dr); v = (vr, vt cos a, vt sin a); e1 there = v_t^2 r/M - 1
vr=np.linspace(-3,3,1201); vt=(np.arange(1500)+.5)/1500*3.5; VR,VT=np.meshgrid(vr,vt,indexing='ij'); w=2*np.pi*VT*(vr[1]-vr[0])*(vt[1]-vt[0]); h=1e-4
def mom(r):
    E=(VR**2+VT**2)/2+U(r); L=r*VT; SL=(g(E,L+h)-g(E,L-h))/2/h; return (g(E,L)*w).sum(),(M/L*SL*(VT**2*r/M-1)*w).sum(),(SL/L*w).sum()
for r in (1.2,1.6,2.2):
    d1=(mom(r+1e-3)[0]-mom(r-1e-3)[0])/2e-3; _,G,A=mom(r); print(f"identity (2): r={r}: rho_G={G:.8f}  d1 rho_S + m int S_L/L={d1+m(r)*A:.8f}   control without the m term: {d1:.8f}")

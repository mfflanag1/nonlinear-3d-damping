"""Pull initial data back by the oscillator flow before velocity quadrature.
Use a C^7 edge instead of a flat cutoff. The evaluation uses no time
decomposition of the transported profile.
"""
import numpy as np
import sympy as sp
from scipy.special import roots_legendre,beta

x=sp.symbols('x:3')
v=sp.symbols('v:3')
X=sum(a*a for a in x)
V=sum(a*a for a in v)
Hc=(X-V)*(1-X-V)**8
Hs=2*sum(a*b for a,b in zip(x,v))*(1-X-V)**8
def B(i,H):
    j,k=(i+1)%3,(i+2)%3
    return sp.diff(H,x[j],v[k])-sp.diff(H,x[k],v[j])
A=np.diag([1,2,4])
b=np.array([1,2,3])
Q=sum(int(A[i,i])*B(i,B(i,Hc))+int(b[i])*B(i,Hs) for i in range(3))
# Control lacks the antisymmetrization. Its density vanishes only initially.
control=sp.diff(Hc,x[0],v[0])
fun=sp.lambdify(x+v,[Q,control],'numpy',cse=True)
s=sp.symbols('s')
P=2*np.pi*(1-s)**sp.Rational(19,2)*(s*beta(1.5,9)-(1-s)*beta(2.5,9))
dp=sp.lambdify(s,[P.diff(s),P.diff(s,2)],'numpy')
mu,mw=roots_legendre(17)
theta=2*np.pi*np.arange(36)/36
a,w=roots_legendre(19)
a,w=(1+a)/2,w/2
d=np.sqrt(1-mu**2)
unit=np.array([np.outer(d,np.cos(theta)),np.outer(d,np.sin(theta)),
               np.outer(mu,np.ones_like(theta))])
errs=np.zeros(3)
wrong=cur=stress=0.
for pos in (np.array([.15,.23,-.07]),np.array([.5,-.11,.34]),
            np.array([.09,-.65,.02]),np.array([.0,.0,.0])):
    r2=pos@pos
    R=np.sqrt(1-r2)
    vel=(R*a*unit[:,:,:,None]).reshape(3,-1)
    weights=(np.ones_like(unit[0])[:,:,None]*mw[:,None,None]*
             (w*a*a)*R**3*2*np.pi/len(theta)).ravel()
    p,q=dp(r2)
    grad=2*pos*p
    hess=2*p*np.eye(3)+4*np.outer(pos,pos)*q
    amp=2*(np.trace(A)*np.trace(hess)-np.sum(A*hess))
    for t in [0.,.22,.73,1.21,2.5,3.07]:
        C,S=np.cos(t),np.sin(t)
        xx=C*pos[:,None]-S*vel
        vv=S*pos[:,None]+C*vel
        g,bad=fun(*xx,*vv)
        mass=weights@g
        current=vel@(weights*g)
        pressure=(vel**2).sum(axis=0)@(weights*g)
        expected_j=-np.cross(b,grad)*np.sin(2*t)
        expected_p=amp*np.cos(2*t)
        errs=np.maximum(errs,[abs(mass),np.linalg.norm(current-expected_j),
                              abs(pressure-expected_p)])
        wrong=max(wrong,abs(weights@bad))
        cur=max(cur,np.linalg.norm(current))
        stress=max(stress,abs(pressure))
        if t==0:assert abs(weights@bad)<1.e-12
print("max density %.2e, current error %.2e, stress error %.2e"%tuple(errs))
print("peak current %.5f, stress %.5f, control density %.5f"%(cur,stress,wrong))
assert max(errs)<1.e-10 and min(cur,stress,wrong)>1.e-4
print("PASS transported velocity moments and broken-commutator control.")

"""An observed radius and radial velocity are fixed. Vary squared
angular momentum and compare to an independent time-domain measurement."""
from star import Star,gauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np
def run(k,r,w,u):
    s=Star(k)
    def p(l):
        e=s.U(r)+.5*(l/r**2+w*w)
        def D(x):
            return 2*x*(e-s.U(np.sqrt(x)))-l
        a=brentq(D,0,r*r,xtol=1.e-16)
        b=brentq(D,r*r,9.,xtol=2e-15)
        return a,b
    def T(l):
        return s.period(*p(l),96)
    def real(j):
        def rhs(t,z):
            x,y,a,b=z
            R=np.hypot(x,y)
            c=-s.mass(R)/R**3
            return [a,b,c*x,c*y]
        def turn(t,z):
            return z[0]*z[2]+z[1]*z[3]
        turn.direction=-1
        res=solve_ivp(rhs,[0,8*T(j)], [r,0,w,np.sqrt(j)/r],
                     events=turn,rtol=2e-12,atol=1.e-14,method="DOP853")
        assert res.success and len(res.t_events[0])>=5
        return (res.t_events[0][4]-res.t_events[0][0])/4
    l=u*u*r*r
    A,B=p(l)
    h=3e-4*l
    d=1e-4
    # differentiate period with respect to both turning nodes
    Ta=(s.period(A*(1+d),B)-s.period(A*(1-d),B))/(2*d*A)
    Tb=(s.period(A,B*(1+d))-s.period(A,B*(1-d)))/(2*d*B)
    e=s.U(r)+(u*u+w*w)/2
    def slope(t):
        return 2*(e-s.U(np.sqrt(t)))-s.mass(np.sqrt(t))/np.sqrt(t)
    pred=((r*r-A)*Ta/slope(A)+(r*r-B)*Tb/slope(B))
    actual=r*r*(real(l+h)-real(l-h))/(2*h)
    wrong=r*r*(Ta/slope(A)+Tb/slope(B))
    print("k %.2f r %.3f scaled dT %.7f trajectory %.7f fixed-energy %.7f"%
          (k,r,pred,actual,wrong))
    assert pred>0 and abs(pred/actual-1)<.005 and abs(wrong/actual-1)>.1
for k in (1.06,1.5,2.45):
    for params in [(.03,.52,.55),(.29,.23,.71),(.95,-.18,.37)]:
        run(k,*params)
print("PASS observed frequency slice and fixed-energy negative control.")


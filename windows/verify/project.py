"""Compute a trial projection of the original distribution under the
changed force and compare with its linearization. Orbits are integrated
in Cartesian coordinates. The predictor uses the original flow."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star
def run(k,r,w,u):
    s=Star(k)
    E=s.U(r)+.5*(u*u+w*w)
    assert E< -1
    # U_trial=U_star + delta * W, W=-1/sqrt(r^2+0.4)
    W=lambda x:-1/np.sqrt(x*x+.4)
    def avg(delta):
        def rhs(t,z):
            x,y,a,b=z[:4]
            radius=np.hypot(x,y)
            c=-s.mass(radius)/radius**3-delta/(radius**2+.4)**1.5
            f=max(-1-s.U(radius)-.5*(a*a+b*b),0.)**k
            return [a,b,c*x,c*y,W(radius),f]
        def apo(t,z):
            return z[0]*z[2]+z[1]*z[3]
        apo.direction=-1
        one=solve_ivp(rhs,[0,12.],[r,0,w,u,0,0],method='DOP853',events=apo,
                      atol=4e-14,rtol=3.e-13)
        assert one.success and len(one.t_events[0])>=2
        return (one.y_events[0][1,4:]-one.y_events[0][0,4:])/np.diff(one.t_events[0])[0]
    mean,init=avg(0.)
    p=k*(-1-E)**(k-1)
    pred=-p*(W(r)-mean)
    errors=[]
    for d in [2.e-3,2.e-4]:
        measured=(avg(d)[1]-init)/d
        errors.append(abs(measured/pred-1))
    print("k %.2f r %.3f pred %.7g measured %.7g errors %.3g %.3g wrong %.3g"%
          (k,r,pred,measured,*errors,abs((measured+p*W(r))/pred)))
    assert errors[-1]<errors[0]*.3 and errors[-1]<.01
    assert abs((measured+p*W(r))/pred)>.2
for k in (1.06,1.5,2.45):
    for params in [(.056,.44,.49),(.36,.37,.52),(.77,.15,.12)]:
        run(k,*params)
print("PASS trial orbital average, linear response sign and missing mean control.")


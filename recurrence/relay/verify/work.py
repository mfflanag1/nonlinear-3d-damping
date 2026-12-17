"""Nearly central passages in a prescribed force on a Lane-Emden background.
Compute the spatial field norm by radial integration, and the work on the
perturbed orbit by integrating the full characteristic. Compare energy.
"""
from star import Star
from scipy.integrate import solve_ivp
from scipy.stats import linregress
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(160)
def run(k):
    star=Star(k)
    amp=.02
    def test(d):
        t=np.linspace(0,d,641)
        def field(t,r):
            return amp*r*np.maximum(1-(r/d)**2,0.)**4*np.cos(np.pi*t/(2*d))**4
        def rhs(t,z):
            r,v,j=z
            acc=-star.slope(max(r,1.e-10)) if r>0 else 0.
            B=field(t,r)
            return v,acc+B,v*B
        z=solve_ivp(rhs,[0,d],[0.,.81,0.],method="DOP853",rtol=2.e-13,
                    atol=2.e-15,max_step=d/40,t_eval=t)
        assert z.success
        r,v,work=z.y[:,-1]
        defect=abs(.5*(v*v-.81**2)+star.values(r)[0]-star.e0+1-work)
        r=.5*d*(1+x)
        B=field(t[:,None],r[None,:])
        history=np.trapezoid(np.sqrt(B**2@(.5*d*w*r**2)),t)
        bad=np.trapezoid(np.sqrt(B**2@(.5*d*w)),t)
        return history,work,defect,bad
    J,W,defect,bad=np.array([test(.16*2.**(-i)) for i in range(7)]).T
    slope=linregress(np.log(J),np.log(W)).slope
    control=linregress(np.log(bad),np.log(W)).slope
    print(f"k={k:.2f} work_slope={slope:.7f} wrong_radial_measure={control:.6f} "
          f"energy_error={max(defect):.3g} false_2/3_ratio_growth={(W[-1]/W[0])/(J[-1]/J[0])**(2/3):.5g}")
    assert abs(slope-4/7)<.001 and abs(control-4/7)>.15
    assert max(defect)<1.e-11 and W[-1]/W[0]>3*(J[-1]/J[0])**(2/3)
for k in (1.13,1.5,2.7,3.37):
    run(k)
print("PASS central work on true perturbed trajectories of a prescribed field with wrong measure and power controls")


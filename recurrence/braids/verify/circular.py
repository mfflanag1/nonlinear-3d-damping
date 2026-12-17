"""Local perturbations of an actual stellar force that reverse the tiny-orbit twist.
The perturbations have nonnegative total source. Stationarity of that source
as a Vlasov distribution is neither imposed nor inferred.
"""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star

star = Star(2.)
rc = 1.17
j = star.moment(rc)

def jet(r,d,h):
    _,m,rho = star.values(r)
    u = (r-rc)/h
    a = max(1-u**2,0.)
    zp = -d*h*u*a**4
    zpp = -d*(1-9*u**2)*a**3
    assert rho+zpp+2*zp/r>0
    return (j*j/r**3-m/r**2-zp, -3*j*j/r**4+2*m/r**3-rho-zpp)

def ret(d,h,l):
    def rhs(t,z):
        a,da = jet(z[0],d,h)
        return z[1],a,z[3],z[2]*da,z[1]**2
    def end(t,z):
        return z[1] if t>1. else -1.
    end.terminal = True
    end.direction = -1
    b = rc+l
    res = solve_ivp(rhs,[0.,20.],[b,0.,1.,0.,0.],
                    events=end,rtol=8e-12,atol=1e-14,method="DOP853")
    assert res.success and len(res.t_events[0])==1
    r,v,p,q,s = res.y_events[0][0]
    assert abs(r-b)<1e-9 and abs(v)<1e-8
    T = res.t_events[0][0]
    a = jet(r,d,h)[0]
    tE = (-q/a)/(-jet(b,d,h)[0])
    return 2*np.pi/T,s/(2*np.pi),4*np.pi**2*tE/T**3

for d in (.009,.003,.001):
    h = np.sqrt(d)*.82
    for ratio in (.16,2.8):
        l = h*ratio
        o,x,w = ret(d,h,l)
        _,_,ref = ret(0.,h,l)
        lo,xl,_ = ret(d,h,.999*l)
        hi,xh,_ = ret(d,h,1.001*l)
        fd = (lo-hi)/(xh-xl)
        print(f"delta={d:.3f} l/h={ratio:.2f} I={x:.7g} twist={w:.5f} diff={fd:.5f} star={ref:.5f} scaled_error={abs(w-ref)*x/d:.6f}")
        assert abs(fd-w)<2e-4 and ref>0 and abs(w-ref)*x/d < 2.
        if ratio<1.:
            assert w<-.2
        else:
            assert w>.1
print("PASS a narrow density change can reverse the twist. Retaining the stellar sign fails.")

"""Angle records along actual stellar orbits against independent turning quadrature."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star

def turns(track):
    z = track[0]+1j*track[1]
    v = np.angle(z[:-1]/z[1:])
    assert max(abs(v))<1.52
    return np.sum(v)/(2*np.pi)

for k in (1.07,2.,3.28):
    star = Star(k)
    for c in (.62,1.35):
        j,e1,x1,h1 = star.orbit(c,1.25*c)
        _,e2,x2,h2 = star.orbit(c,2.27*c)
        assert h2>h1 and x2>x1
        def ode(t,z):
            r = z[[0,4]]
            _,m,rho = star.values(r)
            acc = j*j/r**3-m/r**2
            der = -3*j*j/r**4+2*m/r**3-rho
            return z[1],acc[0],z[3],der[0]*z[2],z[5],acc[1]
        # The tangent to the inner orbit is deliberately chosen to have an
        # energy component. It experiences a secular shear.
        T = 38.35*h2
        out = solve_ivp(ode,[0,T],[1.25*c,0.,.93,.37,2.27*c,0.],
                        t_eval=np.linspace(0,T,56001),method="DOP853",rtol=3e-11,atol=1e-13)
        assert out.success
        z = out.y
        p = turns(z[2:4])
        q = turns(z[:2]-z[4:6])
        bad = abs(q-T/h1)
        print(f"k={k:.2f} rc={c:.2f} T_in={h1:.5f} T_out={h2:.5f} chord={q:.4f} tangent={p:.4f} wrong_inner_error={bad:.3f}")
        assert abs(q-T/h2)<1.6 and abs(p-T/h1)<1.6 and bad>2 and abs(p-q)>2
print("PASS stellar chord and variational rotation. The inner frequency fails for the chord.")

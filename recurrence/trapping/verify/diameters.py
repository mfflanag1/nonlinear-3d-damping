"""Diameter shear from variational derivative versus Cartesian returns.
The angular projection is measured at the next apocenter in real time."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from orbits import Star

def radial(s,E):
    R=s.ra(E,0.)
    nu,_,m=s.passage(E,0.)
    # Variations of the transverse position and velocity at fixed E
    # for a unit change of initial angular momentum.
    def rhs(t,z):
        x,v,y,w=z
        c=s.Up(abs(x))/abs(x) if abs(x)>1.e-8 else 1./3
        return [v,-c*x,w,-c*y]
    T=np.pi/nu
    sol=solve_ivp(rhs,[0,T],[R,0.,0.,1/R],method='DOP853',rtol=1e-12,atol=2e-14)
    assert sol.success
    x,v,y,w=sol.y[:,-1]
    assert abs(x+R)<1.e-8 and abs(x*w-v*y-1)<1.e-8
    shear=-y/R/T
    # Independent Abel integral with regular upper end.
    def mean(l):
        def f(t):
            x=R-t*t
            return 2*t*x**l/np.sqrt(max(E-s.U(x),1e-30))
        return quad(f,0,np.sqrt(R),epsabs=1e-10)[0]
    return shear,abs(m-mean(2)/mean(0))
for k in [1.07,1.5,2.7,3.43]:
    star=Star(k)
    rows=[]
    for E in [-.9,-.8,-.64]:
        a,err=radial(star,E)
        nu,rate,m=star.passage(E,1.e-4)
        der=(star.passage(E+1e-4,0.)[0]-star.passage(E-1e-4,0.)[0])/2.e-4
        rows.append([a,abs(rate/1.e-4-a),err,der])
    a,error,abel,der=np.array(rows).T
    print('k %.2f min twist %.6g shear error %.2g Abel error %.2g max radial slope %.4g'%
          (k,a.min(),error.max(),abel.max(),der.max()))
    assert a.min()>.02 and der.max()<-.13
    assert error.max()<1.e-6 and abel.max()<1.e-7
# Control in the harmonic field: all radial frequencies are equal.
t=np.pi*np.sqrt(3.)
end=solve_ivp(lambda t,z:[z[1],-z[0]/3],[0,t],[0.,1.],
              method="DOP853",rtol=1.e-12,atol=1.e-14).y[0,-1]
assert abs(end)<1.e-10
print('PASS diameter shear, Abel mean and radial dephasing. Harmonic control has zero twist.')

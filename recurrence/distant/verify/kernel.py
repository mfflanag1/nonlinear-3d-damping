"""Direct two-time (r_s,r_t) kernel in a time-dependent stellar well.
Integrate a continuum grid in launch energy including its variational
equation. Find target-radius intersections by piecewise Hermite interpolation.
The smooth forcing here tests the cancellation, not membership in the PDE class.
"""
import numpy as np
from scipy.interpolate import CubicSpline,CubicHermiteSpline
from scipy.integrate import solve_ivp
from star import Star

s=Star(1.5)
nodes=np.linspace(.22,6.5,6200)
U=CubicSpline(nodes,s.values(nodes)[0])
j=.55
r0=1.55
target=2.21
a=U(target)+.5*(j/target)**2+.0002
b=-.465
times=[94.,188.,376.]
def kernel(n):
    E=np.linspace(a,b,n)
    v=np.sqrt(2*(E-U(r0))-(j/r0)**2)
    def rhs(t,x):
        r,w,y,z=x.reshape(4,-1)
        D=2.e-6*np.sin(.27*t)
        return np.r_[w,j**2/r**3-U(r,1)+D*r,z,(-3*j**2/r**4-U(r,2)+D)*y]
    sol=solve_ivp(rhs,(0,times[-1]),np.r_[r0+0*v,v,0*v,1/v],method='DOP853',
                    t_eval=times,rtol=4.e-9,atol=3.e-11)
    assert sol.success
    vals=[]
    for t,X in zip(times,sol.y.T):
        r,w,y,z=X.reshape(4,-1)
        R=CubicHermiteSpline(E,r-target,y)
        W=CubicHermiteSpline(E,w,z)
        roots=R.roots(extrapolate=False)
        vel=W(roots)
        der=R(roots,1)
        assert (vel*der<0).all()
        assert (vel[1:]*vel[:-1]<0).all()
        sig=(vel/abs(der))
        vals.append([len(roots),sum(sig),sum(abs(sig)),min(abs(vel))])
    return np.array(vals)
m1=kernel(601)
m2=kernel(1201)
assert np.array_equal(m1[:,0],m2[:,0])
assert np.max(abs(m1[:,1:3]-m2[:,1:3]))<.0001
for T,(n,sg,ab,mn) in zip(times,m2):
    print(f"T={T:.0f} roots={n:.0f} signed kernel={sg:.6f} unsigned={ab:.6f} slowest arrival={mn:.5f}")
assert min(m2[:,2])>.02 and m2[-1,0]>3*m2[0,0] and abs(m2[-1,1])<.05*m2[-1,2]
print("PASS opposite arrival signs and kernel cancellation. Unsigned summation stays large.")

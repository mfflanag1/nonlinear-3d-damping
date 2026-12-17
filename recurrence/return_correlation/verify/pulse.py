"""Integrate in the plane through a moving central pulse, including its actual torque-free path.
The limiting formula uses a straight line. The solver uses both components of position and velocity.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from orbits import Orbit

eps, Q = .09, 5.
width=.17
t,wg=roots_legendre(160)
norm=width*(wg@np.maximum(1-t*t,0.)**5)
def gamma(u):
    return np.maximum(1-(u/width)**2,0.)**5/norm
def beta(r):
    return np.maximum(1-(2*r-3)**2,0.)**6

def measure(st,d,z,sign):
    E=st.u0+.48
    ell=d*d*z
    om=st.freq(E,ell)
    a,_=st.turns(E,ell)
    v0=np.sqrt(2*(E-st.u0))
    shift=sign*1.47/v0
    # tau=(time - pulse center)/d. Extrapolate to the beginning of the pulse.
    start=np.array([a,0.,0.,np.sqrt(ell)/a,0.,0.])
    def rhs(q,state,on):
        Y,V=state[:2],state[2:4]
        r=np.linalg.norm(Y)
        b=eps*d/Q*gamma(q)*beta(r/d) if on else 0.
        work=b*np.dot(Y,V)/r
        return d*np.r_[V,(b-st.slope(r))*Y/r,work,q*work]
    def integ(lo,hi,s,on):
        sol=solve_ivp(rhs,(lo,hi),s,method='DOP853',args=(on,),
                      max_step=abs(hi-lo)/42,rtol=3.e-13,atol=2.e-16)
        assert sol.success
        return sol.y[:,-1]
    before=integ(-shift,-width,start,False)
    out=integ(-width,width,before,True)
    def energy(y):
        return .5*(y[2:4]@y[2:4])+st.pot(np.linalg.norm(y[:2]))
    def momentum(y):
        return y[0]*y[3]-y[1]*y[2]
    assert abs(energy(out)-E-out[4])<3.e-13
    assert abs(momentum(out)-np.sqrt(ell))<5.e-14
    # The leading comparison keeps the impact parameter and the sign of the radial leg.
    q=width*t
    R=np.sqrt(z/v0**2+v0**2*(q+shift)**2)
    kernel=gamma(q)*beta(R)*v0**2*(q+shift)/R
    B=width*(wg@kernel)
    scale=eps*d*d/Q
    T=.35*Q/d
    W1=T*out[4]-d*out[5]
    direct=out[4]/scale
    weighted=W1/(scale*T)
    # A different coefficient is obtained by dropping the impact parameter.
    blank=width*(wg@(gamma(q)*beta(v0*abs(q+shift))*v0*np.sign(q+shift)))
    assert abs(blank-B)>.01 and (weighted*B)>0.
    return om, direct, B, abs(B-direct), abs(B-weighted), abs(B-blank)

for k in [1.14,1.7,3.19]:
    st=Orbit(k)
    for sign in [1,-1]:
        last=1.
        for d in [.048,.024,.012,.006]:
            om,actual,ballistic,error,errw,wrong=measure(st,d,.22,sign)
            print("k %.2f d %.3f x %.6f work %+.7f straight %+.7f abs %.2e weighted %.2e zero-impact diff %.2e"%
                  (k,d,om,actual,ballistic,error,errw,wrong))
            assert max(error,errw)<.32*last
            last=max(error,errw)
        assert last<4.e-5 and wrong>last*500
print("PASS actual two-leg work, time weight, angular momentum and zero-impact control")

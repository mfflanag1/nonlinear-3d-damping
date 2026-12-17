"""Integrate the Cartesian work geometry in the Lane-Emden potential.
Changing impact parameter and speed changes residence time drastically.
"""
from radialclock import Star,np,solve_ivp,brentq
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
star=Star(1.82)
x=np.geomspace(1.e-6,1.5,4000)
coef=CubicSpline(x,star.sol(x)[1]/x)
def force(r):return -1/3 if r<1.e-6 else float(coef(r))
def test(R,v):
    def rhs(t,Y):
        X=Y[:2]
        return np.r_[Y[2:],X*force(np.linalg.norm(X))]
    sol=solve_ivp(rhs,(0.,.25),[R*.22,0.,0.,v],method='DOP853',
                  dense_output=True,rtol=1.e-12,atol=1.e-15)
    assert sol.success
    def gate(t):return np.linalg.norm(sol.sol(t)[:2])-2*R
    end=.25 if gate(.25)<0 else brentq(gate,0.,.25,xtol=1.e-15)
    signed=quad(lambda t:np.linalg.norm(sol.sol(t)[2:]),0.,end,epsabs=1.e-14)[0]
    assert .02<signed/R<3.
    return signed/R,end/R
for R in (1.e-2,1.e-4,1.e-6):
    fast=test(R,.95)
    slow=test(R,R)
    print('radius %.1e fast length %.5f slow length %.5f unweighted time %.5g'%(
          R,fast[0],slow[0],slow[1]))
    assert slow[1]>20 and fast[1]<3.
assert slow[1]>1.e5
print('PASS Cartesian speed-weighted residence, dropping the speed gives unbounded scale ratios')

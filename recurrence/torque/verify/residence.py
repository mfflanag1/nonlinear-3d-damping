"""Physical-time weights in a sharp test of the residence estimate."""
import numpy as np
from scipy.integrate import quad
from turns import Star
from scipy.special import roots_legendre
def mean(h,e,p):
    # eccentric anomaly u, with the apsis at R = 1
    def integrand(v):
        u=np.sqrt(h)*np.sinh(v)
        return (1-e*np.cos(u))*np.sqrt(h)*np.cosh(v)/(h+2*e*np.sin(u/2)**2/(1-e))**p
    return quad(integrand,0.,np.arcsinh(np.pi/np.sqrt(h)),epsabs=1.e-10,epsrel=1.e-11)[0]/np.pi
for e in (.18,.51):
    vals=[]
    for mh in (3,6,9,12):
        h=10.**(-mh)
        vals.append([mean(h,e,.5),mean(h,e,1.)])
    a,b=np.array(vals).T
    slope=(a[-1]-a[-2])/np.log(1000)
    pred=(1-e)*np.sqrt(2*(1-e)/e)/(2*np.pi)
    print('ecc',e,'weighted',*(f'{u:.4f}' for u in a),
          f'log slope {slope:.6f} predicted {pred:.6f} stronger singularity growth {b[-1]/b[0]:.2f}')
    assert abs(slope/pred-1)<1.e-5 and b[-1]>10000*b[0]
# The coefficient used to detect a fast radial response is calculated
# from a physical radial density integral and its integral by parts.
for k in (1.15,2.,3.25):
    star=Star(k)
    u,w=roots_legendre(200)
    x=.83+.08*u
    theta,du=star.sol(x*star.R)
    rho=theta**star.n
    drho=star.R*star.n*theta**(star.n-1)*du
    chi=np.exp(1-1/(1-u*u))
    dchi=-chi*2*u/(1-u*u)**2
    one=w@(rho*dchi)
    two=-.08*w@(drho*chi)
    wrong=w@dchi
    print(f'k {k} density slope probe {one:.6e} relative mismatch {abs(one/two-1):.2e} flat control {wrong:.2g}')
    assert abs(one/two-1)<1.e-9 and one>0 and abs(wrong)<1.e-12
print('PASS logarithmic residence, radial response, steeper weight and uniform-density controls')

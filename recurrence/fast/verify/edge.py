"""Moment bounds for a translated cutoff and excised low angular momentum.
Integrate over the physical velocity ball instead of evaluating the Taylor bound."""
import numpy as np
from scipy.integrate import quad
for k in [1.02,1.3,1.81,2.0,3.4]:
    ratios=[]; controls=[]; shell=[]
    for d in 10.**np.arange(-2,-7,-1):
        # x is the energy deficit. Divide the kinetic remainder by d^2.
        def taylor(x):
            return np.sqrt(1-x)*x**k*(np.expm1(k*np.log1p(d/x))-k*d/x)/d**2
        # Integrate in log deficit to resolve the steep edge for k near one.
        ratios.append(quad(lambda t:taylor(np.exp(t))*np.exp(t),np.log(2*d),0,
                           epsabs=1e-8,limit=100)[0])
        controls.append(taylor(2*d))
        # actual outer layer beyond the original support, rescaled to fixed width
        shell.append(quad(lambda u:np.sqrt(1+d*u)*(d*(1-u))**k*d,0,1,
                          epsabs=1e-30)[0])
    fit=np.log10(shell[-2]/shell[-1])
    print("k %.2f max bulk ratio %.6g edge exponent %.5f pointwise ratio %.3g"%
          (k,max(ratios),fit,controls[-1]))
    assert abs(fit-k-1)<1.e-4 and min(ratios)>0 and max(ratios)<5
    if k<1.5: assert controls[-1]>100
# Exact cut-cylinder intersection with unit velocity ball in the phase volume.
def missing(r,j):
    return 1. if r<=j else -np.expm1(1.5*np.log1p(-(j/r)**2))
ans=[]
for j in [.02,.01,.005,.0025]:
    a=quad(lambda r:r*r*missing(r,j)**1.2,0,1,points=[j],epsabs=1e-13)[0]
    ans.append(a**(5/6))
exponent=np.log2(ans[-2]/ans[-1])
print("L^6/5 exponent %.6f volume-ball control error %.4f"%(exponent,abs(2.5-exponent)))
assert 1.95<exponent<2.02 and abs(2.5-exponent)>.45
print("PASS both sides of the cutoff, velocity cylinder and false bounded Hessian")

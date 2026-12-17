"""Minimize over an entire cone of monotone step functions. No ansatz for the optimizer."""
import numpy as np
from scipy.optimize import minimize, LinearConstraint, Bounds
def conesolve(k,n):
    edges=np.linspace(0.,1.,n+1)
    W=np.stack([np.diff(edges),np.diff(edges**2)])
    target=np.array([1/(1+k),1/(1+2*k)])
    mono=-np.diff(np.eye(n),axis=0)
    bad=W.T@np.linalg.solve(W@W.T,target)
    sol=minimize(lambda x:.5*x@x+1.e-16,np.ones(n)*target[0],jac=lambda x:x,
            method='SLSQP',constraints=[LinearConstraint(n*W,n*target,n*target),
                    LinearConstraint(mono,0,np.inf)],bounds=Bounds(0,np.inf),
            options={'ftol':3.e-11,'maxiter':100})
    assert sol.success and max(abs(W@sol.x-target))<2.e-10
    assert max(np.diff(sol.x))<1.e-9
    return sol.x,bad
for k in (1.15,1.5,2.5,3.35):
    r=3*(1+k)/(2*(1+2*k))
    h=2/(r*(1+k))
    base=1/((k+1)*(k+2))
    B=base-h*h*r/6
    errors=[]
    for n in (38,76,152):
        x,bad=conesolve(k,n)
        y=(np.arange(n)+.5)/n
        ideal=h*np.maximum(1-y/r,0)
        val=base-.5*(x@x)/n
        errors.append(abs(B-val))
    cost=max(abs(x-ideal))
    negative=min(bad)
    print('k %.2f  B2 %.9f  cost error %.2e  ratio %.2f  shape %.2e  signed control %.5f'%
          (k,B,errors[-1],errors[0]/errors[-1],cost,negative))
    assert errors[-1]<1.e-5 and errors[0]>10*errors[-1]
    assert negative<-.004 and cost<3.e-4 and .5*(bad@bad)/n<.5*(x@x)/n
print('PASS optimum for square constraint, refinement and inadmissible signed regression')

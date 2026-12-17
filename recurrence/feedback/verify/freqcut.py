"""Resolve the frequency divisor in E directly with adaptive panels."""
import numpy as np
from scipy.integrate import quad
def integral(delta,power,twist):
    center=-.34
    O=lambda x: (-2*x)**1.5
    def detune(u):
        return O(center+u)-O(center) if twist else u*u
    def f(u):
        D=detune(u)
        if power==0: return np.exp(-(D/delta)**2)
        # Smooth alternative to the truncated inverse d/(d^2+delta^2)
        if power==2: return (D/(D*D+delta*delta))**2
        return ((delta*delta-D*D)/(D*D+delta*delta)**2)**2
    # geometric panels give the peak and the algebraic tails independent coverage
    ends=[0]+list(np.geomspace(delta*.01,.08,50))
    return sum(quad(lambda x:f(x)+f(-x),l,r,epsabs=1.e-10,epsrel=1.e-10)[0]
               for l,r in zip(ends,ends[1:]))
def rates(twist):
    results=[]
    for h in (1.e-4,1.e-5,1.e-6):
        vals=[integral(h,p,twist)**.5 for p in (0,2,4)]
        print('twist',twist,'width %.0e'%h,'norms',*(f'{x:.5g}' for x in vals))
        results.append(vals)
    return np.log10(np.array(results[0])/results[-1])*.5
exponents=rates(True)
degenerate=rates(False)
print('orders',*(f'{v:.5f}' for v in exponents),'fault',*(f'{v:.5f}' for v in degenerate))
assert np.max(abs(exponents-[.5,-.5,-1.5]))<.003
assert np.min(abs(degenerate-exponents))>.20
print('PASS strip, inverse, differentiated inverse, quadratic contact breaks each norm')

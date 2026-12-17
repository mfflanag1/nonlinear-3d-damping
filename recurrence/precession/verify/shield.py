"""Interior Newton moments of a ring response. Integrate directly over orientations and anomalies."""
import numpy as np
from scipy.special import roots_legendre,eval_legendre
from scipy.integrate import quad
z,wz=roots_legendre(13)
p,wp=roots_legendre(170)
phi=p*np.pi
beta=np.arange(36)*2*np.pi/36
s,u,omega=.887,.20,1.17
x=1-z[:,None]**2
W=wz[:,None]/(2*len(beta))*(1+.6*x*np.cos(2*beta))
Q=x*np.sin(2*(beta+omega*u))
def signed(e,l,clock,extra):
    r=(1+e)/(1+e*np.cos(phi))
    w=wp*r**clock
    w=w/sum(w)
    # Differential of the actual Legendre reading at the final phase.
    def test(phase):
        dot=np.sqrt(x[:,:,None])*np.cos(beta[:,None]+phase-phi)
        return eval_legendre(l,dot)@(w*r**(-l-1-extra))
    h=.00004
    return np.sum(W*Q*(test(omega*s+h)-test(omega*s-h)))/(2*h)
for ecc in (.26,.54,.75):
    for l in (2,4):
        ok=signed(ecc,l,2,0)
        wrong=signed(ecc,l,0,0)
        power=signed(ecc,l,2,1)
        print(f'e {ecc:.2f} l {l} interior {ok:.2g} wrong clock {wrong:.3g} wrong power {power:.3g}')
        assert abs(ok)<2.e-10 and min(abs(wrong),abs(power))>1.e-8
# Angular overlap at finite penetration using the exact two branches of the Newton kernel.
def cap(e,b):
    R=1-b
    pmax=np.arccos((R*(1+e)-1)/e)
    def gap(phi):
        r=R*(1+e)/(1+e*np.cos(phi))
        return r*r*np.cos(2*phi)*(1/r**3-r*r)
    return quad(gap,0,pmax,epsabs=1e-15)[0]
b=2.**(-np.arange(7,17))
M=np.array([cap(.44,t) for t in b])
exponent=np.log2(M[-2]/M[-1])
assert abs(exponent-1.5)<.001 and M[-1]/b[-1]**2>500
print('cap power %.6f false quadratic constant %.1f'%(exponent,M[-1]/b[-1]**2))
# The analytic formula tested at intermediate phases, including the endpoint term.
errors=[]
wrong=[]
for s in np.linspace(.3,7.,59):
    direct=quad(lambda u:(s-u)*np.cos(2*u)*np.cos(4*s-2*u),0,s)[0]
    base=s*s/4*np.cos(4*s)
    ans=base+s*np.sin(4*s)/8+(np.cos(4*s)-1)/32
    errors.append(abs(direct-ans))
    wrong.append(abs(direct-(base+(1-np.cos(4*s))/32)))
print('endpoint formula error %.2g omitted term %.3f'%(max(errors),max(wrong)))
assert max(errors)<1.e-12 and max(wrong)>.5
print('PASS interior silence, cap scaling and endpoint integral with wrong-clock and wrong-power controls')

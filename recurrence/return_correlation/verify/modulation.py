"""Check the transported modulation and fixed-tilt rectangle in a kicked integrable chart.
This is a canonical slice model, with uniform volume and no numerical orbit interpolation.
"""
import numpy as np
twopi=2*np.pi
def run(d,Q,n=141):
    x0=twopi*(np.arange(n)[:,None]+.17)/n
    theta=twopi*(np.arange(n)[None,:]+.42)/n
    x=np.broadcast_to(x0,(n,n)).copy()
    th=np.broadcast_to(theta,(n,n)).copy()
    v=1./d
    W0=0.
    W1=0.
    terminal=Q*v
    a=max(1,int(.19/(d*d*Q)))
    j=max(1,int(.23/(d*Q*Q)))
    # The designed forcing has a coherent part to prevent square-root cancellation.
    for i in range(Q):
        th+=.5*v*x
        k=.36*d*d*(1.+.5*np.sin(th))
        x+=k
        th+=.5*v*x
        W0+=k
        W1+=(terminal-(i+.5)*v)*k
    assert np.max(abs(th-theta-terminal*x0-W1))<1.e-9
    assert np.max(abs(x-x0-W0))<1.e-11
    # Direct physical product, with carrier retained versus dropped or flipped.
    launch=np.exp(1j*(a*x0+j*theta))
    def phase(offset):
        return np.exp(1j*((a-offset*j*terminal)*x+j*th))
    def error(h):
        return np.mean(abs(h-launch))
    correct=error(phase(1))
    missing=error(phase(0))
    flipped=error(phase(-1))
    edge=abs(a)*np.max(abs(W0))+abs(j)*np.max(abs(W1-terminal*W0))
    # Enlarging both indices outside the rectangle changes the phase visibly.
    large=np.mean(abs(np.exp(1j*Q*Q*((a-j*terminal)*x+j*th))-launch**(Q*Q)))
    assert correct<=edge+1.e-8 and max(correct,edge)<.3
    assert min(missing,flipped)>1 and large>5*correct
    print("d=%.6f Q=%d indices %d %d matched %.6f triangle %.6f miss %.4f flipped %.4f enlarged %.4f"%
          (d,Q,a,j,correct,edge,missing,flipped,large))
for d,Q in [(.001,5),(.0005,7),(.00025,8)]:run(d,Q)
# Small amplitude but unbounded derivative of the displacement.
h=.001
for nu in (1200,120000,12000000):
    t=np.linspace(.17,.38,756)
    D=lambda x:h*np.sin(nu*x)
    diff=max(abs(D(t+h)-D(t)))
    rms=np.sqrt(np.mean((nu*h*np.cos(nu*t))**2))
    print("nu",nu,"increment %.6f derivative rms %.4f"%(diff,rms))
assert rms>1000 and diff<=2*h
print("PASS transported tilt, radius controls and rapid small deviations")

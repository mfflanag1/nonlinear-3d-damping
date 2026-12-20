"""Read the regenerated trial. Values in traces.npz are scaled integers."""
import sys
from pathlib import Path
import numpy as np
from star import demand

HERE = Path(__file__).resolve().parent

def coefficients(archive):
    """Convert the first two principal midpoint tables to the exact start format."""
    p = archive["primary"]
    traces = archive['trace'][:2,p].reshape(24,-1)
    lines = [str(archive['alpha']), " ".join(map(str,archive["grid"]))]
    lines.extend(" ".join(map(str,row)) for row in traces)
    return "\n".join(lines)+"\n"

def evaluate(archive,s,t,*,circle=False):
    """Return the trial coefficients in the order of archive['indices'].

    s is unscaled slow time. t is the normalized squared-turn ratio, divided
    by its slice endpoint. circle=True applies the circular repair on the
    principal ray. This evaluator is binary64 and is outside the proof.
    """
    trace = archive['trace']
    nodes = archive['grid']/(1<<40)
    delta = 1/(20*(archive['alpha']/(1<<40)))
    demand(0<=s<=len(trace)*delta and 0<=t<=1,"reconstruction domain")
    x = s/delta-.5
    if x<=1:
        data = trace[0]+x*(trace[1]-trace[0])
    elif x>=len(trace)-1:
        data = trace[-1]+(x-len(trace)+1)*(trace[-1]-trace[-2])
    else:
        i = int(np.floor(x))
        f = x-i
        a = trace[i]
        b = trace[i+1]
        slope_a = (b-trace[i-1])*.5 if i>1 else trace[1]-trace[0]
        slope_b = (trace[i+2]-a)*.5 if i+2<len(trace) else b-a
        data = (1-f)**2*((1+2*f)*a+f*slope_a)+f**2*((3-2*f)*b-(1-f)*slope_b)

    off = min(max(np.searchsorted(nodes,t,side="right")-2,0),len(nodes)-4)
    x = nodes[off:off+4]
    q = (data[:,off:off+4,0]+1j*data[:,off:off+4,1])/(1<<48)
    if circle:
        q[archive["primary"]] *= (1-t)/(1-x)
    factors = [np.prod([(t-v)/(u-v) for v in x if v!=u]) for u in x]
    return q@factors

def check(path):
    with np.load(path) as archive:
        sample = coefficients(archive)
        demand(sample==(HERE/'start.dat').read_text(),'dyadic launch replay')
        demand(archive['trace'].shape==(240,103,24,2),'trial dimensions')
        idx = archive["indices"]
        demand(len(set(map(tuple,idx)))==103,'duplicate trial entries')
        demand(len(set(map(tuple,idx[:,:2])))==63,'reduced rays')
        delta = 1/(20*(archive['alpha']/(1<<40)))
        circle = evaluate(archive,delta/2,1.)
        repaired = evaluate(archive,delta/2,1.,circle=True)
        demand(2**-33<circle[0].imag<2**-31 and repaired[0]==0,'circular trace')
        for i,j in ((0,0),(1,23),(48,11),(80,12),(239,0)):
            y = evaluate(archive,(i+.5)*delta,archive['grid'][j]/(1<<40))
            z = archive["trace"][i,:,j]
            demand(np.max(abs(y-(z[:,0]+1j*z[:,1])/(1<<48)))<1.e-12,'knot check')
    print('PASS regenerated trial 240 x 103 x 24 complex pairs and exact start.dat match')

if __name__=="__main__":
    check(Path(sys.argv[1]))

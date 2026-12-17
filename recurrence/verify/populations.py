"""Narrow regular populations using direct trajectories and Chebyshev
probes. Identity metric on the probes tests inertia, not growth rates."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star

def mean(s,lo,hi):
    j2=2*(s.U(hi)-s.U(lo))/(1/lo**2-1/hi**2)
    assert s.U(lo)+.5*j2/lo**2<0.
    def ode(t,y):
        r,w=y[:2]
        return np.r_[w,s.acc(np.array([r,0.,0.]))[0]+j2/r**3,
                     np.polynomial.chebyshev.chebvander(r-1,5)[0]]
    def end(t,y): return y[1]
    end.direction=-1
    end.terminal=True
    sol=solve_ivp(ode,[0,18],np.r_[lo,0.,np.zeros(6)],rtol=3e-11,
                  atol=1e-13,events=end,method='DOP853')
    assert sol.status==1 and abs(sol.y[0,-1]-hi)<3e-9
    return sol.y[2:,-1]/sol.t[-1],j2

for k in [1.05,1.5,2.5,3.45]:
    s=Star(k)
    def form(p,width):
        means,j2=zip(*(mean(s,p[0]+dx*width,p[1]+dy*width)
                       for dx in [-1.,1.] for dy in [-1.,1.]))
        M=np.array(means)
        return .25*M.T@M/sum(j2)
    def pair(h):
        A=form((.47,.78),h)
        B=form((1.04,1.32),h)
        assert np.linalg.eigvalsh(A+B)[0]>-1e-12
        return A-B
    limit=pair(0.)
    vals=np.linalg.eigvalsh(limit)
    assert vals[0]<-.1 and vals[-1]>.1 and np.max(abs(vals[1:-1]))<1e-11
    errors=[]
    for width in [.04,.02,.01]:
        A=pair(width)
        lam=np.linalg.eigvalsh(A)
        assert lam[0]<-.1 and lam[-1]>.1
        errors.append(np.linalg.norm(A-limit,ord=2))
    print("k %.2f limiting pair %.5g %.5g errors"%(k,vals[0],vals[-1]),
          ' '.join('%.4g'%a for a in errors))
    assert min(np.array(errors[:-1])/errors[1:])>3.6
print('PASS spin-normalized signed populations approach rank two. Adding loses the negative branch.')

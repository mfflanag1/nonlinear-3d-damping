"""Check the dilation against scaling both turns explicitly and by the Lie
bracket of the unscaled physical equations. Includes an exterior crossing."""
from chart import Chart
import numpy as np

def d5(fn,h):
    return (8*(fn(h)-fn(-h))-(fn(2*h)-fn(-2*h)))/(12*h)
good=[]
bad=[]
for k in (1.5,1.68,2.,2.5):
    M=Chart(k)
    rows=[(0.,1.75,.33),(.1,3.,.61),(.51,8.6,.11),
          (2.0,2.24,.42),(.012,.094,.71),(.35,50.,.6)]
    if k>1.69: rows=rows[:-1]
    for a,c,f in rows:
        z=M.orbit(a,c,f)
        A=M.X(z)
        D=M.Dflow(z)
        formula=(1.-A[1]/z[1])*D
        direct=d5(lambda t:M.orbit(a*np.exp(2*t),c*np.exp(2*t),f),.0004)
        shift=d5(lambda t:M.X(z+t*D),.0005)
        Lie=shift-M.delta(z)@A
        control=shift+M.delta(z)@A
        worst=max(np.linalg.norm(Lie-formula)/np.linalg.norm(formula),
                  np.linalg.norm(direct-A)/np.linalg.norm(A))
        wrong=np.linalg.norm(control-formula)/np.linalg.norm(formula)
        good.append(worst)
        bad.append(wrong)
        print(f"k={k:.2f}  a={a:.4f} c={c:.4f} (1-q)/c={(1.-A[1]/z[1])/c:.6f} worst={worst:.2g} plus={wrong:.2g}")
        assert 1.-A[1]/z[1]>0
assert max(good)<2e-5 and min(bad)>.1
print("PASS sampled dilation and signed commutator, including radial, small and nearly circular turns")

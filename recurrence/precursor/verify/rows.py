"""One fixed angular momentum, j x=lambda. Assemble radial rows directly
from a grid of inverse physical orbits. The flat control removes oscillation
between rows while retaining all norms.
"""
import numpy as np
from scipy.optimize import brentq
from chart import chart
def experiment(k):
    M,E,L,oe,om,oval,inverse,x,rr=chart(k)
    a,b=om(E+.031),om(E-.031)
    assert a<b
    mid=om(E)
    def gram(N,nr):
        lam=N*mid
        j=np.arange(np.ceil(lam/b),np.floor(lam/a)+1)
        r=np.linspace(.21,1.42,nr)
        floor=(M.B(r*r)+L)/(2*r*r)
        A=np.zeros((len(j),nr))
        for row,m in enumerate(j):
            target=lam/m
            e=brentq(lambda y:om(y)-target,E-.032,E+.032)
            keep=floor<e
            theta=inverse(r[keep],np.sqrt(2*(e-floor[keep])))[1]
            A[row,keep]=target*np.sin(m*theta)/(np.pi*r[keep])
        G=A@A.T*(r[1]-r[0])
        return len(j),np.linalg.eigvalsh(G)[-1],np.trace(G)
    vals=[gram(n,15000) for n in (96,192,384,768)]
    check=gram(768,31000)
    gap=abs(check[1]/vals[-1][1]-1)
    g=np.array(vals)
    print(f"k={k:.2f} rows={len(g):d} groups sizes="+",".join(map(str,g[:,0].astype(int)))
          +" top="+",".join(f"{v:.5f}" for v in g[:,1])
          +f" rank_one_ratio={g[-1,2]/g[-1,1]:.3f} grid={gap:.5f}")
    assert max(g[:,1])/min(g[:,1])<2.3
    assert g[-1,2]/g[-1,1]>6 and gap<.09
for k in (1.21,2.15,3.2):
    experiment(k)
print("PASS fixed angular momentum Bessel matrices, grid refinement and coherent row control")

"""Tuning one scalar at one observer and checking other observers.
Axes and the second-degree and spin components of the launch stay fixed.
"""
from area import test, Trial, redirect_stdout, StringIO, np
from scipy.optimize import brentq

def trial(L,cells,occ,n):
    with redirect_stdout(StringIO()):
        c=Trial(L,cells,occ,n)
    count=n*n
    h=np.zeros_like(c.seed)
    for sign in (-1,1):
        h[c.basis.index((6*sign,6)),:count]=(c.j*abs(c.b))[:count]
    assert not h[c.l<=2].any()
    def value(index,s):
        c.c=index
        A,Q,W,S,B,sh,cl,_=test(c,s,2,h)
        assert cl<1.e-8 and sh<-.1
        return A
    anchor=count//2
    zero=brentq(lambda s:value(anchor,s),0,2.e-4,xtol=1.e-13)
    print(f'L={L} cells={cells} patches {n}x{n} central zero {zero:+.10e}',flush=True)
    data=[]
    for i in [0,n-1,anchor,count-n,count-1]:
        v0=value(i,0.)
        v=value(i,zero)
        data.append(v)
        print(f'  i={i:2d} before {v0:+.8e} after {v:+.8e}',flush=True)
    assert abs(data[2])<1.e-10
    return np.array(data)

if __name__=='__main__':
    for v in [(12,220,18,3),(12,440,32,3),(16,440,32,3),(12,440,32,5)]:
        data=trial(*v)
        assert data[0]>2.e-6 and data[1]>3.e-7 and data[-2]<-7.e-7 and data[-1]<-2.e-6
        if v==(12,440,32,3): reference=data
        if v==(16,440,32,3): assert max(abs(data-reference))<1.e-10
    print("PASS central tuning and opposite off-center residuals under refinement")

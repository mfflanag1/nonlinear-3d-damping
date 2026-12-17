"""Inverse density law using the Lane-Emden frequency on a regular slice.
Differentiate root solves in physical time and angle. Test loss of monotonicity.
"""
from actions import table,np,CubicSpline
from scipy.optimize import brentq
def trial(k):
    _,E,om,_,_=table(k)
    x=np.linspace(.028,.118,801)
    O=CubicSpline(E(x),om(x))
    em=E(.073)
    eps=.00019
    # q=sin(theta); constant amplitude on the local patch.
    c=1/abs(O(em,1))
    tau=.78*c
    T=tau/eps
    def level(t,theta):
        def gap(G):return G-em-eps*np.sin(theta-t*O(G))
        return brentq(gap,em-1.2*eps,em+1.2*eps,xtol=5.e-16)
    errs=[];wrong=[];shifts=[]
    for p in np.linspace(-np.pi,np.pi,43):
        angle=p+T*O(em)
        H=level(T,angle)
        def derivative(f,h=.00006):return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
        dt=derivative(lambda x: level(T+x,angle))
        da=derivative(lambda x: level(T,angle+x))
        errs.append(abs(dt+O(H)*da)/eps)
        wrong.append(abs(dt-O(H)*da)/eps)
        shifts.append(abs(dt+O(em)*da)/eps**2)
    def extrema(ratio):
        time=c*ratio/eps
        eng=em+eps*np.linspace(-4.,4.,1501)
        z=-np.sign(O(em,1))
        phase=time*O(em)+(0 if z==1 else np.pi)
        law=(-eng+eps*np.sin(phase-time*O(eng)))**k
        return max(np.diff(law)/np.diff(eng))
    before=extrema(.95)
    after=extrema(1.05)
    print('k %.2f Burgers %.4g reverse %.4g freeze speed %.4g slopes %.5g %.5g'%(
        k,max(errs),max(wrong),max(shifts),before,after))
    assert max(errs)<2.e-5 and max(wrong)>1. and max(shifts)>.2
    assert before<-.01 and after>.01
for k in [1.07,1.5,2.5,3.1]:trial(k)
print('PASS inverse level transport, reversed speed and frozen energy fail, first slope reversal detected')

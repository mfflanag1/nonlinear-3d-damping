"""Inverse-level comparison, material test and cancellation in a smooth
launch. Use a nonsinusoidal profile and a negative delay. This tests the
geometric identities and controls, not nonlinear time evolution.
"""
from actions import table,np,CubicSpline,roots_legendre
def check(k):
    _,E,O,_,_=table(k)
    J=np.linspace(.03,.11,851)
    om=CubicSpline(E(J),O(J))
    e=E(.068)
    beta=om(e,1)
    def q(s):return .81*np.cos(s)+.17*np.sin(2*s)
    def dq(s):return -.81*np.sin(s)+.34*np.cos(2*s)
    theta=2*np.pi*np.arange(768)/768
    fold=1/max(beta*dq(theta))
    eps=.00044
    P=k*(-e)**(k-1)
    n=P*np.mean(q(theta)**2)
    g,w=roots_legendre(30)
    # Integrate directly between the transported law and the star.
    delta=(-e+eps*q(theta))**k-(-e)**k
    y=((-e)**k+.5*(1+g[:,None])*delta)
    ref=-y**(1/k)
    def cost(c,wrong=False):
        lo=e-3*eps
        hi=e+3*eps
        for _ in range(51):
            x=.5*(lo+hi)
            phase=theta+c*(om(ref if wrong else x)-om(e))/eps
            positive=(-x+eps*q(phase))**k<y
            hi=np.where(positive,x,hi)
            lo=np.where(positive,lo,x)
        return np.mean(delta*(w@(.5*(lo+hi)-e)))/(eps**2*n)
    base=cost(0.)
    wound=cost(.69*fold)
    locked=cost(.69*fold,True)
    score=.5*np.mean(delta*(w@q(theta+fold*(om(ref)-om(e))/eps)))/(eps*n)
    # Lower slope test fails well after the first zero of the slope.
    too_late=.5*np.mean(delta*(w@q(theta+5*fold*(om(ref)-om(e))/eps)))/(eps*n)
    def wash(eps,lock):
        a,b=E(.044),E(.091)
        x=np.linspace(a,b,26001)
        z=(x-a)/(b-a)
        test=.8*np.sin(z*np.pi)**6
        time=fold/eps
        v=test*(q(time*om(x)) if lock else 1.)
        delta=(-x+eps*v)**k-(-x)**k
        total=0.
        for t,h in zip(g,w):
            height=(-x)**k+.5*(1+t)*delta
            total+=h*np.mean(delta*q(time*om(-height**(1/k))))/(2*eps)
        return total/np.mean(test*k*(-x)**(k-1))
    small=wash(.00015,False)
    bad=wash(.00015,True)
    print('k %.2f cost %.9f to %.9f frozen %.6f fold %.6f late %.6f smooth %.2g locked %.5f'%(
          k,base,wound,locked,score,too_late,small,bad))
    assert abs(base-wound)<2.e-7 and abs(wound-locked)>.002
    assert .5<score<1.2 and abs(too_late)<.49
    assert abs(small)<1.e-4 and abs(bad)>.08
for k in [1.14,1.5,2.5,3.2]:check(k)
print('PASS inverse comparison cost at fixed energy, material overlap through fold, smooth versus wound launch')

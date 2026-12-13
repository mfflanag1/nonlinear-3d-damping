"""Check the second hidden test against period integrals and detect a sign error."""
from star import *
from scipy.fft import dct
def measure(a,b,n,K=1024):
    theta=(np.arange(K)+.5)*np.pi/K
    s=a+(b-a)*np.sin(theta/2)**2
    weight=Q(a,b,s)**(-.5)
    c=dct(weight,type=2)/K
    f=np.arange(1,96)
    tau=(theta*c[0]/2+(c[1:96]/f)@np.sin(np.outer(f,theta)))/2
    T=np.pi*weight.mean()
    assert abs(T-period(a,b))<2.e-8
    sigma=2*np.pi*n/T
    def project(v):
        return np.pi*np.mean(v*weight*np.cos(sigma*tau))
    base=project(1.)
    good=project(P(s,True)+sigma**2*s/2)
    bad=project(P(s,True)-sigma**2*s/2)
    return base,good,bad
for a,b in ((.03,.8),(.009,6.),(.0005,.99*S),(-.085,S)):
    for n in (1,3,7):
        base,good,bad=measure(a,b,n)
        print('a %+.5f b %.6f p %d control %+.8e'%(a,b,n,bad))
        assert abs(base)<2.e-8 and abs(good)<5.e-7
        if n==1: assert abs(bad)>.1
print('PASS both period tests by time quadrature, wrong-sign control detected.')

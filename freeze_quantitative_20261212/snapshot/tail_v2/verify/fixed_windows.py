"""Three fixed separated grid windows and signed-arc transversality."""
from star import *

def grid_period(low,high,sig):
    target=period(0.,(low+high)/2)
    p=round(target*sig/(2*np.pi))
    val=2*np.pi*p/sig
    return brentq(lambda b:period(0.,b)-val,low,high),val
def sweep(a,b):
    s=a+(b-a)*np.sin(np.pi/4*(1+xi))**2
    j=np.sqrt(a*(P(b)-P(a))*(-1)/(b-a)+P(a))
    return np.pi/2*j*(wt@(Q(a,b,s)**(-.5)/s))
def gradient(f,a,b):
    h=1.e-5
    return np.array([(f(a+h,b)-f(a-h,b))/(2*h),(f(a,b+h)-f(a,b-h))/(2*h)])

d=.54
c=S-d
eta=.024
for sig in [12000.,24000.,48000.]:
    ds=[]
    minima=[]
    for i in range(3):
        lo=c+(3.01+.33*i)*eta
        bp,val=grid_period(lo,lo+.28*eta,sig)
        def turn(b):return brentq(lambda a:period(a,b)-val,-.27,.15)
        for b in np.linspace(c,c+eta,5):
            a=turn(b)
            assert a>.001 and energy(a,b)>0
            minima.append(energy(a,b))
        a=turn(S)
        assert a<0 and abs(turn(bp))<1.e-6
        ds.append(2*energy(a,S)-P(S,True))
    print('sigma %d D*'%sig,' '.join('%.8f'%v for v in ds),'min e %.7g'%min(minima))
    assert np.min(abs(np.diff(ds)))>1.e-5
    b0,val=grid_period(.32,.39,sig)
    margins=[]
    for m in [-4,4]:
        for a in [.008,.012,.016,.020]:
            def equation(b):
                return sig*(period(a,b)-val)-m*(sweep(a,b)-np.pi)
            b=brentq(equation,.2,.5)
            assert abs(equation(b))<2.e-6 and energy(a,b)>0
            gt=gradient(period,a,b)
            gd=gradient(sweep,a,b)
            n=round((sig*period(a,b)-m*sweep(a,b))/(2*np.pi))
            def frequency(a,b):return (2*np.pi*n+m*sweep(a,b))/period(a,b)
            gf=gradient(frequency,a,b)
            assert max(abs(gf+(sig*gt-m*gd)/period(a,b)))<1.e-4*sig
            margins.extend((sig*gt-abs(m)*abs(gd))/sig)
    assert min(margins)>0
    print('signed transversality min margin/sigma %.6f'%min(margins))
print('PASS fixed occupied starts, separated continued slopes and signed partials.')

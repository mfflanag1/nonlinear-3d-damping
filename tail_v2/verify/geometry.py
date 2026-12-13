"""Follow three occupied levels across zero to the common surface."""
from star import *
print('N %.10f S %.9f Tstar %.9f'%(N,S,period(0.,S)))
for x in (.12,.18):
    u,m=eq.sol(np.sqrt(x))
    assert abs(P(x)-2*x*u)<2.e-12
    assert abs(P(x,True)-2*u+m/np.sqrt(x))<2.e-11
sigma=2700.
p0=int(sigma*period(0.,S)/(2*np.pi))
slopes=[]
for p in (p0-36,p0-29,p0-22):
    L=2*np.pi*p/sigma
    b0=brentq(lambda b:period(0.,b)-L,S*.95,S)
    a=3./sigma
    b=brentq(lambda b:period(a,b)-L,.94*S,b0)
    e=energy(a,b)
    assert e>0 and a>1/sigma and b0>b
    av=[]
    for y in np.linspace(b,S,13):
        v=brentq(lambda x:period(x,y)-L,-.24,.008)
        av.append(v)
        h=1.e-5
        assert period(v+h,y)>period(v-h,y)
    assert max(np.diff(av))<0 and av[-1]<0
    D=2*energy(av[-1],S)-P(S,True)
    slopes.append(D)
    print('p %d a %.8f b %.8f e %.8f radial b %.8f final a %.8f D %.8f'%
          (p,a,b,e,b0,av[-1],D))
assert np.min(abs(np.diff(slopes)))>1.e-6
print('PASS occupied arcs, continued radial crossings and three distinct slopes.')

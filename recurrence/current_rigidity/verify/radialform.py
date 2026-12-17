"""Check the Stieltjes Hessian for a profile with one jump by computing the filled energy.
The shooting target is fixed radial area. Uses the independently evaluated pressure integral.
"""
from radialclock import Star,Q,np,roots_legendre,brentq
x,w=roots_legendre(206)
th=.5*np.pi*(x+1)
def trial(k,E,j):
    star=Star(k)
    def shell(t,e):
        def gap(r):return 2*r*r*(e-star.U(r)-t*Q(r))-j*j
        seek=np.geomspace(1.e-6,3,240)
        mid=seek[np.argmax(gap(seek))]
        lo=brentq(gap,1.e-8,mid,xtol=1.e-15)
        hi=brentq(gap,mid,12.,xtol=1.e-15)
        r=lo+(hi-lo)*.5*(1-np.cos(th))
        dr=w*np.pi/4*(hi-lo)*np.sin(th)
        vel=np.sqrt(gap(r))/r
        radial=dr@vel/np.pi
        pressure=dr@(vel**3)/(3*np.pi)
        clock=dr/vel
        mean=clock@Q(r)/sum(clock)
        variance=clock@((Q(r)-mean)**2)
        return radial,pressure,mean,-variance/np.pi,-clock@(Q(r)**2)/np.pi
    I,press,avg,H,wrong=shell(0.,E)
    def filled(t):
        e=brentq(lambda a:shell(t,a)[0]-I,E-.003,E+.003,xtol=2.e-15)
        return e*I-shell(t,e)[1]
    def diff(h):return (filled(h)+filled(-h)-2*filled(0.))/h**2
    h=.0008
    val=(4*diff(h*.5)-diff(h))/3
    rel=abs(val/H-1)
    print('k %.2f E %.3f j %.4f direct %.7g variance %.7g rel %.3g no mean %.4g'%(
          k,E,j,val,H,rel,wrong))
    assert rel<1.e-4 and val<0 and wrong/H>1.1
for k in (1.09,2.1,3.22):
    trial(k,-.39,.07)
    trial(k,-.58,.63)
    trial(k,-1.28,.16)
trial(2.,-.3,1.27)
print('PASS radial-area shooting versus projected Hessian including a step law, uncentered form rejected')

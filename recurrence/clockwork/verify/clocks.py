"""Clock derivative on actual bound actions for two radial potential paths.
Quadrature after re-solving both turns vs the action derivative at fixed energy.
"""
from stars import Star,np,brentq,roots_legendre
t,w=roots_legendre(56)
def trial(k):
    st=Star(k)
    e0=-st.M/st.R
    U=lambda r:e0-st.y(r)
    for tag,V in [('dilation',lambda r:-(U(r)-r*st.y(r,1))),
                  ('bump',lambda r:r**2*np.exp(-1.1*r**2))]:
        def solve(E,l,mid,amax,h):
            P=lambda s:2*s*(E-U(np.sqrt(s))-h*V(np.sqrt(s)))-l
            a=brentq(P,0,mid,xtol=1.e-15)
            b=brentq(P,mid,amax,xtol=1.e-15)
            s=a+(b-a)*np.sin((1+t)*np.pi/4)**2
            wt=w*np.sqrt((s-a)*(b-s)/P(s))
            return 4/sum(wt),wt@V(np.sqrt(s))/sum(wt)
        err=[];lose=[];shift=[];sign=[]
        for a,b in [(.04,.65),(.21,2.31),(.15,5.1),(.74,6.)]:
            E,l=st.pair(a,b)
            E+=e0
            mid=(a+b)/2
            omega=lambda E,h:solve(E,l,mid,b+1.,h)[0]
            mean=lambda E:solve(E,l,mid,b+1.,0.)[1]
            def der(f,h=2.e-4):
                return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
            beta=der(lambda x:omega(E+x,0.))
            # dI/deta = -<V>/Omega and dI/dE = 1/Omega.
            fixed=omega(E,0.)**2*der(lambda x:mean(E+x)/omega(E+x,0.))
            for r in np.sqrt([a,.1*a+.9*b,mid,b]):
                exact=der(lambda x:omega(E+x*V(r),x))
                via=fixed+beta*V(r)
                err.append(abs(exact-via))
                lose.append(abs(exact-fixed))
                shift.append(abs(exact-beta*V(r)))
                sign.append(abs(exact+fixed-beta*V(r)))
        print('k %.2f %s max error %.3g omit energy %.3g omit potential %.3g reverse %.3g'%(
            k,tag,max(err),max(lose),max(shift),max(sign)))
        assert max(err)<3.e-5 and min(max(lose),max(shift),max(sign))>.1
for k in (1.08,1.5,2.5,3.29):trial(k)
print('PASS potential and energy changes in the clock, omissions and sign control fail')

"""Check derivatives in a,b and at fixed observed radius and radial speed."""
from stars import Star,np,brentq,roots_legendre
for k in [1.12,1.5,2.1,3.32]:
    S=Star(k)
    errors=[];ctrl=[];sens=[];diffs=[]
    for a,b in [(.05,.57),(.25,1.4),(.8,2.4),(.2,4.9),(.04,9.5)]:
        E,l=S.pair(a,b)
        assert E<0 and a<S.rc**2
        h=.0008
        def d(f):
            return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
        Da=d(lambda z:S.freq(a+z,b))
        Db=d(lambda z:S.freq(a,b+z))
        diffs.extend([-Da,-Db])
        qa=(2*E-S.dB(a))/(b-a)
        qb=(S.dB(b)-2*E)/(b-a)
        for t in (.05,.32,.85):
            s=a+t*(b-a)
            # Perturb ell while keeping the observed s,w fixed and solve both roots again.
            def F(z):
                f=lambda x:2*(E+z/(2*s))*x-S.B(x)-l-z
                return S.freq(brentq(f,0.,s,xtol=3.e-15),brentq(f,s,b+.16,xtol=3.e-15))
            exact=d(F)
            via=Da*(1-a/s)/((b-a)*qa)+Db*(b/s-1)/((b-a)*qb)
            wrong=(Da/qa-Db/qb)/(b-a) # fixing energy instead
            errors.append(abs(exact-via)/abs(via))
            ctrl.append(abs(exact-wrong)/abs(via))
            sens.append(-exact)
    print('k %.2f slopes min %.6g observed min %.6g error %.3g fixed E median %.5g'%(
        k,min(diffs),min(sens),max(errors),np.median(ctrl)))
    assert min(diffs)>0 and min(sens)>0 and max(errors)<.002 and np.median(ctrl)>.5
print('PASS monotone changes of the frequency and derivative at fixed r,w, holding energy instead fails')

"""Compare a phase-volume inverse with direct radius integration and the coarea derivative."""
from primary import Primary, np, brentq, roots_legendre, CubicSpline
for k in (1.03,1.5,2.3,3.15):
    S=Primary(k,nr=1250)
    V,r=S.V,S.r
    Z=V*(1-.7*r/S.r[-1])
    # Nonconstant radial test field. Its amplitude changes across radii.
    h=.0001
    errs=[];slopes=[];bad=[]
    eps=min(.013,.04*S.M/S.R)
    v=S.pull(V+eps*Z)
    dp=S.pull(V+h*Z)
    dm=S.pull(V-h*Z)
    for t in (.05,.28,.47,.73,.91):
        t_new=brentq(lambda u:v(u)-t,0.,1.)
        A=S.volume_raw(V,t)
        errs.append(abs(S.volume_raw(V+eps*Z,t_new)/A-1))
        bad.append(abs(S.volume_raw(V+eps*Z,t)/A-1))
        Vref=CubicSpline(r,V)
        turn=brentq(lambda x:Vref(x)-t,0,r[-1])
        a,w=roots_legendre(152)
        z=(1+a)/2
        x=turn*(1-z*z)
        wt=w*z*x**2*np.sqrt(np.maximum(0,t-Vref(x)))
        q=wt@CubicSpline(r,Z)(x)/sum(wt)
        slopes.append(abs((dp(t)-dm(t))/(2*h)+q)/q)
    print('k %.2f  superlevel %.1e  derivative %.1e  freeze error %.4f'%
          (k,max(errs),max(slopes),min(bad)))
    assert max(errs)<2.e-6 and max(slopes)<2.e-5 and min(bad)>.001
print('PASS nonzero changes of the potential, exact-volume comparison and wrong fixed law')

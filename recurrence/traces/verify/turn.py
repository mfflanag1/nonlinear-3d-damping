"""The mass cusp and bulk field difference using Cartesian orbit integrations."""
from stars import Star, np, brentq, solve_ivp, CubicSpline
from scipy.integrate import quad
def harmonic(star,a,b):
    E,l=star.pair(a,b)
    def rhs(t,z):
        r=np.hypot(*z[:2])
        return np.r_[z[2:],star.y(r,1)*z[:2]/r]
    def end(t,z):return np.dot(z[:2],z[2:])
    end.terminal=True
    end.direction=-1
    tr=solve_ivp(rhs,(0,100.),[np.sqrt(a),0.,0.,np.sqrt(l/a)],
           method='DOP853',events=end,rtol=5.e-13,atol=1.e-14,dense_output=True)
    assert tr.success and tr.status==1
    s=np.linspace(0.,np.pi,2001)
    r=np.linalg.norm(tr.sol(s*tr.t[-1]/np.pi)[:2],axis=0)
    assert abs(r[-1]-np.sqrt(b))<1.e-9 and np.min(np.diff(r))>0
    # Invert using a regular coordinate across both simple turns.
    inv=CubicSpline(r,np.cos(s))
    def value(x):
        if x<=r[0] or x>=r[-1]:return 0.
        return np.sqrt(max(0.,1-inv(x)**2))
    return value,np.pi/tr.t[-1]
def trial(k):
    star=Star(k)
    b=1.2
    a=.48
    r=np.sqrt(b)
    assert r<star.rc
    om=star.freq(a,b)
    def orbit(B):
        A=brentq(lambda y:star.freq(y,B)-om,.33,.61,xtol=1.e-11)
        H,F=harmonic(star,A,B)
        return H,F,np.sqrt(A),np.sqrt(B)
    dx=2.**(-np.arange(6.,16.))
    err=[]; rows=[]
    for h in dx:
        f,F,x0,x1=orbit(b+h)
        g,G,y0,y1=orbit(b-h)
        err.append(max(abs(F-om),abs(G-om)))
        def norm(fun):
            pts=sorted([x0,x1,y0,y1])
            return np.sqrt(sum(quad(lambda x:(fun(x)/x)**2,l,u,epsabs=2.e-15,
                            epsrel=1.e-6,limit=120)[0] for l,u in zip(pts,pts[1:])))
        rows.append([f(r)-g(r),norm(lambda x:f(x)-g(x)),norm(lambda x:f(x)+g(x))])
    slopes=np.polyfit(np.log(dx),np.log(rows),1)[0]
    print('k %.2f omega error %.2g sensor %.5f field %.5f no subtraction %.5f ratio %.3f'%(
        k,max(err),*slopes,rows[-1][0]/rows[-1][1]))
    assert max(err)<2.e-7 and abs(slopes[0]-.5)<.02 and slopes[1]>.85
    assert abs(slopes[2])<.02 and rows[-1][0]>10*rows[-1][1]
for k in (1.15,2.,3.35):trial(k)
print('PASS constant frequency and the square root signal, removing the signed contrast loses the bulk gain')

"""Two harmonics with the same time frequency on a Lane-Emden star.
Force the inner data to cancel at a chosen sensor mesh. Measure at
an outer point where only the slower family contributes. Frequencies
are numerical samples, not certified enclosures of band edges.
"""
from stars import Star,np,CubicSpline,brentq,roots_legendre
from scipy.integrate import solve_ivp
def test(k):
    s=Star(k)
    rr=np.linspace(0.,s.R,50001)
    s.y=CubicSpline(rr,s.sol(rr)[0])
    R2=s.R**2
    freq=2*s.freq(0,.82*R2)
    def B(a,m):
        b=brentq(lambda b:s.freq(a,b)-freq/m,.8,R2)
        E,L=s.pair(a,b)
        assert E<0
        return b
    N=7
    grid=np.linspace(0,.25,N+1)
    b1,b2=B(0,1),B(0,2)
    tail=.86*b2
    assert b1<tail<B(.25,2) and tail>.5*b2
    def obs(m,order,check=False):
        A=np.zeros((N,N))
        extra=np.zeros(N)
        z,wt=roots_legendre(order)
        p,t=roots_legendre(62)
        for j,(lo,hi) in enumerate(zip(grid[:-1],grid[1:])):
            for u,w in zip((1+z)/2,wt/2):
                a=hi-(hi-lo)*u*u
                b=B(a,m)
                E,L=s.pair(a,b)
                weight=w*2*u*(hi-lo)
                cut=grid[j+1:]
                if m==2:cut=np.r_[cut,tail]
                if not check:
                    phi=2*np.arcsin(np.sqrt((cut-a)/(b-a)))
                    mid=a+(b-a)*np.sin(phi[:,None]*(1+p)/4)**2
                    Q=(2*E*mid-s.B(mid)-L)/((b-mid)*(mid-a))
                    time=.25*phi*((1/np.sqrt(Q))@t)
                    vals=np.sin(freq*time)/m
                else:
                    def rhs(t,y):
                        return 2*y[1],2*E-s.dB(y[0]),freq/m*np.cos(freq*t)
                    T=np.pi*m/freq
                    sol=solve_ivp(rhs,(0,T),[a,0.,0.],method='DOP853',
                                  rtol=5.e-12,atol=2.e-14,dense_output=True)
                    assert sol.success
                    vals=[sol.sol(brentq(lambda t:sol.sol(t)[0]-x,0.,T))[2] for x in cut]
                A[j:,j]+=weight*np.array(vals[:N-j])
                if m==2: extra[j]+=weight*vals[-1]
        return A,extra
    a,_=obs(1,14)
    b,l=obs(2,14)
    q=1+.42*np.cos(.89*np.arange(N))
    p=np.linalg.solve(a,-b@q)
    aa,_=obs(1,17,True)
    bb,ll=obs(2,17,True)
    near=max(abs(aa@p+bb@q))
    far=abs(ll@q)
    print('k %.2f x %.6g outer turns %.5g %.5g inner %.3g outer %.5g no cancellation %.4g'%(
        k,freq,b1,b2,near,far,max(abs(aa@p))))
    assert near<1.e-7 and far>.005 and max(abs(aa@p))>.001 and abs((ll-l)@q)<1.e-7
for k in [1.12,1.5,2.0]:test(k)
print('PASS real flights separate two equal-frequency harmonic signals with canceling inner data')

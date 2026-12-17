"""Finite projections using Lane-Emden clocks. Check the finite-interval
resolvent identity against time integration and test growth of a resonant layer.
The finite projection is a sign and boundary test, not stellar spectral evidence.
"""
from actions import table,np,roots_legendre
from scipy.integrate import solve_ivp
def finite(k):
    _,E,om,_,_=table(k)
    I=np.linspace(.032,.113,33)
    h=np.r_[-om(I),om(I)]
    K=np.tile(np.sqrt((-E(I))**(k-1))*I,2)
    K*=.69/np.linalg.norm(K)
    eta=np.tile(.54+.45*np.cos(41*I),2)
    j=eta*h*K
    initial=np.exp(1j*12*h)*K
    p=2*np.pi/om(.071)
    N=9
    T=N*p
    def force(t):return np.sin(1.032*t)*(.013+1j*.01)*(1+h)*K
    def ode(t,x):
        return -1j*(h*x-j*(K@x))-force(t)
    sol=solve_ivp(ode,[0,T],initial,rtol=1.e-12,atol=2.e-14,dense_output=True,method='DOP853')
    assert sol.success
    y,w=roots_legendre(78)
    ts=(p*(np.arange(N)[:,None]+(1+y)*.5)).ravel()
    x=sol.sol(ts)
    u=np.array([force(t) for t in ts]).T
    end=sol.y[:,-1]-initial
    err=[]; wrong=[]; sign=[]; shift=[]; folds=[]
    for n in [-3,-2,-1,1,2,3]:
        z=n*2*np.pi/p+1j/T
        weight=np.tile(w/2,N)*np.exp(1j*z.real*ts)/N
        a=x@weight
        d=u@weight
        b=K@a
        folded=np.mean((K@x).reshape(N,-1),axis=0)
        avg=folded@(w/2)
        folds.append(abs(b-(folded-avg)@(w/2*np.exp(1j*np.pi*n*(y+1)))))
        cr=K/(h-z)
        left=(1-cr@j)*b
        res=left-1j*cr@(d-(a-end)/T)
        err.append(abs(res))
        wrong.append(abs(res+1j*cr@end/T))
        sign.append(abs(res-2*(cr@j)*b))
        shift.append(abs(res-1j*cr@a/T))
    print('k %.2f identity %.3g fold %.3g no endpoints %.3g wrong feedback %.3g no shift %.3g'%(
          k,max(err),max(folds),max(wrong),max(sign),max(shift)))
    assert max(err)<1.e-9 and max(folds)<1.e-11
    assert min(max(wrong),max(sign),max(shift))>.001
    # Unit-norm packet of width 1/T centered at a resonant action.
    # Estimate the RMS of its folded free field on one period.
    y,w=roots_legendre(101)
    def measure(N,atomic=False):
        T=p*N
        cut=2/T
        action=.071+cut*y
        freq=om(action) if not atomic else y*0+om(.071)
        v=np.exp(-y*y*2)
        v/=(cut*w@v**2)**.5
        time=p*(.5+.5*y)
        phase=np.exp(-1j*time[:,None]*freq)
        ang=(freq-om(.071))*p
        geom=np.sinc(N*ang/(2*np.pi))/np.sinc(ang/(2*np.pi))*np.exp(-.5j*(N-1)*ang)
        if atomic:
            signal=phase[:,0]
        else:
            signal=phase@(cut*w*v*geom)
        signal-=signal@(w/2)
        return np.sqrt(abs(signal)**2@(w/2))
    samples=np.array([measure(n) for n in [16,64,256,1024]])
    gamma=np.log(samples[0]/samples[-1])/np.log(64.)
    atom=measure(1024,True)/measure(16,True)
    print('k %.2f resonant layer exponent %.7f atom ratio %.7f'%(k,gamma,atom))
    assert abs(gamma-.5)<.017 and atom>.99
for k in [1.13,1.5,2.5,3.31]:finite(k)
print('PASS coupled finite projection with endpoint and sign controls, resonant continuum layer and atomic control')

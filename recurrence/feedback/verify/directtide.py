"""Direct full-clock free-tide measurement from penetrating orbits.
The frequency-four control uses a different initial frame harmonic of the same degree.
"""
from dynorbit import Star,chart,np,roots_legendre,solve_ivp
from scipy.special import eval_legendre
eps=.6
s=np.array([.03,.41,1.6,2.6,3.0])
z,w=roots_legendre(9)
ang=2*np.pi*np.arange(16)/16
b=np.tile(ang,len(z))
x=np.repeat(1-z*z,len(ang))
haar=np.repeat(w/32,len(ang))
# From the exact Legendre factor and anomaly integral.
def theory(e):
    B=3*e*e/4*(1-e*e)**1.5/(1+e)**5
    # Average of (5/16)^2(1-z^2)^2(1-7z^2)^2.
    avg=25/256*(1-16/3+78/5-112/7+49/9)
    return .5*eps*avg*B*np.cos(2*s)
def read(star,e,d):
    E=(e-1)/2
    q,H,_,j=chart(star,E,d)
    def rhs(t,Y):
        r=np.linalg.norm(Y[:2])
        m=1 if r>=1 else -star.R*r*r*star.sol(star.R*r)[1]/star.g
        return np.r_[Y[2:],-m*Y[:2]/r**3]
    sol=solve_ivp(rhs,(0.,H),[1-d,0.,0.,j/(1-d)],method='DOP853',
                  rtol=1.e-13,atol=2.e-15,dense_output=True)
    assert sol.success
    time,weight=roots_legendre(250)
    time=(1+time)*H/2
    px,py=sol.sol(time)[:2]
    pos=(px+1j*py)*np.exp(1j*q**(star.n+1.5)*time)
    bias=5/16*(7*x-6)*x*np.cos(2*b)
    false=x**2*np.cos(4*b)
    out=[]
    for phase in s:
        axis=np.sqrt(x[:,None])*np.cos(b[:,None]+phase-np.angle(pos))
        avg=eval_legendre(4,axis)@(weight/2/abs(pos)**5)
        out.append([(haar*(1+eps*law))@avg for law in (bias,false)])
    return np.array(out).T
for k,e in ((1.08,.22),(2.,.41),(3.23,.34)):
    ref=theory(e)
    star=Star(k)
    errors=[]
    for d in [.02,.005,.00125]:
        val,wrong=read(star,e,d)
        errors.append(max(abs(val-ref))/max(abs(ref)))
        ctrl=max(abs(wrong))/max(abs(ref))
        print('k %.2f d %.6f discrepancy %.6g suppressed %.3g'%(k,d,errors[-1],ctrl))
    assert min(np.array(errors[:-1])/errors[1:])>3.5 and errors[-1]<.04
    assert ctrl<1.e-5 and max(abs(ref))>1.e-5
print('PASS true penetrating orbits converge to the direct tide, fourth frequency is suppressed')

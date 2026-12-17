"""Compute the off-diagonal angle transfer from exact dilated clocks on a
fixed-j patch. Resolve both the derivative formula and the delay fraction.
No approximation to an interacting wave operator is used.
"""
from actions import table,np,roots_legendre,CubicSpline
from scipy.integrate import solve_ivp
def trial(k):
    st,E,om,lo,hi=table(k)
    e0=-st.M/st.R
    y,w=roots_legendre(96)
    theta=(y+1)*np.pi
    n=4
    m=n+1
    c=.46
    cache=[]
    for J in [.038,.067,.104]:
        e,l=E(J),.32**2
        def rhs(z,x):return np.array([x[1],st.y(x[0],1)+l/x[0]**3])/om(J)
        sol=solve_ivp(rhs,[0,2*np.pi],[lo(J),0],t_eval=theta,
                      method='DOP853',rtol=1.e-12,atol=2.e-14)
        assert sol.success
        r,v=sol.y
        v2=v*v+l/r**2
        a,b=lo(J)**2,hi(J)**2
        mid=(a+b)/2
        from scipy.optimize import brentq
        def freq(G,L):
            f=lambda s:2*G*s-st.B(s)-L
            return st.freq(brentq(f,0,mid,xtol=3.e-15),brentq(f,mid,b+.25,xtol=3.e-15))
        h=1.e-4
        beta=(freq(e+h,l)-freq(e-h,l))/(2*h)
        delta=(freq(e,l+h)-freq(e,l-h))/(2*h)
        # At fixed physical point differentiate the frequency of U^lambda.
        factor=-1.5*freq(e,l)+beta*(v2/2+r*st.y(r,1))-l*delta
        project=lambda shift:w@np.exp(1j*((n-m)*theta+n*c*shift))/2
        target=project(factor)
        def shifted(d):
            lam=1+d
            return np.array([freq(lam*u/2-st.y(x/lam),l/lam) for u,x in zip(v2,r)])*lam**(-1.5)
        errors=[]
        for d in [.00075,.000075]:
            rate=(shifted(d)-freq(e,l))/d
            errors.append(abs(project(rate)-target))
        flat=abs(project(factor@w/2))
        print('k %.2f I %.3f transfer %.5g errors %.3g %.3g averaged %.3g'%(
              k,J,abs(target),*errors,flat))
        assert abs(target)>.012 and errors[1]<.19*errors[0] and errors[1]<.001 and flat<1.e-11
        cache.append((J,target))
    # Integrate the measured angle-transfer amplitude over the actual stellar clock.
    I=np.linspace(.038,.104,3201)
    transfer=CubicSpline(*zip(*cache))(I)
    weight=(I-I[0])**3*(I[-1]-I)**3*(-E(I))**(k-1)
    def signal(fraction):
        return abs(np.sum(weight*transfer*np.exp(1j*(n-m*fraction)*6000*om(I))))/sum(weight)
    center=signal(n/m)
    off=max(signal(n/m-.06),signal(n/m+.06))
    print('fraction %.2f gain %.5g offset %.3g'%(n/m,center,off))
    assert center>.015 and off<.01*center
for k in (1.1,2.,3.2):trial(k)
print('PASS neighboring harmonic at an earlier delay, angle averaging and timing controls reject it')

"""Monodromy numerator, denominator, and their radial velocity derivatives
from independent repeated flight vs differentiated one-return formula.
"""
from periods import Orbit,np,solve_ivp
def trial(k,l):
    st=Orbit(k)
    e0=st.e0-.41
    T,a,b=st.cycle(e0,l)
    r0=(a+b)/2
    w0=np.sqrt(2*(e0-st.U(r0))-l/r0**2)
    freq=2*np.pi/T
    H=4*T
    n=3
    z=complex(n*freq,-1/H)
    def flight(w,num,full):
        e=.5*w*w+st.U(r0)+l/(2*r0**2)
        p=st.cycle(e,l,False)[0]
        def ode(t,v):
            s,d=v[:2]
            amp=np.cos(2.1*s)/(1+s)
            return 2*d,2*e-st.radial(s),amp*np.cos(t*z.real)*np.exp(-t/H),-amp*np.sin(t*z.real)*np.exp(-t/H)
        sol=solve_ivp(ode,[0,p*num],[r0**2,r0*w,0.,0.],rtol=1.e-11,atol=2.e-13,method='DOP853')
        assert sol.success
        out=sol.y[2,-1]+1j*sol.y[3,-1]
        if full:return out/(1-np.exp(-1j*z*p*num))
        return out,1-np.exp(-1j*z*p)
    h=8.e-6
    I,D=flight(w0,1,False)
    ip,dp=flight(w0+h,1,False)
    im,dm=flight(w0-h,1,False)
    brute=(flight(w0+h,15,True)-flight(w0-h,15,True))/(2*h)
    missing=(ip-im)/(2*h*D)
    test=missing-I*(dp-dm)/(2*h*D*D)
    err=abs(test/brute-1)
    wrong=abs(missing/brute-1)
    print('k %.2f j %.4f |derivative| %.5g error %.3g freeze denominator %.3g'%(k,np.sqrt(l),abs(brute),err,wrong))
    assert err<.0003 and wrong>.32
for k in [1.21,2.5]:
    for l in [0.,.35**2]:trial(k,l)
print('PASS repeated and one-return velocity derivatives, holding the geometric factor fixed fails')

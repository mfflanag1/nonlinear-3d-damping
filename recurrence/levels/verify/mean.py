"""Test the exact primitive for the entropy and the resultant pairing error,
including exterior particles. Then compute an orbit primitive via one period.
"""
from periods import Orbit,solve_ivp,np,roots_legendre
def trial(k):
    # Work with energy measured from the surface and a_star=1.
    e=np.array([-.65,-.45,-.09,-1.e-4,0.,.01,.08,.44])
    ref=np.maximum(-e,0)**k
    f=ref*np.array([.86,1.7,0.,2.,0.,0.,0.,0.])+[0.,0.,0.,.0001,.015,.001,.1,.03]
    def entropy(y):return y**(1+1/k)/(1+1/k)
    d=entropy(f)-entropy(ref)+e*(f-ref)
    x,w=roots_legendre(300)
    def height(y):return y**(1/k)
    a,b=height(ref),height(f)
    p=.5*(a+b+(b-a)*x[:,None])
    weight=.5*(b-a)*w[:,None]*k*p**(k-1)
    raw=np.sum(weight*(e+p),axis=0)
    assert max(abs(raw-d))<5.e-9
    diff=np.sum(weight*(np.tanh(-p)-np.tanh(e)),axis=0)
    assert max(abs(diff)-d)<5.e-9
    wrong=d-e*(ref==0)*f
    assert max(abs(diff)-wrong)>.004
    st=Orbit(k)
    # Winding direction of the homological primitive from numerical flow.
    errs=[];controls=[]
    for j in [0.,.42]:
        E=st.e0-.43
        T,a,b=st.cycle(E,j**2)
        sol=solve_ivp(lambda t,z:[2*z[1],2*E-st.radial(z[0])],[0,2*T],
                      [b*b,0],method='DOP853',rtol=3.e-12,atol=1.e-13,dense_output=True)
        assert sol.success
        V=lambda t:np.cos(.61*sol.sol(np.atleast_1d(t))[0])
        t=.5*T*(1+x)
        A=w@V(t)/2
        psi=lambda s:T*np.dot(w*x,V(t+s))/4
        for s in T*np.array([.14,.37,.68]):
            h=3.e-5
            derivative=(psi(s+h)-psi(s-h))/(2*h)
            errs.append(abs(derivative-(V(s)[0]-A)))
            controls.append(abs(derivative-V(s)[0]))
    print('k %.2f entropy %.3g void omission %.3g cohomology %.3g omit mean %.3g'%(
          k,max(abs(raw-d)),max(abs(diff)-wrong),max(errs),min(controls)))
    assert max(errs)<1.e-6 and min(controls)>.01
for k in [1.07,1.5,2.5,3.27]:trial(k)
print('PASS oriented Casimir primitive across vacuum and orbit primitive, missing exterior or mean fails')

"""Test the fixed-time derivative of the double return. Compare an
integrated Cartesian variational equation with the subtracted rotation
integral and finite differences on a family of nearby labels.
"""
from periods import Orbit,solve_ivp,np,brentq,roots_legendre
from scipy.spatial.transform import Rotation
def check(k):
    st=Orbit(k)
    x,w=roots_legendre(130)
    y=(1+x)*np.pi/2
    def accel(x):
        r=np.linalg.norm(x)
        if r<1.e-6:return -x/3,-np.eye(3)/3
        g=st.y(r,1)/r
        dg=(-st.y(r)**(k+1.5)-3*g)/(r*r)
        return g*x,g*np.eye(3)+dg*np.outer(x,x)
    def eq(t,Z):
        x,v,X,V=Z.reshape(4,3)
        a,d=accel(x)
        return np.r_[v,a,V,d@X]
    def labels(z):
        X,V=z.reshape(2,3)
        e=.5*(V@V)+st.U(np.linalg.norm(X))
        J=np.cross(X,V)
        p,l,r=st.cycle(e,J@J,False)
        a,b=l*l,r*r
        s=a+(b-a)*np.sin(y*.5)**2
        Q0=2*(st.U(r)-st.U(l))/(b-a)
        Q=(2*s*(e-st.U(np.sqrt(s)))-J@J)/((b-s)*(s-a))
        D=.5*np.pi*w@((Q**(-.5)-Q0**(-.5))/s)
        R=Rotation.from_rotvec((2*D)*J).as_matrix()
        return 2*p,(z.reshape(2,3)@R.T).ravel()
    for mode in ['diameter','near','oval','circle']:
        r=.99
        j={'diameter':0.,'near':.002,'oval':.39,'circle':np.sqrt(-r**3*st.y(r,1))}[mode]
        w0=.046 if mode=='circle' else .51
        z=np.array([r,0.,0.,w0,j/r,0.])
        v=np.array([.15,-.18,.10,.46,.33,-.54])
        T,Z=labels(z)
        sol=solve_ivp(eq,(0,T),np.r_[z,v],method='DOP853',rtol=2.e-11,atol=4.e-13)
        assert sol.success
        final,deriv=sol.y[:,-1].reshape(2,6)
        speed=np.r_[final[3:],accel(final[:3])[0]]
        h=2.e-4
        t0,q0=labels(z-h*v)
        t1,q1=labels(z+h*v)
        shift=(t1-t0)/(2*h)*speed
        move=(q1-q0)/(2*h)
        err=np.linalg.norm(move-shift-deriv)
        wrong=np.linalg.norm(move-deriv)
        print('k %.2f %-8s position %.3g derivative %.3g forgot time %.4g'%(
            k,mode,max(abs(final-Z)),err,wrong))
        assert max(abs(final-Z))<2.e-5 and err<.001 and wrong>.15
for k in [1.15,1.5,2.45,3.2]:check(k)
print('PASS Cartesian double return including zero angular momentum, differentiating with moving time fails')

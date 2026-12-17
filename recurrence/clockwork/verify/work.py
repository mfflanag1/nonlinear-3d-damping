"""Radial work over a period block. Use a smooth imposed field as a stress
test, not a self-consistent solution. Include diameters and near diameters.
"""
from periods import Orbit,solve_ivp,np
def trial(k):
    st=Orbit(k)
    for j in [0.,1.e-5,.32]:
        E=st.e0-.43
        T,a,b=st.cycle(E,j*j)
        def drive(freq,eps,phi=0.):
            def ode(t,z):
                x,y,u,v,J,A=z
                r=np.hypot(x,y)
                background=st.y(r,1)/r if r>1.e-6 else -1/3
                g=np.exp(-.23*r*r)*np.sin(2*np.pi*freq*t/T+phi)
                rate=g*(x*u+y*v)
                return u,v,(background+eps*g)*x,(background+eps*g)*y,rate,rate**2
            H=8*T
            sol=solve_ivp(ode,[0,H],[b,0,0,j/b,0,0],rtol=8.e-12,atol=5.e-14,
                          method='DOP853',max_step=T/38)
            assert sol.success
            x,y,u,v,J,A=sol.y[:,-1]
            assert abs(x*v-y*u-j)<2.e-8
            diff=st.U(np.hypot(x,y))+.5*(u*u+v*v)-E
            assert abs(diff-eps*J)<1.e-8
            return J/H,np.sqrt(A/H)
        res,_=drive(1.,0.)
        cancel,rms=drive(1.125,0.)
        coarse,_=drive(1.125,8.e-5)
        fine,_=drive(1.125,2.e-5)
        print('k %.2f j %.5f resonant %.6g canceled %.3g RMS %.6g driven %.3g to %.3g'%(
             k,j,res,cancel,rms,coarse,fine))
        assert abs(res)>.05 and abs(cancel)<1.e-7 and rms>.1
        assert abs(fine)<.01*abs(res)
        shifted,_=drive(1.125,8.e-5,.71)
        smaller,_=drive(1.125,2.e-5,.71)
        order=np.log(abs(coarse/fine))/np.log(4)
        phaseorder=np.log(abs(shifted/smaller))/np.log(4)
        print('orders from apocenter %.4f shifted forcing %.4f'%(order,phaseorder))
        assert abs(order-2)<.2 and abs(phaseorder-1)<.2
for k in [1.1,2.5,3.2]:trial(k)
print('PASS signed work cancels on complete blocks and survives on resonance, varying actual paths tested')

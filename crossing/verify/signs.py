"""Compare the two-turn cosine test against a full Cartesian period."""
from star_cubic import np,Q,acc,solve,data
from scipy.integrate import solve_ivp

for p,h in ((1,1),(2,1),(3,2),(3,3)):
    for J in (-.0012,.0012):
        a,b,sig=solve(.23,p,h,J)
        T,H,j=data(a,b)
        def car(t,y):
            x,w,dx,dw=y[:4]
            s=x*x+w*w
            f=acc(s)
            phase=((x+1j*w)/(x-1j*w))**h*np.exp(-1j*sig*t)
            return np.array([dx,dw,f*x,f*w,phase.real,phase.imag,phase.real*s])
        z=solve_ivp(car,[0,T],[np.sqrt(b),0.,0.,J/np.sqrt(b),0.,0.,0.],
                    method='DOP853',atol=2.e-15,rtol=6.e-14,max_step=.03)
        assert z.success
        integral=z.y[[4,6],-1]
        assert abs(z.y[5,-1])<2.e-11
        # Evolve time and sweep starting at pericenter using s(phi).
        def orbit(phi,y):
            s=a+(b-a)*np.sin(phi/2)**2
            q=1/np.sqrt(Q(a,b,s))
            val=q*np.cos(2*h*np.sign(J)*y[1]-sig*y[0])
            return np.array([q/2,j*q/(2*s),val,s*val])
        u=solve_ivp(orbit,[0,np.pi],np.zeros(4),method='DOP853',
                    atol=3.e-15,rtol=6.e-14,max_step=.04)
        assert u.success
        test=u.y[2:,-1]
        assert abs(2*u.y[1,-1]-np.pi-abs(J)*H)<2.e-10
        assert max(abs(integral-(-1)**(p+h)*test))<5.e-10
        assert max(abs(integral))>1.e-6
        print('p %d h %d J %+.4f sign %2d Cartesian %+.8f test %+.8f'%(
                     p,h,J,(-1)**(p+h),integral[0],test[0]))
print('PASS full-period sign and factors against both signed apocenter frames.')

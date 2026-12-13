"""Integrate complex time detours without inserting residues."""
from star_cubic import np,solve,pot,acc,data
from scipy.integrate import solve_ivp

b0=.24
p=2
h=2
U=np.sqrt(2*(1-pot(b0)))
def trajectory(b,J,T,sig,side):
    y=np.array([np.sqrt(b),0.,0.,J/np.sqrt(b),0.,0.,0.],dtype=complex)
    t=T/2
    if side:
        nodes=[0,t-.18,t-.18+.18j*side,t+.18+.18j*side,t+.18,T]
    else:
        nodes=[0,t-.18,t-.02,t,t+.02,t+.18,T]
    for t1,t2 in zip(nodes,nodes[1:]):
        def rhs(u,y):
            x,w,dx,dw=y[:4]
            s=x*x+w*w
            z=((x+1j*w)/(x-1j*w))**h*np.exp(-1j*sig*(t1+u*(t2-t1)))
            f=acc(s)
            return (t2-t1)*np.array([dx,dw,f*x,f*w,z,z*s,z*s*s])
        sol=solve_ivp(rhs,[0,1],y,method='DOP853',atol=2.e-15,rtol=7.e-14,max_step=.045)
        assert sol.success
        y=sol.y[:,-1]
    return y

target=np.array([8*np.pi/U**2,-16*np.pi/U**4])
print('predicted jump coefficients %.8f %.8f'%tuple(target))
for sign in (-1,1):
    err=[]
    for j in (.003,.0015,.00075,.000375):
        J=sign*j
        a,b,sig=solve(b0,p,h,J)
        T,H,jj=data(a,b)
        out=[trajectory(b,J,T,sig,d) for d in (0,1,-1)]
        physical=out[0]
        sweep=sign*np.pi+J*H
        assert abs(physical[0]+1j*physical[1]-np.sqrt(b)*np.exp(1j*sweep))<3.e-12
        assert max(abs(physical[4:].imag))<5.e-12
        assert max(abs(physical[4:]-out[sign][4:]))<3.e-11
        diff=out[2][4:]-out[1][4:]
        assert abs(diff[2])<8.e-13
        obs=diff[:2].real/np.array([J,J**3])
        err.append(max(abs(obs/target-1)))
        print('J %+9.6f   normalized jumps %+13.6f %+13.6f'%(J,*obs))
    assert err[-1]<.02 and err[-1]<err[0]*.27
print('PASS two contour orientations, linear and cubic residues, and removable pole.')

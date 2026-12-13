"""Independent Lane--Emden tidal response via a radial initial value problem
and an integral equation with the Newton kernel. Unit incident quadrupole.
"""



import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq
from scipy.special import eval_jacobi
pi=np.pi

def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2

def star(k):
    N=k+1.5
    def eq(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**N]
    def stop(r,y):return y[0]
    stop.terminal=True
    e=1.e-6
    sol=solve_ivp(eq,(e,350),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=R*(np.linspace(0,1,32001)**1.8)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[grid<e]=1-grid[grid<e]**2/6
    vals[0]=1.
    return R,CubicSpline(grid,vals)



def run(k):
    R,Y=star(k)
    n=k+1.5
    def rho1(r):return n*np.maximum(Y(r),0.)**(n-1)
    # Factor out r^ell and match to r^ell + C r^(-ell-1).
    def match(ell):
        h=1.e-5
        def ode(r,y):return [y[1],-(2*ell+2)*y[1]/r-rho1(r)*y[0]]
        sol=solve_ivp(ode,(h,R),[1-n*h*h/(4*ell+6),-n*h/(2*ell+3)],
            method="DOP853",rtol=1.e-12,atol=1.e-14,dense_output=True)
        assert sol.success
        u,v=sol.y[:,-1]
        incident=u+R*v/(2*ell+1)
        return incident,sol
    dipole,_=match(1)
    inc,sol=match(2)
    assert abs(dipole)<1.e-8 and inc>0
    def integral(N,sign):
        # Independent discretization: Green operator on b(r)/r^2.
        r,w=gauss(N,0.,1.)
        w=w*(2*R*r)
        r=R*r**2
        kernel=np.minimum(1.,r[None,:]/r[:,None])**5
        mat=kernel*((w*r*rho1(r)/5)[None,:])
        value=np.linalg.solve(np.eye(N)-sign*mat,np.ones(N))
        return 1+sign*value@(w*r*rho1(r)/5)
    coarse=integral(180,1)
    fine=integral(460,1)
    reverse=integral(460,-1)
    err=abs(fine*inc-1)
    print("k %.2f R %.5f translation %.2e central gain %.6f"%
          (k,R,dipole,1/inc))
    print("  Green relative defects %.2e %.2e reversed %.4f"%
          (abs(coarse*inc-1),err,abs(reverse*inc-1)))
    assert err<.002 and err<.4*abs(coarse*inc-1) and abs(reverse*inc-1)>.05
for k in [1.2,1.5,2.5,3.4]:run(k)
print("PASS translation kernel, quadrupole matching, Green refinement and reversed-sign control.")

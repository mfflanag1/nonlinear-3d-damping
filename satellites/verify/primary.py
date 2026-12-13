"""Primary subproblem with ideal spherical companions, nonlinear cutoff
and centrifugal forcing. Angular projection through degree six.
The companion deformation and full Vlasov evolution are not simulated.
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



from scipy.special import lpmv,gammaln
def run(k):
    R,Y=star(k)
    mass=-R**2*Y(R,1)
    N=k+1.5
    r,w=gauss(160,0,1.3*R)
    base=Y(np.minimum(r,R))
    base[r>R]=mass*(1/r[r>R]-1/R)
    z,wt=gauss(10,-1,1)
    az=16
    azimuth=np.tile(2*pi*np.arange(az)/az,len(z))
    z=np.repeat(z,az);wt=np.repeat(wt/(2*az),az)
    x=np.sqrt(1-z*z)*np.cos(azimuth)
    modes=[];harm=[];mat=[]
    for ell in range(0,8,2):
        low=np.minimum(r[:,None],r[None,:])
        high=np.maximum(r[:,None],r[None,:])
        K=(low/high)**ell/high/(2*ell+1)
        if ell==0:K-=1/r[None,:]
        for m in range(0,ell+1,2):
            modes.append((ell,m))
            a=lpmv(m,ell,z)*np.cos(m*azimuth)
            harm.append(a/np.sqrt(wt@(a*a)))
            mat.append(K*(w*r*r)[None,:])
    mat=np.array(mat)
    harm=np.array(harm)
    project=harm.T*wt[:,None]
    assert np.linalg.norm(harm@project-np.eye(len(modes)))<1.e-11
    idx=modes.index((2,2))
    def self_integral(c):
        return np.einsum("lij,jl->il",mat,c)
    def solve(dist,control=False):
        companion=.08*mass
        D=dist*R
        angle=x if not control else z
        xx=r[:,None]
        ext=companion*(1/np.sqrt(D*D-2*D*xx*angle+xx**2)+
                  1/np.sqrt(D*D+2*D*xx*angle+xx**2)-2/D)
        ext+=.5*(mass+companion/4)/D**3*xx**2*(1-z*z)
        forcing=ext@project
        h=forcing.copy()
        for iteration in range(180):
            raw=base[:,None]+h@harm
            rho=np.maximum(0.,raw)**N-np.maximum(0.,base[:,None])**N
            fresh=forcing+self_integral(rho@project)
            diff=np.max(abs(fresh-h))
            h=fresh
            if diff<1.e-14:break
        assert diff<1.e-14 and np.max(raw[-1])<0
        return h[:,idx]/(1.5*companion/D**3),iteration
    real_y=2*x*x+z*z-1
    coeff=(real_y@project)[idx]
    linear=np.linalg.solve(np.eye(len(r))-mat[idx]*(N*np.maximum(base,0)**(N-1))[None,:],
                           coeff*r*r)
    mask=r<.45*R
    norm=np.linalg.norm(linear[mask])
    def error(a):return np.linalg.norm((a-linear)[mask])/norm
    coarse,_=solve(3.)
    fine,it=solve(9.)
    neg,_=solve(9.,True)
    null=np.linalg.norm(neg[mask])/norm
    print("k %.2f iterations %d relative defects %.2e %.2e axial control %.2e"%
          (k,it,error(coarse),error(fine),null))
    assert error(fine)<.002 and error(fine)<.1*error(coarse) and null<1.e-7
for k in [1.2,1.5,2.5]:run(k)
print("PASS nonlinear primary, tidal limit, free boundary collar and axisymmetric control.")

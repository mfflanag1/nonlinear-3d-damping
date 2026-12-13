"""Numerically separate a fractional term too small for direct subtraction."""
from model import np,coeff,solve_ivp,inner,R,S,N,g
from scipy.special import roots_legendre
nu=N+2
nodes,weights=roots_legendre(96)
x=(nodes+1)/2
def ylin(s,t):
    return 2*g*R**3*t/(R*np.sqrt(s)*(R+np.sqrt(s)))
def remainder(h):
    # Integrate the exact residual of the Lane--Emden equation from the
    # surface in units of h^(N+2) on 0 <= t/h <= 1.
    def rhs(u,z):
        s=S-h*u
        y=ylin(s,h*u)/h+h**(N+1)*z[0]
        assert y>=0
        return (z[1],(6*h*z[1]-3*y**N)/(4*s))
    out=solve_ivp(rhs,[0,1],[0.,0.],t_eval=x,method='DOP853',atol=1.e-24,
                  rtol=4.e-14,max_step=.02)
    assert out.success
    return out.y[0]
cs=-3*g**N/(2*(N+1)*(N+2))
observed=[]
for frac in (.97,.993):
    b=frac*S
    a=inner(b,26/25)
    e,j=coeff(a,b)
    L=2*e*S+j*j
    assert L>0
    lead=j/(2*S*np.sqrt(L))
    prediction=cs/(2*L*(nu+1))
    err=[]
    for h in (1.e-3,1.e-4,1.e-5,1.e-6):
        t=h*x
        s=S-t
        dp=2*s*remainder(h)
        d0=np.sqrt(2*e*s+j*j-2*s*ylin(s,t))
        d1=np.sqrt(d0*d0-h**nu*dp)
        integrand=j*dp/(2*s*d0*d1*(d0+d1))
        ratio=(weights@integrand)/2/lead
        print("b/S %.3f h %.1e estimate %.9e prediction %.9e"%(
                frac,h,ratio,prediction))
        err.append(abs(ratio/prediction-1))
    assert err[-1]<3.e-5 and err[-1]<.003*err[0]
    observed.append(ratio)
assert abs(observed[1]/observed[0])>3
print("PASS distinct fractional coefficients in the two imaginary angle maps.")

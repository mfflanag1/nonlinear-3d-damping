"""Material derivative by moving a particle and reintegrating the height primitive.
Use a genuine Lane-Emden frequency with an angle based at a local radial section.
"""
import numpy as np
from actions import table, roots_legendre, CubicSpline
from scipy.integrate import solve_ivp

def trial(k):
    star,E,om,lo,hi=table(k)
    # Re-express the clock as a function of energy. Positive-going section r0.
    grid=np.linspace(.03,.106,701)
    omega=CubicSpline(E(grid),om(grid))
    I=.074
    r0=.5*(lo(I)+hi(I))
    l=.32**2
    e=E(I)
    def W(r):return -star.y(r)+l/(2*r*r)
    w0=np.sqrt(2*(e-W(r0)))
    t,u=roots_legendre(60)
    eps=1.3e-4
    B=1.8*eps
    n=3
    def flow(h):
        if h==0:return r0,w0
        sol=solve_ivp(lambda time,v:(v[1],star.y(v[0],1)+l/v[0]**3+B),
                      [0,h],(r0,w0),rtol=1.e-12,atol=1.e-15,method='DOP853')
        assert sol.success
        return sol.y[:,-1]
    step=4.e-4
    zs=[flow(i*step) for i in [-2,-1,1,2]]
    def diff(fun):
        return np.dot([1,-8,8,-1],[fun(z,h*step) for z,h in zip(zs,[-2,-1,1,2])])/(12*step)
    def quad(a,b,fn):
        return .5*(b-a)*np.dot(u,fn((a+b)/2+(b-a)*t/2))
    def q(r,H):
        theta=omega(H)*quad(r0,r,lambda x:1/np.sqrt(2*(H-W(x))))
        return (1+2.9*(H-e))*np.exp(1j*n*theta)
    errs=[]; no_lower=[]; old=[]; new=[]; missing=[]
    for sign in [-1,1]:
        f=(-e)**k+sign*eps
        for s in [0.,11.,93.,400.]:
            def value(z,h,material):
                r,w=z
                H=w*w/2+W(r)
                def phase(y):
                    freq=omega(-y**(1/k)) if material else omega(H)
                    return np.exp(-1j*n*(s+h)*freq)+0*y
                return q(r,H)*quad((-H)**k,f,phase)
            lower=k*(-e)**(k-1)*w0*B*np.exp(-1j*n*s*omega(e))
            def pieces(y,twist):
                freq=omega(-y**(1/k))
                return (2.9*w0*B+twist*1j*n*(omega(e)-freq))*np.exp(-1j*n*s*freq)
            inner=quad((-e)**k,f,lambda y:pieces(y,1))
            numeric=diff(lambda z,h:value(z,h,True))
            direct=diff(lambda z,h:value(z,h,False))
            errs.append(abs(numeric-lower-inner)/eps**2)
            no_lower.append(abs(numeric-inner)/eps**2)
            missing.append(abs(numeric-lower-quad((-e)**k,f,lambda y:pieces(y,0)))/eps**2)
            new.append(abs(numeric-lower)/eps**2)
            old.append(abs(direct-lower)/eps**2)
    print('k %.2f material error %.3g omit endpoint %.3g omit mismatch %.3g cost %.4g direct %.4g'%(
           k,max(errs),min(no_lower),min(missing),max(new),max(old)))
    assert max(errs)<.005 and min(no_lower)>100 and min(missing)>.1
    assert max(old)>40*max(new)
for k in [1.06,1.5,2.5,3.29]:trial(k)
print('PASS moving height primitive on both sides of equilibrium, omission of the endpoint or frequency mismatch fails')

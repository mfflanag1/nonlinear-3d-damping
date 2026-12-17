"""Two asymptotic branches of an offset rotation with stellar-scale twist.

Solve for all the points of each orbit with Newton's method and a sparse
two-point Jacobian. A simple surrogate has a constant inner delay, and the
outer twist is linear in action. The code does not assume a continuous
pendulum trajectory is exact.
"""
import numpy as np
from scipy.optimize import root
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
pi=np.pi
L=12.
eta=.075


def turn(s,I,d,offset=eta):
    z=np.sqrt(2*I)*np.exp(1j*s)
    q=offset+(z-offset)*np.exp(1j*d)
    J=abs(q)**2*.5
    S=s+np.angle(q/z)+L*(J-1.)
    return S,J


def jac(s,I,d):
    h=1.e-6
    u,v=turn(s+h,I,d)
    w,x=turn(s-h,I,d)
    a,b=turn(s,I+h,d)
    c,e=turn(s,I-h,d)
    return (u-w)/(2*h),(a-c)/(2*h),(v-x)/(2*h),(b-e)/(2*h)


def fixed(s,d):
    result=root(lambda z:np.asarray(turn(*z,d))-z,[s,1.-d/L],tol=1.e-11)
    assert np.max(abs(result.fun))<2.e-14
    return result.x


def shoot(sign,d):
    start,base=fixed(0.,d)
    end,final=fixed(sign*pi,d)
    a,b,c,e=jac(end,final,d)
    assert abs(a*e-b*c-1.)<1.e-7
    sigma=np.arccosh(.5*(a+e))
    n=int(np.ceil(14/sigma))
    # Fix only endpoint angles. Shoot for intermediate angles and actions.
    s=end+(start-end)*(4/pi)*np.arctan(np.exp(-sigma*np.arange(n+1)))
    s[-1]=end
    I=base+np.diff(s)/L
    for it in range(10):
        S,J=turn(s[:-1],I,d)
        res=np.r_[S-s[1:],J[:-1]-I[1:]]
        if max(abs(res))<1.e-13: break
        a,b,c,e=jac(s[:-1],I,d)
        k=np.arange(n)
        rows=np.r_[k,k[1:],k[:-1],n+k[:-1],n+k[:-1],n+k[1:-1]]
        cols=np.r_[k,n+k[:-1],n+k[:-1],k[:-1],k[1:],n+k[:-2]]
        vals=np.r_[b,a[1:],-np.ones(n-1),e[:-1],-np.ones(n-1),c[1:-1]]
        jacmat=coo_matrix((vals,(rows,cols)),shape=(2*n-1,2*n-1))
        step=spsolve(jacmat.tocsc(),-res)
        I+=step[:n]
        s[1:-1]+=step[n:]
    assert max(abs(res))<1.e-12 and np.min(sign*np.diff(s))>0.
    # Measure decay well before the truncating endpoint.
    k0,k1=int(.39*n),int(.70*n)
    decay=np.log(abs((s[k0]-end)/(s[k1]-end)))/(k1-k0)
    assert abs(decay/sigma-1)<.015
    wrongs,wrongI=turn(s[:-1],I,d,0.)
    control=max(abs(wrongI[:-1]-I[1:]))
    assert control>.7*eta*d
    return I[0],sigma,abs(J[-1]-final),control


if __name__=="__main__":
    values=[]
    for d in [.016,.004,.001,.00025]:
        left,sigma,err1,c1=shoot(-1,d)
        right,_,err2,c2=shoot(+1,d)
        assert max(err1,err2)<2.e-6
        v=(right-left)/np.sqrt(eta*d)
        values.append(v)
        print(f"d {d:.5f} gap {right-left:.6e}, gap/sqrt(e) {v:.5f}, "
              f"exponent/sqrt(e) {sigma/np.sqrt(eta*d):.5f}, "
              f"miss {max(err1,err2):.2e}, wrong center {min(c1,c2):.2e}")
    assert min(values)>1. and max(values)<1.05*min(values)
    print("PASS distinct incoming values and stable decay on a two-center map")

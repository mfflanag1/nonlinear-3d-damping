"""Test uniform velocity expansion across the moving vacuum boundary.
Use a height translation plus a boost, integrating the two transverse
velocities exactly and the remaining velocity in the unboosted frame.
This checks the integrated coefficients, not an absolute remainder bound.
"""
from stars import Star,np,roots_legendre
from scipy.special import beta
def trial(k):
    st=Star(k)
    r=np.linspace(.06,st.R*1.04,241)
    y=np.where(r<=st.R,st.sol(np.minimum(r,st.R))[0],st.M*(1/r-1/st.R))
    A=.49+.13*r/(1+r)
    B=.61*r/(1+r)
    n=k+1.5
    W=4*np.pi*np.sqrt(2)*beta(1.5,k+1)
    s,w=roots_legendre(160)
    def data(eps):
        H=y+eps*A+.5*(eps*B)**2
        left=np.minimum(-np.sqrt(2*np.maximum(y,0)),eps*B-np.sqrt(2*np.maximum(H,0)))
        right=np.maximum(np.sqrt(2*np.maximum(y,0)),eps*B+np.sqrt(2*np.maximum(H,0)))
        # Split at the support of the shifted law, no boost of the test w.
        lo=eps*B-np.sqrt(2*np.maximum(H,0))
        hi=eps*B+np.sqrt(2*np.maximum(H,0))
        assert np.all(left<=lo) and np.all(hi<=right)
        vel=.5*((hi+lo)[:,None]+(hi-lo)[:,None]*s)
        gap=y[:,None]-.5*vel**2+eps*(A[:,None]+B[:,None]*vel)
        vals=np.pi/(k+1)*(hi-lo)[:,None]*np.maximum(gap,0)**(k+1)
        density=vals@w/W
        current=(vals*vel)@w/W
        ref=np.maximum(y,0)
        lin=n*ref**(n-1)*A
        quad=n*.5*(ref**(n-1)*B*B+(n-1)*ref**(n-2)*A*A)
        ed=max(abs((density-ref**n-eps*lin)/eps**2-quad))
        ec=max(abs((current-eps*B*ref**n)/eps**2-lin*B))
        wrong=max(abs((density-ref**n-eps*lin)/eps**2-n*(n-1)*.5*ref**(n-2)*A*A))
        assert max(abs(density-np.maximum(H,0)**n))<4.e-10
        return max(ed,ec),wrong
    a,b=data(.005)
    u,v=data(.0005)
    # At a stellar velocity boundary the undisplaced power and first
    # derivative vanish, but there is no bounded quadratic quotient for k<2.
    edge_ratio=10**(2-k)
    print('k %.2f normalized error %.4g to %.4g no boost cost %.5g pointwise edge factor %.4g'%(
        k,a,u,v,edge_ratio))
    assert u<.23*a and v>3*u
for k in [1.1,1.4,1.9,2.5,3.3]:trial(k)
print('PASS integrated density and current through vacuum, ignoring the quadratic boost gives a nonvanishing error')

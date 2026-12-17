"""Unperturbed action table via one-dimensional quadrature, finite positive j."""
from stars import Star,np,brentq,roots_legendre,CubicSpline

def table(k=2.,j=.32):
    st=Star(k)
    def W(r):return j*j/(2*r*r)-st.y(r)
    rc=brentq(lambda r:j*j+r**3*st.y(r,1),.02,1.8)
    b=np.linspace(rc+.10,2.5,601)
    E=W(b)
    assert E[-1]<0
    a=np.array([brentq(lambda t:W(t)-e,.01,rc) for e in E])
    t,w=roots_legendre(90)
    r=(a[:,None]+b[:,None])/2+((b-a)[:,None]/2)*np.sin(t*np.pi/2)
    dr=(b-a)[:,None]*(np.pi/4)*np.cos(t*np.pi/2)
    v=np.sqrt(2*(E[:,None]-W(r)))
    I=(v*dr)@w/np.pi
    omega=np.pi/((dr/v)@w)
    return st,CubicSpline(I,E),CubicSpline(I,omega),CubicSpline(I,a),CubicSpline(I,b)

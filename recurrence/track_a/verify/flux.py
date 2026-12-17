"""Direct moving-sublevel differencing at a genuinely non-axisymmetric launch."""
from lane_emden import Star,np,pi,quad
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

def test(k):
    st=Star(k)
    n,R=st.n,st.R
    beta=.035
    alpha=.1
    c=.32
    # p=x_1^2-x_2^2, Y=p/r^2, P=theta^(n+1)/(4*pi*(n+1)).
    # f=G(E)*(1+alpha*p*(v^2/2-mu*theta)+beta*v.(grad p+c*x)).
    # The even term has zero velocity integral at each x. Odd current is beta*P*(grad p+c*x).
    mu=1.5/(n+1)
    # theta <= min(1, M*(1/r-1/R)) by the enclosed mass bound.
    assert alpha*st.mass*R/4+beta*(2+c)*np.sqrt(st.mass*R/2)<.99
    # Newton quadrupole for rho_dot = -div J. Integrate radial source
    # -2*beta*r*theta^n*theta'/(4*pi); the exterior radial integral is exact.
    grid=np.linspace(0,R,60001)
    vals=st.y(grid).clip(min=0)
    fun=-2*beta*grid**5*vals**n*st.yp(grid)
    primitive=CubicSpline(grid,fun).antiderivative()
    def W2(r):
        return -((primitive(r)-primitive(0))/r**3+2*beta*r*r*st.y(r)**(n+1)/(n+1))/5
    def W0(r):return c*beta*st.y(r)**(n+2)/((n+1)*(n+2))
    def predicted(z):
        x,dx,u=st.pts(z,116)
        m=4*pi*np.sqrt(2*u)*st.G(z)[:,None]*dx
        slope=-np.sum(m*alpha*x*x*(u-mu*st.y(x))*W2(x)*4/15,axis=1)
        frozen=slope-np.sum(m*W0(x),axis=1)
        return slope,frozen
    # Compute the mass of the deformed sublevel in the ORIGINAL launch variables.
    # The actual material energy equals E+t*U_dot+O(t^2). No shell averages
    # occur here. Enforce the *same* phase volume by an independent scalar solve.
    q,w=quad(-1,1,8)
    phi=(2*pi/16)*np.arange(16)
    harmonic=((1-q[:,None]**2)*np.cos(2*phi)).reshape(-1,1)
    ang=np.repeat(w/32,16)[:,None]
    p,a=quad(0,pi/2,57)
    def integrals(z,t):
        edge=st.radius(np.array([z]))[0]*np.ones_like(harmonic)
        for i in range(7):
            edge-=(1-st.y(edge)+t*(W0(edge)+harmonic*W2(edge))-z)/(-st.yp(edge))
        x=edge*np.sin(p)
        y=st.y(x)
        u=z-1+y-t*(W0(x)+harmonic*W2(x))
        assert (u>0).all() and (u<y).all()
        W=4*pi*x*x*edge*np.cos(p)*a*ang
        volume=np.sum(W*(4*pi/3)*(2*u)**1.5)
        L=betainc(1.5,k+1,u/y)
        K=betainc(2.5,k+1,u/y)
        mass=np.sum(W*y**n/(4*pi)*(L+alpha*(x*x*harmonic)*mu*y*(K-L)))
        return volume,mass
    def slope(z,h):
        target=integrals(z,0.)[0]
        def compute(t):
            e=brentq(lambda v:integrals(v,t)[0]-target,z-.001,z+.001,xtol=2e-15)
            return integrals(e,t)[1]
        return (compute(h)-compute(-h))/(2*h)
    zs=np.array([.18,.43,.71,.86])
    f,wrong=predicted(zs)
    small=np.array([slope(z,.002) for z in zs])
    large=np.array([slope(z,.004) for z in zs])
    ext=(4*small-large)/3
    rel=np.linalg.norm(ext-f)/np.linalg.norm(f)
    miss=np.linalg.norm(wrong-ext)/np.linalg.norm(f)
    assert rel<2e-6 and miss>1 and f.min()<0<f.max()
    nodes,b=quad(0,1,128)
    balance=predicted(nodes)[0]
    ratio=abs(np.dot(b,balance))/np.dot(b,abs(balance))
    assert ratio<1e-6
    print(f'k={k:g} launch flux',*(f'{x:+.7e}' for x in f))
    print(f'  advected volume rel {rel:.2e} frozen boundary rel {miss:.3f} net/unsigned {ratio:.2e}')
for k in [1.05,1.5,2.]:test(k)
print('PASS moving rank, sign reversal, radial boundary motion and total cancellation')

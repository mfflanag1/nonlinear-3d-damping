"""Compute a perturbed potential from a wound launch density, then
measure clock error over the preparation delay. Use mass-preserving
dilation in stellar units. The input
is the linear height profile, with a smooth compact two-turn envelope.
"""
from stars import Star,np,roots_legendre,CubicSpline,brentq
from scipy.integrate import cumulative_simpson
def test(k):
    st=Star(k)
    y,x=roots_legendre(57)
    z,w=roots_legendre(155)
    a,b=np.meshgrid(.31+.17*y,3.25+1.45*z,indexing='ij')
    weight=np.outer(x*.17,w*1.45)
    env=np.outer((1-y*y)**5,(1-z*z)**5)
    a,b=a.ravel(),b.ravel()
    E,l=st.pair(a,b)
    assert max(E)<0
    qa=(2*E-st.dB(a))/(b-a)
    qb=(st.dB(b)-2*E)/(b-a)
    p=np.linspace(0,np.pi,95)
    s=a[:,None]+(b-a)[:,None]*np.sin(p*.5)**2
    X=s[:,1:-1]
    Q=(2*E[:,None]*X-st.B(X)-l[:,None])/((b[:,None]-X)*(X-a[:,None]))
    Q=np.column_stack((qa,Q,qb))
    time=.5*cumulative_simpson(1/np.sqrt(Q),x=p,axis=1,initial=0.)
    om=np.pi/time[:,-1]
    theta=time*om[:,None]
    # Integral of the first cosine on the part of the orbit below each r.
    radius=np.linspace(.30,2.4,481)
    table=np.empty((len(radius),len(a)))
    ix=np.arange(len(a))
    for i,r in enumerate(radius):
        u=np.arcsin(np.sqrt(np.clip((r*r-a)/(b-a),0.,1.)))*2*(len(p)-1)/np.pi
        j=np.clip(u.astype(int),0,len(p)-2)
        table[i]=np.sin(theta[ix,j]+(u-j)*(theta[ix,j+1]-theta[ix,j]))
    mass=8*np.pi**2*(b-a)*qa*qb/2/om*weight.ravel()*env.ravel()
    mass/=(mass@np.ones_like(mass))
    def U(x):return -st.y(x)-st.M/st.R
    t,d=roots_legendre(41)
    r0=1.12
    E0,ang=st.pair(.23,3.6)
    v2=2*(E0+st.y(r0))
    def rate(P):
        eq=lambda s:s*(v2+2*P(r0)-2*P(np.sqrt(s)))-ang
        a=brentq(eq,.09,1.1)
        b=brentq(eq,1.1,4.9)
        S=a+(b-a)*np.sin((1+t)*np.pi/4)**2
        return 4/np.dot(d,np.sqrt((S-a)*(b-S)/eq(S)))
    def ask(T,wound=True):
        eps=.6/T
        lam=1+eps
        # In launch coordinates the wave evolves with the dilated clock.
        m=table@(mass*(np.cos(T*om/lam**1.5) if wound else 1.))
        V=CubicSpline(radius,cumulative_simpson(m/radius**2,x=radius,initial=0.))
        target=lambda r:U(r/lam)/lam
        seen=lambda r:target(r)+eps*V(r/lam)/lam
        return T*abs(rate(seen)-rate(target)),T*abs(rate(U)-rate(target)),max(abs(m))
    A=ask(100)
    B=ask(400)
    wrong=ask(400,False)
    print('k %.2f mass leakage %.4g to %.4g phase error %.3g to %.3g fixed %.3g unwound %.3g'%(
          k,A[2],B[2],A[0],B[0],B[1],wrong[0]))
    assert B[0]<.01 and B[1]>.15 and wrong[0]>.01
    assert B[2]<.1*A[2]
for k in [1.19,2.,3.17]:test(k)
print('PASS clock from wound density, ignoring dilation or removing winding fails')

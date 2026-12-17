"""Test the rough-law Hessian by recomputing the entire inverse volume for perturbed wells."""
from lane_emden import Star,quad,pi,np

def h(r):return 1/(1+.28*r*r)
def hp(r):return -.56*r*h(r)**2
def check(k):
    st=Star(k)
    x,wt=quad(0,st.R,480)
    y=st.y(x)
    H=-st.yp(x)
    Hp=y**st.n - 2*H/x
    dep=np.sum(wt*st.n*y**(st.n-1)*H**2*x**2)
    field=np.sum(wt*(Hp**2*x**2+2*H**2))+2*st.R*st.yp(st.R)**2
    trans=abs(1-dep/field)
    quad_field=field+np.sum(wt*4*H**2)+st.R*st.yp(st.R)**2
    positive=1-dep/quad_field
    assert trans<2e-9 and positive>.20
    print(f'k={k:g} R={st.R:.7f} translation {trans:.2e} degree two {positive:.7f}')
    # Phase volume near a regular quadratic bottom must scale as z^3.
    zz=np.array([.001,.002,.004,.008])
    rr,dx,uu=st.pts(zz)
    volumes=(4*pi/3)*np.sum(dx*(2*uu)**1.5,axis=-1)
    assert np.max(abs(np.diff(np.log2(volumes))-3))<.05
    assert np.min(np.diff(np.log2(volumes)))>2.99
    if k==3.25:return
    # Fixed rank density, discontinuous in the rank and with two upward jumps.
    blocks=[(.0008,.23,.9),(.23,.44,1.1),(.44,.74,.93),(.74,.96,1.04)]
    z,w=np.hstack([np.vstack((a,b*c)) for a,b,c in
                   [(*quad(low,high,68),factor) for low,high,factor in blocks]])
    r,dx,u=st.pts(z,112)
    kv=4*pi*np.sqrt(2*u)*dx
    D=kv.sum(axis=1)
    av=(kv*h(r)).sum(axis=1)/D
    target=np.sum(kv*2*u/3,axis=1)
    a=st.G(z)
    def form(mean):
        return np.dot(w*a,np.sum(kv*(h(r)-mean[:,None])**2/(2*u),axis=1))
    correct=form(av)
    wrong=form(np.zeros_like(av))
    # Perturb W by t*h. For every e independently invert A_{W+t*h} at A_W(e).
    def inverse(t):
        Z=z+t*av
        edge=st.radius(z).copy()
        p,b=quad(0,pi/2,89)
        for repeat in range(5):
            for i in range(4):
                edge-=(1-st.y(edge)+t*h(edge)-Z)/(-st.yp(edge)+t*hp(edge))
            x=edge[:,None]*np.sin(p)
            dz=st.y(x)+Z[:,None]-1-t*h(x)
            assert (dz>0).all()
            K=16*pi**2*np.sqrt(2*dz)*x*x*edge[:,None]*np.cos(p)*b
            delta=(np.sum(K*2*dz/3,axis=1)-target)/K.sum(axis=1)
            Z-=delta
        assert max(abs(delta))<2e-13
        return Z
    def fd(t):
        return -np.dot(w*a*D,inverse(t)+inverse(-t)-2*z)/t**2
    coarse,fine=fd(.003),fd(.0015)
    extrap=(4*fine-coarse)/3
    err=abs(extrap/correct-1)
    assert err<1.2e-6 and abs(wrong/correct-1)>.25
    print(f'  decrement {correct:.9f} fresh inverse {extrap:.9f} rel {err:.2e} missing projection ratio {wrong/correct:.3f}')
for k in (1.05,1.5,2.,2.8,3.25):check(k)
print('PASS actual Lane-Emden stars, rank law jumps, bottom, translation and degree-two controls')

"""Independent pair-force integral for the two shells. Diagnostic, not interval arithmetic."""
from lane_emden import Star,np,quad,pi
from scipy.special import expit

def gate(x):
    return expit(-1/np.maximum(x,1e-12)+1/np.maximum(1-x,1e-12))

def sample(star,t,wrong=False,N=72):
    R,M,n=star.R,star.mass,star.n
    s=t*R
    alpha=.65
    beta=t**12
    def shell(i):
        u,w=quad(0.,1.,N)
        r=R-s*(i+u)
        return r,w*s*r*r*star.y(r)**n*np.exp(4-1/u-1/(1-u))
    y1,z1=shell(4)
    y2,z2=shell(2)
    m=z1.sum()
    z2*=m/z2.sum()
    y=np.r_[y1,y2]
    a=np.r_[z1,z2]
    d=alpha*np.r_[z1,(1 if wrong else -1)*z2]
    c=-np.dot(d,y)/3
    j=np.sum(d/y**2)/3
    # A smooth core cutoff. Use the star's actual radial mass. The inner
    # corrective dipole is a bump times r cos(theta), normalized by its moment.
    rs=[]; ws=[]
    for l,r in [(0,R/4),(R/4,R/2),(R/2,R-9*s),(R-9*s,R-8*s)]:
        pts,w=quad(l,r,N)
        rs.extend(pts); ws.extend(w)
    x=np.array(rs)
    base=np.array(ws)*x*x*star.y(x)**n
    core=base*gate((R-x)/s-8)
    Mc=M-2*m-beta*M
    core*=Mc/core.sum()
    e=base*x*gate(2-4*x/R)
    e*=3*c/np.dot(e,x)
    assert np.max(abs(e)-core)<1.e-14 and Mc>0.
    assert abs(np.dot(e,x)+np.dot(d,y))<1.e-13*abs(np.dot(d,y))
    # Independent Newton force by direct pair angle integration. At fixed
    # relative cosine w, averaging over rigid rotations contributes 1/3.
    # A product of both dipoles is odd under simultaneous inversion.
    X=x[:,None]; Y=y[None,:]
    C=core[:,None]*d[None,:]/3
    E=e[:,None]*a[None,:]/3
    def force(order):
        u,wt=quad(0.,1.,order)
        value=0.
        for h,q in zip(u,wt):
            w=1-2*h*h
            sep2=(Y-X)**2+4*X*Y*h*h
            value+=2*h*q*np.sum((C*(Y-X*w)+E*(Y*w-X))/sep2**1.5)
        return value
    p=force(112); p0=force(76)
    err=max(abs(p-p0),abs(p-Mc*j))/abs(Mc*j)
    # D^2(x chi) bound on the transition, via radial derivatives.
    u,w=quad(0.,1.,144)
    r=R-(u+6)*s
    g=gate(u); gp=(1/u**2+1/(1-u)**2)
    gpp=-2/u**3+2/(1-u)**3
    du=g*(1-g)*gp
    ddu=g*(1-g)*(gpp+(1-2*g)*gp**2)
    D=beta*np.dot(w*s*r*r*star.y(r)**n,3*abs(du)/s+r*abs(ddu)/s**2)
    # A generously inflated estimate on these profiles. Beta perturbations
    # in the force moment are tested separately on the scale of the signal.
    A=M+6.
    penalty=4*R*A*D
    bg=beta*M*(1+R*du.max()/s)*(A+(M+1.))
    assert err<4e-7 and abs(p)>penalty+bg
    if wrong:
        assert c*p<0.
    else:
        assert c>0. and p>0.
    return c,p,penalty/abs(p),bg/abs(p),err
def run():
    print('index thickness/R core_moment direct_force speed_cost/force background_scale/force pair_rel_error')
    for k in (1.05,1.5,2.,2.8,3.25):
        star=Star(k)
        for t in (.03,.015,.0075):
            a=sample(star,t)
            print(f'{k:g} {t:g}',*(f'{v:.4e}' for v in a))
        w=sample(star,.015,wrong=True)
        print('same-sign control, moment times force',f'{w[0]*w[1]:.4e}')
    print('PASS direct Newton angles, transition and first moment. Same-sign dipoles fail the departure test.')
if __name__=='__main__':run()

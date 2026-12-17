"""At one time prescribe two phase profiles on the same actual star,
evolve their derivatives by the two kinetic equations, and differentiate
the field energy via Poisson (not via the continuity equation). Check
the modulated functional derivative and retain the quadratic current.
"""
from stars import Star,np,roots_legendre
from scipy.integrate import cumulative_simpson,simpson
from scipy.special import beta
def test(k):
    s=Star(k)
    eps=.16
    L=2.
    r=np.linspace(0,L,251)
    y=s.y(r)[:,None,None]
    R=r[:,None,None]
    force=s.y(r,1)[:,None,None]
    u,wt=roots_legendre(32)
    x,g=roots_legendre(16)
    phi=np.pi/4*(1+u)[None,:,None]
    v=np.sqrt(2*y)*np.sin(phi)
    w=v*x[None,None,:]
    weights=(2*np.pi*v**2*np.sqrt(2*y)*np.cos(phi)*np.pi/4
             *wt[None,:,None]*g[None,None,:])
    Y=y-v*v/2
    C=1/(16*np.pi**2*np.sqrt(2)*beta(1.5,k+1))
    P=k*C*Y**(k-1)
    avg=lambda z:(weights*z).sum(axis=(1,2))
    def field(z):
        out=-4*np.pi*cumulative_simpson(r*r*avg(z),x=r,initial=0)
        out[1:]/=r[1:]**2
        return out[:,None,None]
    def packet(a,b):
        env=(1-R*R/L**2)**4
        deriv=-8*R/L**2*(1-R*R/L**2)**3
        base=a+b*R*w
        return (Y**2*env*base,Y**2*(w*deriv*base+b*env*(v*v+R*force)),
                -2*Y*w*env*base+Y**2*env*b*R)
    g,G,gw=packet(.25,.32)
    h,H,hw=packet(.79,-.65)
    f=C*(Y+eps*g)**k
    fa=C*(Y+eps*h)**k
    ref=C*Y**k
    B=field(f-ref)
    b=field(P*h)
    ft=k*C*(Y+eps*g)**(k-1)*(w*B-eps*(G+B*gw))
    ht=-H+w*b
    B1=B-eps*b
    B1t=field(ft-eps*P*ht)
    # Integrate radial primitives, including the monopole tail.
    volume=lambda z:4*np.pi*simpson(r*r*avg(z),x=r)
    fieldterm=simpson(r*r*(B1*B1t).ravel(),x=r)+L**3*float((B1*B1t)[-1,0,0])
    direct=volume(eps*(g-h)*ft-eps*ht*(f-fa))-fieldterm
    drive=-volume(eps*B*hw*(f-fa))
    current=-volume(w*B1*(fa-ref-eps*P*h))
    err=abs((drive+current)/direct-1)
    omit=abs(drive/direct-1)
    print('k %.2f Poisson derivative %.6g direct mismatch %.3g omit current %.4g'%(
          k,direct,err,omit))
    assert err<1.e-4 and omit>.08
for k in [1.11,1.5,2.15,3.3]:test(k)
print('PASS modulated energy including the exact field derivative, dropping the nonlinear current fails')

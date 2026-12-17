"""Compute the dilation curvature from velocity moments and from the
spatial pressure form. Densities and velocities use 4 pi rho=y^n.
"""
from stars import Star,np,roots_legendre
from scipy.special import roots_jacobi
def compare(k,shape):
    S=Star(k)
    g,h=roots_legendre(200)
    r=(1+g)*S.R/2
    dr=h*S.R*r*r/2
    y,neg=S.sol(r)
    p=-neg
    rho=y**(k+1.5)
    pressure=rho*y/(k+2.5)
    b=r*np.exp(-shape*r*r)
    bp=(1-2*shape*r*r)*np.exp(-shape*r*r)
    target=np.dot(dr,rho*p*b*b/r+3*pressure*(bp-b/r)**2)
    miss=np.dot(dr,rho*p*b*b/r)
    a,u=roots_jacobi(23,k-1.,.5)
    u/=sum(u)
    l,w=roots_legendre(11)
    w/=2
    vel2=y[:,None]*(1+a)
    # integrate the phase generator against the derivative of the polytrope.
    densityP=rho*(k+1.5)/y
    tot=0.
    for mu,v in zip(l,w):
        D=vel2*(mu**2*bp+(1-mu**2)*b/r)[:,None]-(p*b)[:,None]
        tot+=v*np.dot(dr*densityP,(D*D)@u)
    grav=np.dot(dr,(rho*b)**2)
    curv=tot-grav
    err=abs(curv/target-1)
    print('k %.2f shape %.2f kinetic %.6g field %.6g curvature %.6g identity %.3g omit strain %.4g'%(
        k,shape,tot,grav,target,err,abs(miss/target-1)))
    assert target>0 and err<3.e-7 and grav/target>.05
    if shape: assert abs(miss/target-1)>.18
for k in [1.04,1.5,2.1,2.5,3.3]:
    for shape in [0.,.34]:compare(k,shape)
print('PASS initial bulk loss from phase integrals, omitting gravity or the strain term on a varying shift fails')

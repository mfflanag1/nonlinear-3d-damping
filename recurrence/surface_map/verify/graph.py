"""Poisson bracket tested on exact canonical graphs; two incidence probes.
The first half uses a local flat cotangent chart, the second uses S^2.
"""
import numpy as np
n=128
t=np.arange(n)*2*np.pi/n
theta,x,y=np.meshgrid(t[:],t[::2],t[::4],indexing='ij')
def calc(P,variant):
    a,b=P
    phase=theta+x
    osc=theta+2*y
    A=.38*np.sin(phase)+.13*np.cos(osc)
    At=.38*np.cos(phase)-.13*np.sin(osc)
    Ax=.38*np.cos(phase)
    Ay=-.26*np.sin(osc)
    # generating function x.P + A |P|^2 / 2 in the direction chart
    w=(a*a+b*b)/2
    h=At*w
    J=1+a*Ax+b*Ay
    assert J.min()>.5
    # Finite momentum derivatives in incoming coordinates, obtained
    # by separately inverting the implicit momentum relation.
    p1,p2=a+Ax*w,b+Ay*w
    def moment(s,r):
        # P=p-A_grad * W, W=|P|^2/2, stable root.
        c=1+s*Ax+r*Ay
        W=(s*s+r*r)/(c+np.sqrt(c*c-(Ax*Ax+Ay*Ay)*(s*s+r*r)))
        return At*W, W
    step=1.e-5
    def diff(d1,d2):
        hi=moment(p1+step*d1,p2+step*d2)
        lo=moment(p1-step*d1,p2-step*d2)
        return [(u-v)/(2*step) for u,v in zip(hi,lo)]
    hx,gx=diff(1,0)
    hy,gy=diff(0,1)
    # Test function -cos(x-2y), no boundary terms on the angular torus.
    cal=h-p1*hx-p2*hy
    rot=h*np.sin(x-2*y)*(gx-2*gy)
    weight=J if not variant else 1.
    return np.array([(weight*s).mean() for s in (cal,rot)])
for p in [(.4,.22),(.68,-.25),(-.53,.48)]:
    good=calc(p,False)
    bad=calc(p,True)
    print('P=(%+.2f,%+.2f)  identities %+.2e %+.2e  omitted volume %+.2e %+.2e'%(
        *p,*good,*bad))
    assert max(abs(good))<1.e-9 and min(abs(bad))>1.e-6
# Nonradial moment test with compact cutoff. Use q=(x,y) and phase variable
# theta+x; the other wave has phase theta+2y. Only the phase difference
# enters the test, so these two combinations are uniform on a 2-torus.
L0=48
a0=2*np.pi*np.arange(L0)/L0
t1,t2=np.meshgrid(a0,a0)
ax=.38*np.cos(t1).reshape(-1)
ay=-.26*np.sin(t2).reshape(-1)
at=ax+ay/2
test=np.sin(t1-t2).reshape(-1)
def weighted(M):
    q,w=np.polynomial.legendre.leggauss(M)
    pol=np.arange(2*M)*np.pi/M
    c,s=np.cos(pol),np.sin(pol)
    R=.81
    result=np.zeros(3)
    for u,weight in zip(q,w):
        r=R*(1+u)/2
        a,b=r*c,r*s
        # Gradient of (sin(P1)+.3*P2^2)*(1-r^2/R^2)^4, zero extension.
        cut=1-(r/R)**2
        val=np.sin(a)+.3*b*b
        f=np.cos(a)*cut**4-8*a/R**2*val*cut**3
        g=.6*b*cut**4-8*b/R**2*val*cut**3
        J=1+a[:,None]*ax+b[:,None]*ay
        assert J.min()>.55
        du=f[:,None]-2*g[:,None]-(f[:,None]*ax+g[:,None]*ay)*(a[:,None]-2*b[:,None])/J
        integrand=.5*r*r*at*test*du
        result+=r*weight*(R/2)*2*np.pi*np.array([
            np.mean(J*integrand),np.mean(integrand),np.mean(abs(J*integrand))])
    return result
for M in (10,18):
    out=weighted(M)
    print('nonradial order %2d identity %+.3e  unweighted %+.3e  absolute %.6e'%(M,*out))
    assert abs(out[0])<5.e-12 and abs(out[1])>1.e-7 and out[2]>1.e-5
# Circle anisotropy and nonuniform sphere density must be detected separately.
a=np.arange(512)*np.pi/256
L=np.column_stack((np.cos(a),np.sin(a),np.zeros_like(a)))
N=np.array([0.,0.,1.])
twist=np.cross(N,L)[:,0]
bad=(twist*(1+L[:,1]/2)).mean()
assert abs(twist.mean())<2.e-15 and abs(bad)>.24
r=np.linspace(.0001,1.,16000)
chi=(1-r*r)**4
dchi=-8*r*(1-r*r)**3
# A smooth endpoint cutoff at r=1. Removing a tiny ball at zero does not
# affect the limiting test. A radial density proportional to r is undetected.
f=chi+.5*r*dchi
admiss=np.trapezoid(f*r**3,r)
exception=np.trapezoid(f*r,r)
print('circle defect %.6f  radial observable %.8f  exceptional power %.2e'%(bad,admiss,exception))
assert abs(admiss)>.01 and abs(exception)<2.e-8
print('PASS exact graph integrals, missing Jacobian and both incidence controls distinguished')

"""Solve the three nonlinear constraints with a prescribed remote shell at time zero.
The shell here is a test population; this does not integrate the periodic motion.
"""
from primary import Primary,np,pi,roots_legendre
def envelope(S,d,p):
    D=d**(-6-4*min(1,S.k-1))
    m=d*S.M
    vc=np.sqrt(S.M/D)
    a,w=roots_legendre(20)
    t=(a+1)/2
    w=w*(1+d*t)**2
    w=w/sum(w)
    R=D*(1+d*t)
    Z=3+3*d+d*d
    mass=m*t*(3+3*d*t+d*d*t*t)/Z
    kinetic=m*vc**2*(1+4*d*d/3)/2
    H=kinetic-m*(w@((S.M-m+mass)/R))
    volume=4*pi*D**3*d*Z/3 * (8*pi*vc**3*d*d)
    height=m/volume
    return np.array([m,H,m*height,m*height**(p-1)])
for k in (1.5,2.25):
    S=Primary(k,nr=730,nv=152,ns=412)
    p=1+1/k
    lam=S.amp**(-1/k)/p
    V0,X0=S.solve(np.zeros(3))
    B=S.control_matrix()[:3]
    errors=[]
    for d in (.0002,.00005,.0000125,.000003125,.00000078125):
        ext=envelope(S,d,p)
        q=np.zeros(3)
        initial=None
        for i in range(18):
            V,X=S.solve(q)
            r=X[:3]-X0[:3]+ext[:3]
            norm=np.linalg.norm(r/abs(X0[:3]),np.inf)
            if norm<2.e-12:break
            if i==1:initial=norm
            q-=np.linalg.solve(B,r)
        ratio=(X[3]-X0[3]+ext[3])*lam/(-S.e*ext[0])
        pred=-S.e*ext[0]/lam
        errors.append(abs(ratio-1))
        print('k %.2f mass %.6g  first %.2e  final %.1e  ratio %.7f  steps %d'%
                  (k,d,initial,norm,ratio,i))
        assert norm<2.e-12 and initial>20*norm and pred>0
    assert errors[-1]<.003 and errors[-1]<errors[0]/5
print('PASS simultaneous mass, energy, square and distinguished excess; one-step control fails')

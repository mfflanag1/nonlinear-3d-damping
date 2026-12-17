"""Advect a corrugated graph on a Lane-Emden action slice. Compare direct
minimum projected variation of the polygon with the averaged derivative.
"""
from actions import table,np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
def trial(k):
    st,E,om,a,b=table(k)
    m=300
    # Build angle-to-orbit coefficients throughout the action band.
    I=np.linspace(.035,.10,m)
    phi=np.linspace(0.,np.pi,801)
    r=a(I)[:,None]+(b(I)-a(I))[:,None]*(1-np.cos(phi))/2
    p2=2*(E(I)[:,None]+st.y(r))-.32**2/r**2
    v=np.sqrt(np.maximum(0.,p2))
    dt=(b(I)-a(I))[:,None]*np.sin(phi[1:-1])/2/v[:,1:-1]
    dt=np.column_stack([dt[:,0],dt,dt[:,-1]])
    clock=cumulative_simpson(dt,x=phi,axis=1,initial=0)
    angle=np.pi*clock/clock[:,-1,None]
    h=np.linspace(0.,2*np.pi,1025)
    arc=np.where(h>np.pi,2*np.pi-h,h)
    v[:,[0,-1]]=0.
    Z=np.array([CubicSpline(y,x)(arc)+1j*np.sign(np.pi-h)*CubicSpline(y,u)(arc)
                for y,x,u in zip(angle,r,v)])
    names=np.linspace(0,np.pi,91,endpoint=False)
    turns=[]
    for d in names:
        turns.append(np.abs(np.diff((Z*np.exp(1j*d)).real,axis=1)).sum(axis=1))
    # For I=I0+A*cos(phi), the integrated derivative weight traverses this
    # action interval twice. Deliberately compare to full arclength, too.
    from scipy.integrate import trapezoid
    ref=min(trapezoid(t*abs(om(I,1)),I) for t in turns)/np.pi
    full=trapezoid(abs(np.diff(Z,axis=1)).sum(axis=1)*abs(om(I,1)),I)/np.pi
    source=np.linspace(0.,2*np.pi,180001)
    J=.0675+.0325*np.cos(source)
    def interp(Y):
        j=(J-I[0])/(I[1]-I[0])
        i=np.minimum(j.astype(int),m-2)
        y=(Y%(2*np.pi))*1024/(2*np.pi)
        l=np.minimum(y.astype(int),1023)
        def at(idx):return (1-y+l)*Z[idx,l]+(y-l)*Z[idx,l+1]
        return (1-j+i)*at(i)+(j-i)*at(i+1)
    def result(t,F):
        dz=np.diff(interp(source+t*F))
        return min(abs((dz*np.exp(1j*d)).real).sum() for d in names)/t
    test=result(11000.,om(J))
    flat=result(11000.,om(J.mean()))
    print('k %.2f predicted %.7f measured %.7f ratio %.6f full %.7f flat %.7f'%(
       k,ref,test,test/ref,full,flat))
    assert abs(test/ref-1)<.02 and full>1.2*ref and flat<.03*ref
for k in (1.3,2.,3.2):trial(k)
print('PASS direction-optimized contour growth, total length and zero twist give different answers')

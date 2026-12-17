"""Differentiate the corrected disk action for an anharmonic stellar flow.
Integrate evolving boundary fibers in physical (r,w), compare with endpoint
displacements from two nearby flows. No circular-frequency formula is used.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import simpson
from star import Star

star=Star(1.5)
rad=np.linspace(.35,3.0,2700)
U=CubicSpline(rad,star.values(rad)[0])
theta=2*np.pi*np.arange(1152)/1152
j0=.62
T=1.4
t=np.linspace(0,T,161)
ct,st=np.cos(theta),np.sin(theta)

def boundary(j):
    # Exact affine area-preserving identifications in the angular parameter.
    r=1.63+.34*ct+.26*(j-j0)
    w=.135+.22*st+(.19+1.8*(j-j0))*.34*ct
    def force(y):
        return j*j/y**3-U(y,1)
    h=t[1]-t[0]
    path=[]
    for _ in t:
        path.append((r,w))
        a=force(r)
        b=force(r+h*w/2)
        c=force(r+h*w/2+h*h*a/4)
        d=force(r+h*w+h*h*b/2)
        r,w=r+h*w+h*h*(a+b+c)/6,w+h*(a+2*b+2*c+d)/6
    return np.asarray(path)

def integrate(j,path):
    # Nodal slices between the two intersections of a strictly convex curve
    # with vertical lines. Use boundary spans to compute the meeting integral.
    records=[]
    ends=[]
    for i,(r,w) in enumerate(path):
        dr=np.roll(r,-1)-r
        dw=np.roll(w,-1)-w
        assert min(dr*np.roll(dw,-1)-dw*np.roll(dr,-1))>0
        # Polygon quadrature with piecewise linear upper and lower velocities.
        ix=np.argsort(np.abs(dr))[0]
        assert abs(dr[ix])>1.e-13
        grid=np.sort(r)
        mid=(grid[1:]+grid[:-1])/2
        R=np.r_[r,r]
        W=np.r_[w,w]
        l=r.argmin()
        m=r.argmax()
        if m<l: m+=len(r)
        RR=np.r_[R,r]
        WW=np.r_[W,w]
        lo=np.interp(grid,RR[l:m+1],WW[l:m+1])
        hi=np.interp(grid,RR[m:l+len(r)+1][::-1],WW[m:l+len(r)+1][::-1])
        assert (hi-lo).min()>-1.e-9
        z=.5*(hi+lo)
        ant=np.r_[0.,np.cumsum(np.diff(grid)*(z[1:]+z[:-1])/2)]
        if i in (0,len(path)-1):
            ends.append(np.interp(r,grid,ant))
        def terms(x,L,H):
            width=H-L
            return np.array([(H**3-L**3)/6-(U(x)+.5*(j/x)**2)*width,
                        width**3/6,width*j/x**2,width])
        val=terms(grid,lo,hi)
        vm=terms(mid,(lo[1:]+lo[:-1])/2,(hi[1:]+hi[:-1])/2)
        records.append((val[:,1:]+val[:,:-1]+4*vm)@np.diff(grid)/(12*np.pi))
    vals=simpson(np.asarray(records),x=t,axis=0)
    assert abs(vals[3]/T-.34*.22/2)<4.e-7
    return vals,np.asarray(ends)

ej=1.2e-4
Y=boundary(j0)
Yp,Ym=boundary(j0+ej),boundary(j0-ej)
v,P=integrate(j0,Y)
dv=(integrate(j0+ej,Yp)[0]-integrate(j0-ej,Ym)[0])/(2*ej)
dY=(Yp-Ym)/(2*ej)
def endpoint(i):
    R,W=Y[i]
    DR,DW=dY[i]
    der=lambda x:(np.roll(x,-1)-np.roll(x,1))*len(theta)/(4*np.pi)
    return np.mean(P[i]*(DR*der(W)-DW*der(R)))
a=endpoint(-1)-endpoint(0)
rhs=a-v[2]
print(f"direct dL={dv[0]:.8f} dMeeting={dv[1]:.8f} endpoint={a:.8f} angle={v[2]:.8f}")
for factor in (.5,0,1):
    err=abs(dv[0]-factor*dv[1]-rhs)
    print(f"factor={factor:g} residual={err:.4g}")
    if factor==.5:
        assert err<2e-6
    else:
        assert err>5.e-5
assert abs(a)>.0001
print("PASS fixed-area angular derivative. Omitting or doubling the meeting correction fails.")

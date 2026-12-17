"""Test the two-fold geometry in the true stellar potential, independently shooting
both sides from their contact data. Integrate inverse contact lengths at three times.
The fields constructed here are from the leading characteristic term only.
"""
from radialclock import Star,np,solve_ivp,brentq
from scipy.interpolate import CubicSpline

def run(k):
    star=Star(k)
    rg=np.linspace(.5,1.6,2000)
    grav=CubicSpline(rg,star.sol(rg)[1])
    def flow(j,x0,tinit,tend,dense=False):
        def eq(t,x):return x[1],float(grav(x[0]))+j*j/x[0]**3
        if tinit==tend:return np.array(x0)
        sol=solve_ivp(eq,(tinit,tend),x0,method="DOP853",rtol=2.e-13,atol=1.e-15,dense_output=dense)
        assert sol.success and min(sol.y[0])>.5 and max(sol.y[0])<1.6
        return sol.sol if dense else sol.y[:,-1]
    j0=.2
    j=.54
    probe=flow(j0,[.94,.35],0.,.36,True)
    def x(t,s,eta,J=j):
        r,w=probe(s)
        return flow(J,[r+eta,w],s,t)
    def level(point):
        r,w=point
        return (star.sol(r)[0]-.5*(w*w+j*j/r**2))**k
    s=.173
    h=1.e-5
    ds=(x(0,s+h,0)-x(0,s-h,0))/(2*h)
    de=(x(0,s,h)-x(0,s,-h))/(2*h)
    det=ds[0]*de[1]-de[0]*ds[1]
    diff=(level(x(0,s+h,0))-level(x(0,s-h,0)))/(2*h)
    pred=(j**2-j0**2)/probe(s)[0]**3
    assert abs(det-pred)<1.e-8 and diff>.02
    # If the momenta coincide the transverse chart collapses.
    bad=np.linalg.norm(x(0,.03,0,j0)-x(0,.31,0,j0))
    assert bad<1.e-10
    steps=10.**(-np.arange(5.,9.))
    # Midpoint quadrature for three contact times and a representative momentum.
    masses=[]
    for h in steps:
        work=0.
        for t in [.125,.18,.235]:
            r,w=probe(t)
            def d(s,sign):return x(t,s,sign*1.5*h)[0]-r
            lo=brentq(lambda s:d(s,-1),.06,t)
            hi=brentq(lambda s:d(s,-1),t,.3)
            assert min(d(s,1.) for s in [lo,t,hi])>h
            # For a uniform contact window, retained mass is the strip width times its time length.
            work+=w/r**2*(hi-lo)*h
        masses.append(work)
    slope=np.polyfit(np.log(steps),np.log(masses),1)[0]
    print('k %.1f det %.7g slope of law %.6g same j %.3g work slope %.7f'%(k,det,diff,bad,slope))
    assert abs(slope-1.5)<.002
for index in (1.13,2.,3.23):run(index)
print('PASS stellar contact chart and enclosed mass scaling, equal momenta collapse the chart')

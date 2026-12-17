"""Return sensitivity on perturbed near-circles, also shrinking to the center.
Solve Lane-Emden in raw enthalpy units and integrate the radial Jacobi equation.
The local force perturbation is used only in the annulus explored by the orbit.
"""
from radialclock import Star,np,solve_ivp
def sample(star,h,ratio):
    rc=ratio*h if ratio else .82
    def force(r):
        y,yp=star.sol(r)
        return -yp, y**star.n+2*yp/r
    j2=rc**3*force(rc)[0]
    def trial(strength):
        def ode(t,Y):
            r,w,dr,dw=Y
            u,v=force(r)
            phase=(r-rc)/h
            return (w,j2/r**3-u-strength*np.sin(phase),
                    dw,(-3*j2/r**4-v-strength*np.cos(phase)/h)*dr)
        def turn(t,Y):return Y[1]
        turn.terminal=True
        turn.direction=1
        flight=solve_ivp(ode,(0.,8.),[rc+h,0.,1.,0.],events=turn,
            rtol=8.e-13,atol=5.e-15,method='DOP853',max_step=.07)
        assert flight.status==1 and min(flight.y[0])>rc-1.5*h
        y=flight.y[:,-1]
        dT=-2*y[3]/ode(flight.t[-1],y)[1]
        return dT
    ref=trial(0.)
    good=trial(-4*h**5)/ref
    weak=trial(-4*h**3)/ref
    print('k %.1f rc %.5f h %.5f derivative %.7g ratio %.8f control %.7g'%(
        star.n-1.5,rc,h,ref,good,weak))
    assert ref>0 and abs(good-1)<.025 and abs(weak-1)>.025
    return abs(good-1)
for k in (1.2,2.8):
    star=Star(k)
    for ratio in (0.,2.):
        errors=[sample(star,h,ratio) for h in (.04,.02,.01,.005)]
        assert errors[-1]<.1*errors[0]
print('PASS near-circle and central return derivatives, slow force-gradient decay fails the same test')

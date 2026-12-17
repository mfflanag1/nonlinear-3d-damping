"""Gradient of a prescribed launch wave evaluated by finite differences in
physical radial velocity and independently by the derivative of radial frequency.
Tests one component on an action slice, not the complete minimum theorem.
"""
from actions import table,CubicSpline,np
def trial(k):
    st,E,om,lo,hi=table(k)
    j=.32
    grid=np.linspace(.023,.117,501)
    clock=CubicSpline(E(grid),om(grid))
    # Use a radial phase section r=r0 traversed upwards by all the sampled actions.
    r0=.5*(hi(.051)+lo(.051))
    W=-st.y(r0)+j*j/(2*r0*r0)
    a,b=E(.041),E(.10)
    v=np.linspace(np.sqrt(2*(a-W)),np.sqrt(2*(b-W)),10001)
    G=lambda w:W+.5*w*w
    env=lambda e:np.sin(np.pi*(e-a)/(b-a))**4
    e=G(v)
    c=.42/max(abs(clock(e,1)))
    leading=c*k*(-e)**(k-1)*env(e)*v*clock(e,1)
    target=max(abs(leading))
    def estimate(eps):
        def u(x):
            energy=G(x)
            return (-energy+eps*env(energy)*np.sin(c/eps*clock(energy)))**k-(-energy)**k
        dv=.0003*eps
        dq=(u(v+dv)-u(v-dv))/(2*dv)
        miss=max(abs(dq-leading*np.cos(c/eps*clock(e))))
        return max(abs(dq))/target,miss/target
    wide=estimate(3.e-4)
    narrow=estimate(1.e-5)
    print('k %.2f gradient %.5g ratios %.6f %.6f normalized residual %.4g to %.4g'%(
          k,target,wide[0],narrow[0],wide[1],narrow[1]))
    assert target>.015 and abs(narrow[0]-1)<.007
    assert narrow[1]<.006 and narrow[1]<.1*wide[1]
for k in [1.11,1.5,2.5,3.2]:trial(k)
print('PASS nonvanishing launch gradient from the phase derivative, unshifted prediction would give zero')

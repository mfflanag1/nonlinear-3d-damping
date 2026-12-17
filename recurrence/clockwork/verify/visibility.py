"""Numerical first-harmonic Abel inverse on one family of stellar turns.
Cell means of a test profile are observed at nested squared-radius thresholds.
This samples the frequency range. It does not certify its edge.
"""
from stars import Star,CubicSpline,np,brentq,roots_legendre
def trial(k):
    st=Star(k)
    R=st.R
    r=np.linspace(0,R,50001)
    st.y=CubicSpline(r,st.sol(r)[0])
    # Compare chosen frequency with a sample of the energy edge.
    mins=[]
    for a in np.linspace(0,.95*st.rc**2,40):
        b=brentq(lambda s:st.B(a)-st.B(s),st.rc**2,R**2*(1+1.e-9))
        mins.append(st.freq(a,b))
    freq=st.freq(0,.82*R**2)
    assert 1.<freq/min(mins)<1.8
    N=11
    S=.51
    knots=np.linspace(0,S,N+1)
    data=np.zeros((N,N))
    wrong=np.zeros_like(data)
    g,h=roots_legendre(14)
    p,t=roots_legendre(55)
    for j,(left,right) in enumerate(zip(knots[:-1],knots[1:])):
        # Quadratic substitution at upper endpoint of the current cell.
        for z,w in zip((1+g)/2,h/2):
            a=right-(right-left)*z*z
            b=brentq(lambda s:st.freq(a,s)-freq,.46*R**2,R**2)
            E,l=st.pair(a,b)
            assert E<0 and b>S
            phi=2*np.arcsin(np.sqrt((knots[j+1:]-a)/(b-a)))
            arg=phi[:,None]*(1+p)/2
            y=a+(b-a)*np.sin(arg/2)**2
            # Time in radians from pericenter at each threshold.
            dt=np.sqrt((y-a)*(b-y)/(2*E*y-st.B(y)-l))
            theta=.25*freq*phi*(dt@t)
            weight=2*(right-left)*z*w
            data[j:,j]+=weight*np.sin(theta)
            wrong[j:,j]+=weight*theta
    assert min(np.diag(data))>0
    # Generate the data independently by real flight integration at new action nodes.
    source=np.sin(1.37*np.arange(N))+.8
    from scipy.integrate import solve_ivp
    nodes,weights=roots_legendre(19)
    rhs=np.zeros(N)
    for j,(left,right) in enumerate(zip(knots[:-1],knots[1:])):
        for z,w in zip((1+nodes)/2,weights/2):
            a=right-(right-left)*z*z
            b=brentq(lambda s:st.freq(a,s)-freq,.46*R**2,R**2)
            E,l=st.pair(a,b)
            # Integrate squared radius, radial moment, and a Fourier probe.
            def ode(t,Z):
                s,d,I=Z
                return 2*d,2*E-st.dB(s),freq*np.cos(t*freq)
            sol=solve_ivp(ode,[0,2.4],[a,0.,0.],rtol=2.e-11,atol=3.e-14,
                          method='DOP853',dense_output=True)
            assert sol.success and sol.y[0,-1]>S
            for m in range(j,N):
                stop=brentq(lambda t:sol.sol(t)[0]-knots[m+1],0.,2.4)
                rhs[m]+=source[j]*2*(right-left)*z*w*sol.sol(stop)[2]
    recover=np.linalg.solve(data,rhs)
    bad=np.linalg.solve(wrong,rhs)
    print('k %.2f edge ratio %.5g cond %.5g diagonal %.4g residual %.2g no cosine %.4g'%(
          k,freq/min(mins),np.linalg.cond(data),min(np.diag(data)),
          max(abs(recover-source)),max(abs(bad-source))))
    assert np.linalg.cond(data)<200 and max(abs(recover-source))<1.e-5
    assert max(abs(bad-source))>.001
for k in [1.09,1.5,2.]:trial(k)
print('PASS nested first-harmonic observations, missing angular weight changes the recovered profile')

"""Forced torus test using actual ODEs in the rotating frame.
Interior detuning p, transverse frequency b/delta, measured energy impulse.
The off-axis character is kept in the full dynamics until comparison.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import erf
from numpy.polynomial.legendre import leggauss

def angle_system(speed, amplitude):
    n=len(speed)
    phase=np.full(n,1.41)
    initial=np.array([phase,.7+0*speed,.32+0*speed,speed]).ravel()
    def rhs(s,y):
        q,z,p,v=y.reshape(4,n)
        e=np.exp(-s*s)
        off=amplitude*e*np.sin(q+z-.2*s)
        return np.array([p,v,-1.1*e*np.sin(q-.45*s)+off,off]).ravel()
    sol=solve_ivp(rhs,(-4.,4.),initial,method='DOP853',atol=1e-11,rtol=2e-10)
    assert sol.success
    return sol.y[:,-1].reshape(4,n)[2]-.32

def torus():
    ref=angle_system(np.array([0.]),0.)[0]
    control=angle_system(np.array([0.]),1.25)[0]
    speeds=np.array([6.,12.,24.,48.,96.])
    shifts=angle_system(speeds,1.25)
    err=abs(shifts-ref)
    print('parallel impulse %+.7f locked %+.7f'%(ref,control))
    for v,e in zip(speeds,err):
        print('  transverse detuning %3d  error %.5e'%(v,e))
    assert abs(ref)>.1 and abs(control-ref)>.05
    assert err[-1]<.001 and err[0]>15*err[-1]

def jacobi():
    # Accumulate the force derivative and Riccati integral as independent states.
    # This pulse fails to transmit and the endpoint term must be retained.
    def rhs(s,y):
        q,p,J,H,_,_=y
        a=.55*np.exp(-s**2)
        g=a*np.cos(q)
        return p,a*np.sin(q),H,g*J,g,(H/J)**2
    sol=solve_ivp(rhs,(-6,6),[-1.,.24,1.,0.,0.,0.],method='DOP853',
                  max_step=.047,atol=4e-13,rtol=4e-13)
    q,p,J,H,d,r=sol.y[:,-1]
    print('Jacobi end term %.8f integral %.8f square %.8f'%(H/J,d,r))
    assert sol.success and min(sol.y[2])>.9 and abs(p-.24)>.12
    assert abs(H/J+r-d)<1.e-10 and abs(r-d)>.03

def wedge():
    # Gaussian with quadratic chirp, evaluated by its exact transform.
    # Frequency width in scaled time grows as delta^(-1/2).
    q,w=leggauss(112)
    out=[]
    for m in (12,16,20,24,32,40,48):
        delta=2.**(-m)
        width=delta**-.5
        beta=.75
        # Substitute u=delta*width*t^4, retain u>4 delta.
        a,b=(4/width)**.25,5.**.25
        t=.5*((b-a)*q+b+a)
        u=delta*width*t**4
        weight=2*(b-a)*width*t**3*w
        def power(eta):
            return np.exp(-(eta/width)**2)/width
        # Independent character has temporal frequency b/delta.
        limit=u**beta/(delta*width)
        inside=np.sqrt(np.pi)*erf(limit)/(2*limit*width)
        if m<=24:
            quad=power(u[:,None]**beta*q[None,:]/delta)@(.5*w)
            assert abs(weight@(quad-inside))<2.e-7
        row=weight@power(u/delta),weight@inside,power(0)
        print('2^-%d  parallel %.6f transverse %.6f single %.7f'%((m,)+row))
        out.append(row)
    assert out[-1][0]>.85 and out[-1][1]<.22 and out[-1][2]<.001
    assert out[0][1]>2*out[-1][1] and out[0][2]>40*out[-1][2]
    slope=np.log2(out[-2][1]/out[-1][1])/8.
    print('tail slope %.5f expected .125'%slope)
    assert abs(slope-.125)<.012
    # With the transverse width replaced by u the transverse mass persists.
    control=weight@(power(u[:,None]*q[None,:]/delta)@(.5*w))
    assert control>.8
    print('linear-width control %.6f'%control)
torus()
jacobi()
wedge()
print('PASS full torus response, nontransmitting Jacobi term and spreading chirp')

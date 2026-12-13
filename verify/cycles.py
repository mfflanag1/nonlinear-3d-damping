"""Integrate torus cycle periods in Cartesian phase space. Test the
action lattice when the inclination depends on the magnitude of L.
A rotation depending on j needs a compensating in-plane motion."""
import numpy as np
from scipy.optimize import brentq
from actions import Star,circular,orbit
def rotate(x,b,a):
    return np.cos(a)*x+np.sin(a)*np.cross(b,x)+(1.-np.cos(a))*(b@x)*b
def level(s,E,j,J,t,cycle,extra):
    r,jc=circular(s,E)
    f=lambda u:2*u*u*(E-s.U(u))-j*j
    a=brentq(f,0.,r,xtol=1.e-15)
    b=brentq(f,r,1.,xtol=1.e-15)
    p=t if cycle==0 else .88
    q=t if cycle==1 else .41
    w=t if cycle==2 else .57
    R=a+(b-a)*np.sin(p/2)**2
    vr=np.sign(np.sin(p))*np.sqrt(np.maximum(f(R),0.))/R
    h=np.sqrt(1-(J/j)**2)
    n=np.array([h*np.cos(w),h*np.sin(w),J/j])
    e=np.array([-np.sin(w),np.cos(w),0.])
    i=np.cos(q)*e+np.sin(q)*np.cross(n,e)
    # Patch lifted by the Hamiltonian beta(j)*L_1 with beta=0.6*j/jc.
    beta=.6*j/jc
    if extra:
        i=rotate(i,n,.6*j*n[0]/jc)
    X=R*i
    V=vr*i+j/R*np.cross(n,i)
    axis=np.array([1.,0.,0.])
    return np.r_[rotate(X,axis,beta),rotate(V,axis,beta)]
def cycles(k):
    s=Star(k)
    E=-1.-.66*(-1.-s.U(0.))
    jc=circular(s,E)[1]
    j=.45*jc
    J=-.22*j
    I,T,D=orbit(s,E,j)
    n=384
    p=np.pi*2*(np.arange(n)+.5)/n
    # At fixed j the lifted periods also agree for the bare rotation.
    # The failure of that rotation alone is in the transverse form.
    pred=[I,j,J]
    for d in range(3):
        Y=np.array([level(s,E,j,J,t,d,True) for t in p])
        dx=np.fft.ifft(np.fft.fft(Y[:,:3],axis=0)*(1j*np.fft.fftfreq(n)*n)[:,None],axis=0).real
        val=np.mean(np.sum(dx*Y[:,3:],axis=1))
        print("cycle %d measured %.10f prediction %.10f"%(d,val,pred[d]))
        assert abs(val/pred[d]-1)<2.e-7
    # Differentiate at fixed j,J when varying w and at fixed J,w
    # when varying j. The pullback of the form on those directions is zero.
    for extra in (False,True):
        u=.62
        h=2.e-5
        F=lambda a,t:level(s,E,a,J,t,2,extra)
        v=(F(j+h*j,u)-F(j-h*j,u))/(2*h*j)
        w=(F(j,u+h)-F(j,u-h))/(2*h)
        form=v[:3]@w[3:]-w[:3]@v[3:]
        print("lift %d transverse form %.5g"%(extra,form))
        assert (extra and abs(form)<2e-6) or (not extra and abs(form)>.04)
cycles(1.5)
print("PASS radial, plane and normal cycle periods. A bare action-dependent rotation is not symplectic.")

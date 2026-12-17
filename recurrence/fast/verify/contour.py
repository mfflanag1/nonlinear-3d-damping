"""Check the adjoint estimate on a two-channel dispersion relation.
Integrate along two horizontal segments and both arcs, independently.
Paired poles on the real axis make the heights small enough to matter."""
import numpy as np
from scipy.integrate import quad_vec

def response(z):
    # Frequencies +/-1 and 0. An active stationary channel is inside the hole.
    return 1-.235/(1-z)-.235/(1+z)-.003/z

def main():
    r,R=.08,8.
    poles=np.roots([1,-.003,-.53,.003])
    assert max(abs(poles.imag))<1e-11 and sum(abs(poles)<r)==1
    tests=[]
    for y in [.02,.002,.0002,.00002]:
        a,b=np.sqrt(r*r-y*y),np.sqrt(R*R-y*y)
        def operators(x):
            z=x+1j*y
            U=1/response(np.conj(z))
            m=1/response(z)
            kernel=(.235/abs(1-z)**2+.235/abs(1+z)**2+.25/abs(z)**2)
            # Compute the left sign directly on the adjoint solution.
            sign=-(np.conj(U)*response(z)*U/z).imag
            corrected=(m/z).imag+2*y*m.real/abs(z)**2
            return np.array([m/z,y*(abs(U-1)**2+kernel*abs(U)**2),
                             abs(sign-corrected),abs(sign-(m/z).imag)])
        def segment(l,u):
            points=[p+h*y for p in poles for h in [-25,-3,0,3,25] if l<p+h*y<u]
            return quad_vec(operators,l,u,points=points,epsabs=2e-10,epsrel=1e-10)[0]
        def arc(s):
            t=np.arcsin(y/s)
            return quad_vec(lambda a:1j/response(s*np.exp(1j*a)),t,np.pi-t,
                            epsabs=2e-12)[0]
        horiz,mass,err,drop=segment(-b,-a)+segment(a,b)
        outer,inner=arc(R),arc(r)
        true=abs(horiz+outer-inner)
        wrong=abs(horiz+outer+inner)
        assert true<2e-8 and wrong>1. and err.real<1e-8 and drop.real>y
        tests.append(mass.real)
        print("height %.5f weighted cost %.6f closure %.2g reversed arc %.3f omitted term %.5g"%
              (y,mass.real,true,wrong,drop.real))
    assert .5<min(tests) and max(tests)<10 and max(tests)/min(tests)<1.2
    print("PASS dual mass at real poles, contour orientation and conjugation correction")
if __name__=="__main__":
    main()

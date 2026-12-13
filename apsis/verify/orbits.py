"""Compare the predicted derivatives with Binet variations in both directions.
Also test the intermediate-radius inequalities, including forbidden pairs."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chords'/'verify'))
from resonance import Deep,variational,require
import numpy as np
from scipy.special import roots_legendre

nodes,weights=roots_legendre(80)
def derivative(g,a,b): # move squared b with a fixed
    r0=np.sqrt(a)
    te=np.sqrt(a/b)
    M0=g.ym(r0)[1]
    def G(t):return g.ym(r0/t)[1]
    def B(t):return weights@G(t+(1-t)*(1+nodes)/2)/(1+t)
    Be=B(te)
    ze=1-M0/Be
    dep=M0*(G(te)-te*Be)*te/(Be*Be*(1-te**2))
    # Evaluate the integral of J' using t as the quadrature variable.
    angle=(1+nodes)*np.pi/4
    total=[]
    for v in angle:
        t=1+(te-1)*np.sin(v)**2
        r=r0/t
        Y,m=g.ym(r)
        p=g.g*r**3*Y**g.n/m
        A=B(t)
        Z=1-M0/A
        J=A*np.sqrt((1-t*t)*(A-M0)/M0)/abs(m-t*A)
        z=t*t
        H=A/(t*m)
        K=M0/(t**3*m)
        D=-(1-z)*p-z*H-z+2/H+(1-z*H)**2/(H-z*K)
        if abs(t-1)<.25 and p<.05:
            # Expand exactly about constant mass. Integrate g' to compute
            # the two tiny differences instead of subtracting O(1) numbers.
            y=(1+nodes)/2
            u=t+(1-t)*y
            Yv=g.ym(r0/u)[0]
            dmass=-(1-t)*g.g*(r0/u)**3*np.maximum(0.,Yv)**g.n/u/m
            H0=2/(t*(1+t))
            dh=H0*(weights@((1-y)*dmass))/2
            dk=(weights@dmass)/(2*t**3)
            D=(-(1-z)*p+z*z*dk-(2*z+2/H0**2+2*z*t)*dh
               +2*dh*dh/(H*H0**2)+((z+t)*dh-t*z*dk)**2/(H-z*K))
        # Avoid evaluating a difference of nearly equal values at the diagonal.
        if abs(1-t)<1.e-4:
            total.append(0.)
            continue
        require(D>0,('intermediate',g.k,t,D))
        dv=abs((te-1)*np.sin(2*v))
        total.append(J*D*m/(t*(1-z)*(m-t*A))*(Z/ze)*dv/np.sqrt(Z*(ze-Z)))
    return dep*(weights@total)*np.pi/4

def run():
    worst=0.
    count=0
    for k in [1.001,1.25,1.5,2.,2.5,3.,3.25,3.49]:
        g=Deep(k)
        ratio=(g.n/5)*(g.M*np.sqrt(g.g/3))**(2/3)
        require(ratio>.5,('mass',ratio))
        err=[]
        slopes=[]
        for E in [0.,.16,.5]:
            rc,jc=g.jc(E)
            for frac in [.35,.7,.9]:
                a,b=g.roots(E,frac*jc)
                for u,v in [(a,b),(b,a)]:
                    angle,D=variational(g,u,v)
                    calc=derivative(g,u,v)
                    require(min(D,calc)>0,(g.k,E,frac,D,calc))
                    err.append(abs(calc/D-1))
                    slopes.append(D)
                    count+=1
        worst=max(max(err),worst)
        print('k',k,'mass ratio',ratio,'min slope',min(slopes),'max rel error',max(err))
    print('derivatives',count,'worst relative difference',worst)
    require(worst<.003,'integral accuracy')
    print('PASS stellar orbit slopes against independent variational equations')
if __name__=='__main__':run()

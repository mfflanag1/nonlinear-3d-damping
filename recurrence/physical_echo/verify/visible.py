"""Force projection from free phase integration vs the projected current. Interior rectangles only."""
import numpy as np
from orb import Model,torus
from numpy.polynomial.legendre import leggauss

def visibility(k):
    m=7
    model=Model(k,.008)
    lam=2*np.pi*m/model.period(.00016,1.21,True)[0]
    total=np.zeros(3)
    active=0
    z,weights=leggauss(5)
    for u,du in zip(z,weights):
        for v,dv in zip(z,weights):
            a=.00016+.00014*u
            c=1.21+.025*v
            E,om,oe,theta,r,A,V=torus(model,a,c,4096)
            chi=max(0.,1-((m*om-lam)/.035)**2)**3
            if not chi:
                continue
            active+=1
            assert abs(m*om-lam)<.035 and .07<om and max(np.minimum(theta[A!=0],2*np.pi-theta[A!=0]))<np.pi/(2*m)
            P=k*(model.e0-E)**(k-1)
            am=2*np.mean(A*np.sin(m*theta))
            b2=2*np.mean(A*np.sin(2*m*theta))
            assert am>0 and b2>0
            # Transport q and g independently at a small positive time.
            phi=theta-.033*om
            g=-m*P*oe*chi**2*am**2*np.sin(2*m*phi)
            q=-oe/(2*om)*chi**2*am**2*np.cos(2*m*phi)
            wrong=-m*P*oe*chi**2*am**2*np.sin(m*phi)
            J=(2*E-model.P(a))*(model.P(c)-2*E)/(2*(c-a))
            assert J>0
            wt=du*dv*.00014*.025*J*4*np.pi**2*2*np.pi/om
            total+=wt*np.array([np.mean(V*g),P*np.mean(A*q),np.mean(V*wrong)])
    field,current,bad=total
    err=abs(field-current)/field
    assert active>=10 and min(field,current)>0 and err<8.e-6 and abs(bad/field-1)>.1
    print(f"k={k:.1f} active={active} rectangle field={field:.7e} current={current:.7e} rel.diff={err:.1e} undoubled/field={bad/field:.3f}")
for k in (1.5,2.6,3.,3.3):
    visibility(k)
print("PASS positive integrated field on regular subregions, current normalization and undoubled control")

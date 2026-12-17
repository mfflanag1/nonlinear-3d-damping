"""Orbit reconstruction from outgoing and incoming motion in a Lane--Emden field."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import betainc, beta
from osc import Model

def torus(model,a,c,samples=4096,rb=.072):
    E,_=model.Eder(a,c)
    T,grad=model.period(a,c,True)
    om=2*np.pi/T
    oe=-(om/T)*(grad@np.array([2*a/(model.P(a)-2*E),2*c/(model.P(c)-2*E)]))
    t=np.arange(samples)*T/samples
    orbit=solve_ivp(lambda s,z:[2*z[1],2*E-model.P(z[0])],[0,T],[a,0.],
            method="DOP853",rtol=9.e-13,atol=2.e-14,t_eval=t)
    assert orbit.success and E<model.e0 and oe<0
    r=np.sqrt(np.maximum(orbit.y[0],0.))
    w=np.divide(orbit.y[1],r,out=np.zeros_like(r),where=r>1.e-11)
    # C^5 annular profile and an independent expression for its primitive
    width=rb*.65
    y=np.clip((r-.35*rb)/width,0.,1.)
    b=(4*y*(1-y))**6
    V=-width*4096*beta(7.,7.)*betainc(7.,7.,1-y)
    return E,om,oe,om*t,r,w*b,V

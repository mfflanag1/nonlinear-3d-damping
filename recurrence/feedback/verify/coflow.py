"""Differentiate the composite map on a non-autonomous orbit model by complex step.
It has nonzero mean slow transport, radial oscillations, and a varying energy potential.
"""
import numpy as np
g=np.random.default_rng(704)
E,J,L,theta,s=g.uniform(size=(5,1200))
E=-.31+.035*E
J=.8+.4*J
L=L*np.pi
theta=theta*2*np.pi
s=1.8*s
def assess(b,k):
    alpha=k+3
    T=b**(-alpha)
    delta=b**max((alpha-1)/5,(alpha-2)/4)
    d=max(delta**2,b*delta)
    rate=.4*delta/T
    lam=b*rate
    def Omega(E,J):
        return (-2*E)**1.5+J/T
    def mapz(E,J,L,th,s,key):
        freq=Omega(E,J)
        W=np.cos(s+th)
        E1=E+lam*W
        # Primitive correction prior to the inverse flow of dJ/ds=zeta*(1+E)*J,
        # dL/ds=zeta*E*J for zeta=rate*T.
        shift=rate/freq if key!='mean' else 0.
        Js=J-shift*J*np.sin(th+s)
        Ls=L+shift*np.sin(L)*np.cos(2*th)*.5
        if key=='osc':
            return np.array([E1,Js,Ls])
        Jp=Js*np.exp(-(1+E)*rate*T*s)
        Lp=Ls-E*(Js-Jp)/(1+E)
        return np.array([E1,Jp,Lp])
    freq=Omega(E,J)
    edot=lam*(freq*np.sin(s+theta)+d*np.cos(L))
    jdot=rate*((1+E)*J+J*np.cos(theta+s)+d*np.sin(L))
    ldot=rate*(E*J+np.sin(L)*np.sin(2*theta)+d*np.sin(theta))
    thdot=freq+rate*np.cos(L)
    h=1.e-24j
    args=(E+h*edot,J+h*jdot,L+h*ldot,theta+h*thdot,s+h/T)
    bound=lambda key:np.max(abs(mapz(*args,key).imag/h.imag/rate),axis=1)
    energy,X,Y=bound('live')
    miss=min(np.max(bound(i)[1:]) for i in ('osc','mean'))
    print('k %.2f b %.5f E/(bd) %.5f Y/b %.5f missing min %.5f'%(k,b,energy/b/d,max(X,Y)/b,miss))
    assert energy<1.1*b*d and max(X,Y)<2*b and miss>.6
    assert np.max(abs(edot))/lam>.2 and np.max(abs(thdot-(-2*E)**1.5))*T<2
for k in (1.01,2.,3.,3.49):
    for b in (.06,.02,.007):
        assess(b,k)
print('PASS differentiated full map, omitting either change leaves order-one drift')

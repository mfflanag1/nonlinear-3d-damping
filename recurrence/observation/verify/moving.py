"""A continuous, resonantly driven stellar family. Advance the radial ODE
directly. Recover angles in a separately tabulated chart. Compare localization
at scale 1/T to a displaced-frequency control and to a free-flight control.
"""
import numpy as np
from scipy.integrate import solve_ivp
from chart import chart


def test(k):
    M,E,ell,oe,om,oval,inverse,_,_=chart(k)
    energies=np.linspace(E-.026,E+.026,47)
    phases=(np.arange(47)*np.sqrt(7.))%(2*np.pi)
    r,w=oval(energies,phases)
    x=om(energies)
    for T in (90.,360.):
        # The force has bounded T times space-time L2 on a fixed annulus.
        strength=1.2/T**1.5
        def rhs(t,z):
            y,v=z.reshape(2,-1)
            external=strength*np.cos(om(E)*t)*np.exp(-((y-.76)/.21)**2)
            force=ell/y**3+(M.B(y*y)/(y*y)-M.P(y*y))/y+external
            return np.r_[v,force]
        u=np.arange(1024)/1024.
        sol=solve_ivp(rhs,[0,T],np.r_[r,w],method="DOP853",rtol=3.e-10,
                      atol=2.e-12,t_eval=T*u)
        assert sol.success
        y,v=np.split(sol.y,2)
        e,theta=inverse(y,v)
        j=2
        phase=np.exp(1j*j*(theta-T*x[:,None]*u[None,:]))
        # Independent chain rule estimate in scaled time using perturbed
        # velocity to obtain the angular derivative on the same tori.
        h=.000001
        diff=inverse(y,v+h)[1]-inverse(y,v-h)[1]
        derivative=np.angle(np.exp(1j*diff))/(2*h)
        direct=strength*np.cos(om(E)*T*u)*np.exp(-((y-.76)/.21)**2)*derivative
        predicted=j*T*(om(e)-x[:,None]+direct)
        exact=np.angle(phase[:,1:]*phase[:,:-1].conj())*len(u)
        rel=lambda q: np.linalg.norm((q[:,1:]+q[:,:-1])/2-exact)/np.linalg.norm(exact)
        # Tail of a fixed scaled window and wrong initial frequency.
        def tail(signal):
            spec=abs(np.fft.fft(np.sin(np.pi*u)**6*signal,axis=1))**2
            mask=abs(np.fft.fftfreq(len(u))*len(u))>=5
            return np.sqrt(spec[:,mask].sum()/spec.sum())
        right=tail(phase)
        wrong=tail(phase*np.exp(1j*T*.45*u))
        miss=rel(j*T*direct)
        print(f"k={k:.5f} T={T:.0f} chain err={rel(predicted):.3g} "
              f"omit drift={miss:.3f} tail={right:.4g} shifted={wrong:.3f}")
        assert rel(predicted)<.055 and miss>.65 and right<.07 and wrong>.8


for k in (np.sqrt(1.9),np.sqrt(5.3)):
    test(k)
print("PASS driven Lane-Emden orbits, frequency localization, drift and displaced frequency controls")

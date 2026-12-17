"""Integrate an actual stellar orbit with a nonradial potential.
Test the slow projected streaming source without differentiating its average.
"""
import numpy as np
from scipy.integrate import solve_ivp
from orbits import Star
for k in (1.23,2.,2.74):
    star=Star(k)
    for E in (.45,1+.65*(star.esc-1)):
        j=.023*E
        H,B,a,b=star.periods(E,j,112)
        om=j*B/H
        def rhs(t,z):
            x,y,u,w=z[:4]
            s=x*x+y*y
            r=np.sqrt(s)
            acc=-star.W(r,1)/r
            h=x+1j*y
            g=u+1j*w
            factor=np.exp(-.31*s-2j*om*t)
            value=h*h*factor
            work=2*h*g*factor-.62*(x*u+y*w)*value
            return (u,w,x*acc,y*acc,value.real,value.imag,work.real,work.imag)
        sol=solve_ivp(rhs,(0.,2*H),[np.sqrt(a),0.,0.,j/np.sqrt(a),0.,0.,0.,0.],
                      method='DOP853',rtol=6e-14,atol=2e-15)
        assert sol.success
        p,q,r,s=sol.y[-4:,-1]
        pot=p+1j*q
        work=r+1j*s
        err=abs(work/(2j*om*pot)-1)
        ctrl=abs(work/(2j*(om+np.pi/H)*pot)-1)
        print(f'k={k:.2f} E={E:.5f} H={H:.3f} projected work error {err:.2e} full advance error {ctrl:.4f}')
        assert err<3e-6 and ctrl>.8 and abs(pot)>1e-3
print('PASS work projected onto corrected circle versus full angular advance')

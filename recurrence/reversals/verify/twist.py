"""Particle normal form. Integrate the original angular ODE without
averaging. Include an unknown-even-type second-order contribution.
"""
import numpy as np
from scipy.integrate import solve_ivp

rates = np.array([.89, -.37])
c = np.array([.85,.28])
T = np.pi/(2*(rates[0]-rates[1]))
alpha = T*rates[0]
theta = np.linspace(0,2*np.pi,96,endpoint=False)
Phi, Z = map(np.ravel,np.meshgrid(theta, [-.25, 0, .25]))
B = np.sum(c*c/rates)
expected = 6*T*.25**2*B


def actual(eta):
    # Transform the input and output only. Use the original Hamiltonian inside.
    phi = Phi.copy()
    for _ in range(14):
        phi = Phi+eta*Z*np.sin(2*phi)*np.sum(c/rates)
    z = Z+eta*(1-Z**2)*np.cos(2*phi)*np.sum(c/rates)
    def rhs(t,p):
        x,y = p.reshape(2,-1)
        args = 2*(x[:,None]-t*rates)
        g = 1-y*y
        h = .17*np.sin(.8*t)
        # H2 = .31 z^2 + h (1-z^2)^2 sin(4 phi + t).
        return np.r_[eta*(-2*y)*(np.cos(args)@c)
                     +eta**2*(.62*y-4*h*y*g*np.sin(4*x+t)),
                     2*eta*g*(np.sin(args)@c)
                     -eta**2*(4*h*g*g*np.cos(4*x+t))]
    ode = solve_ivp(rhs,(0,2*T),np.r_[phi,z],method='DOP853',
                    atol=5.e-15,rtol=1.e-13,max_step=.08)
    assert ode.success
    x,y = ode.y[:,-1].reshape(2,-1)
    x = x-2*alpha
    znew = y.copy()
    for _ in range(14):
        znew = y-eta*(1-znew**2)*np.cos(2*x)*np.sum(c/rates)
    newangle = x-eta*znew*np.sin(2*x)*np.sum(c/rates)
    displacement = (newangle-Phi+2*alpha)/eta**2
    av = displacement.reshape(3,-1).mean(axis=1)
    return .5*(av[0]+av[2])-av[1]


if __name__=="__main__":
    print("symmetric second-order increment")
    errors=[]
    for eta in [.03,.015,.0075,.00375]:
        measured=actual(eta)
        print(f"eta {eta:.5f} measured {measured:.8f} predicted {expected:.8f}")
        errors.append(abs(measured-expected))
    bad=6*T*.25**2*np.sum(c*c/abs(rates))
    print(f"wrong unsigned frequencies {bad:.8f}")
    assert errors[-1] < .001 and errors[-1]<errors[0]/10
    assert abs(measured-bad)>.12 and abs(measured-2*expected)>.2
    print("PASS particle-flow test, even term cancels, wrong sign and factor fail")

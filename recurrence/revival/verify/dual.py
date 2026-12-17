"""Independent primal/dual comparison in one resonant cell.
On [-1/2,1/2] normalize the integral of a to one, with |a'|<=K.
Minimize the mean squared phase-return error, using the exact
N-time translation multipliers, not the minimum-distance weight.
"""
import numpy as np
from scipy.integrate import quad


def check(N,A):
    K=A*A
    def W(x):
        return np.mean((2*np.sin(np.pi*x*np.arange(1,N+1)))**2)
    def tent(x):
        return max(0.,A-K*abs(x))
    assert abs(2*quad(tent,0.,1/A)[0]-1.)<1.e-10
    cost_sq=2*quad(lambda u:W(u/A)*tent(u/A)**2,0.,1.)[0]/A
    # Add derivative of a flux to the constant linear functional.
    # Odd flux on the cell with slopes -1 on [0,r] and 1 on [r,2r].
    # |integral a flux'| <= K integral |flux| = 2 K r^2.
    r=.27/A
    denom=2*(4*quad(lambda x:1./W(x),r,2*r)[0]
             +quad(lambda x:1./W(x),2*r,.5,points=[.01,.05,.2])[0])
    lower=(1.-2*K*r*r)/np.sqrt(denom)
    upper=np.sqrt(cost_sq)
    assert 0.<lower<upper
    # Omitting the derivative constraint allows concentration at a point.
    narrow=2000*A
    control=np.sqrt(2*narrow*quad(lambda u:W(u/narrow)*(1.-u)**2,0.,1.)[0])
    unit=N/np.sqrt(A)
    print(f"N {N:2d}, A {A:5d}, scaled bracket [{lower/unit:.5f}, {upper/unit:.5f}], "
          f"dropped slope {control/unit:.5f}")
    assert lower/unit>.3 and upper/unit<2. and control<lower*.12


if __name__=="__main__":
    for N in [1,3,12]:
        for A in [400,1600,6400]:
            check(N,A)
    print("PASS one-cell primal/dual test of the quarter power and lost derivative control")

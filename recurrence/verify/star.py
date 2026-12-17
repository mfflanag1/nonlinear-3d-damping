"""Lane-Emden in central units. Integrate only the interior used in these tests."""
import numpy as np
from scipy.integrate import solve_ivp

class Star:
    def __init__(self, k):
        n = k + 1.5
        def rhs(x,y):
            return [y[1], -2*y[1]/x - max(y[0],0)**n]
        d=1.e-5
        sol=solve_ivp(rhs,[d,4.],[1-d*d/6,-d/3+n*d**3/30],
                      method='DOP853',rtol=2.e-13,atol=3.e-15,dense_output=True)
        assert sol.success
        self.solve=sol.sol
    def U(self,r):
        assert np.max(r)<4 and np.min(r)>1.e-5
        return -self.solve(r)[0]
    def acc(self,x):
        r=np.linalg.norm(x)
        assert 1.e-5<r<4
        return self.solve(r)[1]*x/r

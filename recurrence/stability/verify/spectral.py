"""Angular Green kernels on Lane-Emden stars. Only l=1,2 tested; no estimate of the full norm."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'casimirs'/'verify'))
from primary import Primary,np,roots_legendre,CubicSpline
from scipy.linalg import eigh
for k in (1.08,1.5,2.5,3.15):
    s=Primary(k,nr=2020)
    V=CubicSpline(s.r,s.V)
    errors=[]
    for N in (130,390):
        x,w=roots_legendre(N)
        r=(1+x)*s.R/2
        weight=w*s.R/2*s.n*np.maximum(1-V(r),0)**(s.n-1)*r*r
        small=np.minimum(r[:,None],r)
        large=np.maximum(r[:,None],r)
        def spec(l):
            G=small**l/large**(l+1)/(2*l+1)
            G=G*np.sqrt(weight*weight[:,None])
            return eigh(G,subset_by_index=[N-2,N-1])
        ev1,vec1=spec(1)
        ev2,_=spec(2)
        tr=np.sqrt(weight)*V(r,1)
        concord=abs(tr@vec1[:,-1])/np.linalg.norm(tr)
        errors.append(abs(ev1[-1]-1))
    # Raw l=1 includes translations. Omitting the angular Green denominator
    # in the l=2 test leads to a wrong sign of the transverse Hessian.
    print('k %.2f   unit defect %.2e  translation %.8f  l1 second %.5f  l2 %.5f  wrong %.4f'%
          (k,errors[-1],concord,ev1[-2],ev2[-1],5*ev2[-1]))
    assert errors[-1]<.002 and errors[-1]<errors[0]/5 and concord>.99998
    assert 0<ev1[-2]<.8 and .2<ev2[-1]<.8 and 5*ev2[-1]>1
print('PASS dipole translation, positive transverse margin and wrong angular factor control')

"""Differentiate fully re-solved radial primaries in three independent low-level directions."""
from primary import Primary, np
for k in (1.15,1.5,2.,2.8):
    S=Primary(k,nr=760,nv=156,ns=430)
    V0,X0=S.solve(np.zeros(3))
    A=S.control_matrix()
    B=[]
    h=1.e-5
    for b in np.eye(3):
        Vm,Xm=S.solve(-h*b)
        Vp,Xp=S.solve(h*b)
        B.append((Xp-Xm)/(2*h))
    B=np.array(B).T
    p=1+1/k
    numerical=np.max(np.abs((B-A)/A))
    # Wrong rank test uses the distinguished power in place of the square.
    def sv(A):
        C=A/np.linalg.norm(A,axis=1)[:,None]
        return np.linalg.svd(C,compute_uv=False)[-1]
    reg=sv(B[:3])
    sing=sv(B[[0,1,3]])
    masserr=abs(X0[0]/S.M-1)
    rv=abs(X0[1]/(-1.5*S.M**2/S.R/(5-S.n))-1)
    energy_relation=max(abs((B[3]*S.amp**(-1/k)/p+B[1]-S.e*B[0])/B[1]))
    print('k %.2f mass %.2e  virial %.2e  response %.2e  rank %.2e vs %.2e  critical relation %.2e'%
          (k,masserr,rv,numerical,reg,sing,energy_relation))
    assert max(masserr,rv)<3.e-5
    assert numerical<.005 and reg>1.e-4 and sing<.001*reg and energy_relation<3.e-5
print('PASS three active perturbations, Newton energy variation and singular power replacement')

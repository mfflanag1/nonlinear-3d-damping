"""Non-axisymmetric imposed t^-2.4 tide. Check finite invariant pullbacks and
the derivative of an inverse label along a rotated orbit by finite differences."""
from flow import Star, J, np
star=Star(1.4)
z=np.array([1.6,.1,.06,-.04,.28,.12])
w=np.array([0.,0.,1.,0.,0.,0.])
times=[8.,16.,32.,64.,128.]
y=star.orbit(z,times,w,kick=.018)
vals=[]; wrong=[]
for t,row in zip(times,y):
    H=row[6:42].reshape(6,6)
    val,D=star.invariants(row[:6])
    vals.append(np.r_[val,(D@H).ravel()])
    # X_{L_3} at physical endpoint, independently rotating that endpoint
    h=2.e-5
    tangent=np.cross([0.,0.,1.],row[:6].reshape(2,3)).ravel()
    true=J@(D[3]@H)
    def back(a):
        zz=row[:6].copy()
        c,s=np.cos(a),np.sin(a)
        zz.reshape(2,3)[:,:2]=zz.reshape(2,3)[:,:2]@np.array([[c,s],[-s,c]])
        # time-reversed tidal integration from t to 0
        from scipy.integrate import solve_ivp
        from flow import A
        def rhs(u,b):
            x=b[:3]
            return np.r_[b[3:],-star.terms(np.linalg.norm(x))[0]*x-.018*(1+u)**(-2.4)*(A@x)]
        sol=solve_ivp(rhs,[t,0],zz,method="DOP853",atol=3.e-14,rtol=1.e-12)
        assert sol.success
        return sol.y[:,-1]
    fd=(back(h)-back(-h))/(2*h)
    err=np.linalg.norm(true-fd)
    wrong.append(np.linalg.norm(H@tangent-fd))
    print("T=%3d inverse rotation derivative error %.2e wrong direction %.2e"%(t,err,wrong[-1]))
    assert err<1.e-5
increments=np.linalg.norm(np.diff(vals,axis=0),axis=1)
print("invariant and differential past dyadic changes",*(("%.3e"%u) for u in increments))
assert max(wrong)>1 and increments[-1]<increments[0]
print("PASS finite labels, imposed tail has finite first moment and divergent second")

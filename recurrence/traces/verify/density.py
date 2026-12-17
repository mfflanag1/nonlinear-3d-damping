"""Turn-plane velocity quadrature, plus physical fixed-cutoff pairing."""
from stars import Star, np, brentq, roots_legendre
from scipy.special import beta

def trial(k):
    st=Star(k)
    def B(s):return -2*s*st.sol(np.sqrt(s).flatten())[0].reshape(s.shape)
    def D(s):
        y,d=st.sol(np.sqrt(s).flatten())
        return -2*y.reshape(s.shape)-np.sqrt(s)*d.reshape(s.shape)
    def pairing(a):
        return brentq(lambda x:B(np.array(x))-B(np.array(a)),st.rc**2,st.R**2)
    s=np.array(.86**2)
    x,w=roots_legendre(64); t=(x+1)/2; w=w/2
    # Integrate in squared turning radii, splitting off both inverse square roots.
    a=s*(1-t[:,None]**2)
    cut=np.array([pairing(a0) for a0 in a[:,0]])[:,None]
    b=s+(cut-s)*t[None,:]**2
    E=(B(b)-B(a))/(2*(b-a))
    Qa=(2*E-D(a))/(b-a)
    Qb=(D(b)-2*E)/(b-a)
    Q=((B(b)-B(s))/(b-s)-(B(s)-B(a))/(s-a))/(b-a)
    v=4*np.pi*np.sqrt(cut-s)*(b-a)*Qa*Qb*(-E)**k/np.sqrt(Q)
    got=w@v@w
    # Direct speeds, isotropic stellar energy law.
    exact=4*np.pi*np.sqrt(2)*beta(1.5,k+1)*st.sol(np.sqrt(s))[0]**st.n
    wrong=w@(v/(b-a))@w
    # Partner velocity db/dt for a shifted inner turn computed by root finding.
    h=.00001
    a0=float(s)
    b0=pairing(a0)
    num=(pairing(a0+h)-pairing(a0-h))/(2*h)
    ans=float(D(s)/D(np.array(b0)))
    frozen=(B(np.array(b0))-B(s+h))/(2*(b0-a0-h))
    print('k %.2f density error %.3g dropped span %.4g paired %.4g slope error %.3g single shift residual/h %.4g'%(
        k,abs(got/exact-1),abs(wrong/exact-1),ans,abs(num/ans-1),abs(frozen/h)))
    assert abs(got/exact-1)<2e-6 and abs(wrong/exact-1)>.05
    assert abs(num/ans-1)<1.e-6 and abs(frozen/h)>1.e-4 and ans<0
for k in (1.1,2.,3.3):trial(k)
print('PASS velocity density from two turns and vacuum pairing, losing the span or moving one end fails')

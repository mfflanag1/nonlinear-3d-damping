"""Check the Fourier energy cancellation, its failure for zero mode, and scale balance."""
import sympy as S

x,y,a,b,w,nu,B,delta=S.symbols("x y a b w nu B delta", real=True, nonzero=True)
# g=x+iy, h=a+ib and g_t=-i nu(g+w h)
xr,yr=nu*(y+w*b),-nu*(x+w*a)
rate=S.expand(x*xr+y*yr)
obs=B*(a*y-b*x)
assert S.simplify(obs+B*rate/(nu*w))==0
assert S.simplify(obs-B*rate/(nu*w))!=0
assert S.simplify(rate.subs(nu,0))==0 and obs.subs({x:1,y:0,b:1,B:1})!=0
print("PASS signed multiplier. Wrong sign and division at zero rejected.")
# powers of delta in the separate estimates
def powers(n,l,e):
    return [-n,l/2+n,e+2*n-l,1+3*n-3*e-l,1+n-l]
q=S.Rational
p=powers(-q(1,32),q(1,8),q(1,4))
print("cutoff, resonant strip, commutator, forcing, endpoint:",*p)
assert min(p)==q(1,32)
assert min(powers(-q(1,32),q(1,8),q(1,3)))<0
assert min(powers(-q(1,32),q(1,16),q(1,4)))==0
print("PASS balance. Too narrow smoothing and too broad resonant strip rejected.")
# Matrix surrogate for the normal derivative. B is skew and blockwise in frequency.
I=S.I
D=S.diag(2,2,-3)
K=S.Matrix([[0,1,0],[-1,0,0],[0,0,2*I]])
mult=-I*K*D.inv()
assert mult.H==mult and (mult*(-I*D))==-K
coupled=K+S.Matrix([[0,0,1],[0,0,0],[-1,0,0]])
bad=-I*coupled*D.inv()
assert bad.H!=bad
print("PASS skew derivative inside a frequency block. Cross-frequency multiplier rejected.")
for order in [1,3,25,100]:
    kappa=q(1,order)
    B=16*order
    eps=B+6
    eta=3
    assert min(-2+B*kappa/4,eps-2-B,eta-1,eps-1-B-eta)>=1
    assert eps>eta and eta-1-B-eta<0
print("PASS separated smoothing exponents. Isotropic commutator balance rejected.")

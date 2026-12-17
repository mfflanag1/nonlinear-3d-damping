"""At a shrinking edge, integrate actual stellar phase volumes in physical coordinates.
Compare energy released by the best low-level fill with the limiting coefficient.
"""
from primary import np, Primary, roots_legendre, CubicSpline, brentq, pi

for k in (1.05,1.5,2.,3.12):
    S=Primary(k,nr=1900)
    V=CubicSpline(S.r,S.V)
    x,w=roots_legendre(110)
    z=(1+x)/2
    def volume_derivative(t):
        end=brentq(lambda r:V(r)-t,0,S.r[-1])
        r=end*(1-z*z)
        return 16*pi*pi*end*(w@(z*r*r*np.sqrt(2*np.maximum(0,t-V(r)))))
    omega=volume_derivative(1)
    theory=k/(2*(k+1)**2*(k+2))
    ratios=[]
    for width in (.012,.0012,.00012,.000012):
        # u is binding energy / width; integrate from a moving edge with u=z^2.
        density=np.array([volume_derivative(1-width*t*t) for t in z])
        mass=w@(z**(2*k+1)*density)
        old=w@(z**(2*k+3)*density)
        def filled(low):
            u=low+(1-low)*z
            vals=np.array([volume_derivative(1-width*t) for t in u])
            return (1-low)*np.array([w@vals,w@(vals*u)])/2
        lower=brentq(lambda lo:filled(lo)[0]-mass,0.,1.,xtol=3.e-13)
        gain=(filled(lower)[1]-old)/omega
        ratios.append(gain/theory)
    # Collapse every remaining value onto the indispensable top edge: violates the height constraint.
    control=(mass-old)/omega/theory
    print('k %.2f  normalized energy release %.6f %.6f %.6f %.6f  unbounded control %.3f'%
          (k,*ratios,control))
    assert abs(ratios[-1]-1)<.002 and abs(ratios[-1]-1)<abs(ratios[0]-1)/300
    assert control>1.4
print('PASS energy at a shrinking observed level versus an inadmissible collapsed fill')

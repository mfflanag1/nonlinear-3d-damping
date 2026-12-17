"""One-cycle Fourier projections of a quadrupole on eccentric Lane--Emden orbits."""
from scipy.integrate import solve_ivp
from circle import Star, contact, energy, np

for k in (1.5,2.5,3.25):
    star=Star(k)
    c=contact(star)[0]
    E=energy(star,c)
    jc=star.circle(E)[1]
    print('index %.2f   radial orders -1, -2, -3' % k)
    cols=[]
    for a in (.04,.02,.01,.005):
        j=jc*(1-a*a)
        T,D=star.orbit(E,j)
        ro=star.turns(E,c,j*j)[1]
        def rhs(t,u):
            r,v,phi=u
            return v,j*j/r**3-star.profile(r)[1]/r**2,j/r**2
        u=np.arange(512)/512.
        sol=solve_ivp(rhs,(0,T),[ro,0,0],t_eval=T*u,atol=4e-15,rtol=1e-13,
                      method='DOP853',max_step=T/130.)
        assert sol.success
        r,v,phi=sol.y
        # Smooth degree-two test with a nontrivial radial factor.
        amp=(r/c)**2*np.exp(-.32*(r/c)**2)
        def spectrum(adv):
            return np.abs(np.fft.fft(amp*np.exp(2j*(phi-adv*u)))/len(u))[-1:-4:-1]
        w=spectrum(D)
        wrong=spectrum(0)[-1]
        cols.append([*w,wrong])
        print('  a %.4f   %.6e %.6e %.6e   no advance correction %.6e' % (a,*w,wrong))
    slopes=np.log2(np.array(cols[-2])/cols[-1])
    print('  powers %.5f %.5f %.5f   control %.5f' % tuple(slopes))
    assert np.max(abs(slopes[:3]-[1,2,3]))<.06
    assert abs(slopes[3]) < .2
print('PASS circular jet orders and failing raw-angle control')

"""Recover grazing angle by eccentricity vector and by the full orbital path.
Use the exterior mass deficit directly, avoiding subtraction from the total mass.
"""
from outside import Star,np,solve_ivp
from scipy.special import beta
def defect(star,E,d):
    n=star.n
    p=1-d
    c=star.c
    # y=(U(1)-U)/d and missing mass divided by c*d^(n+1).
    def edge(s,Y):
        r=1-d*s
        return (1-c*d**(n+1)*Y[1])/r**2, r*r*max(Y[0],0.)**n
    shell=solve_ivp(edge,(0.,1.),[0.,0.],rtol=2e-13,atol=1e-15,dense_output=True,method='DOP853')
    j2=2*p*p*(E+1+d*shell.y[0,-1])
    def cross(t,Y): return np.linalg.norm(Y[:2])-1
    cross.terminal=True
    def path(t,Y):
        x,v=Y[:2],Y[2:4]
        r=np.linalg.norm(x)
        u=max(0.,(1-r)/d)
        q=shell.sol(u)[1]
        m=1-c*d**(n+1)*q
        return np.r_[v,-x*m/r**3,q*np.sqrt(j2)*np.array([x[1],-x[0]])/r**3]
    y0=[p,0.,0.,np.sqrt(j2)/p,0.,0.]
    tr=solve_ivp(path,(0.,10.),y0,rtol=6.e-14,atol=1.e-16,events=cross,method='DOP853')
    assert len(tr.t_events[0])==1
    ax,ay=tr.y[-2:,-1]*c*d**(n+1)
    return -2*np.arctan2(ay,j2/p-1+ax)
for k in [1.06,1.5,2.,2.87,3.32]:
    star=Star(k)
    E=-.28
    e=1+2*E
    C=star.c/(star.n+1)/e*np.sqrt(2*(1+e)/e)*beta(.5,star.n+2)
    powers=[]
    for d in [.18,.004,.001,.00025]:
        a=defect(star,E,d)
        powers.append(a)
        if d==.18:
            H,advance=star.orbit(E,star.j(E,1-d),128)
            match=abs(2*np.pi-advance-a)
            assert match<2.e-8
    rate=np.log(powers[-2]/powers[-1])/np.log(4.)
    ratio=powers[-1]/(C*d**(k+3))
    print(f'k {k:.2f} angular mismatch {match:.2e} power {rate:.5f} expected {k+3:.2f} leading ratio {ratio:.6f} wrong power ratio {ratio*np.sqrt(d):.4f}')
    assert abs(rate-k-3)<.01 and abs(ratio-1)<.01 and ratio*np.sqrt(d)<.03
print('PASS full advance versus eccentricity vector, grazing exponent and leading factor')

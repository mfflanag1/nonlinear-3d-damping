"""Focus many radial harmonics on one event, with an off-focus reading.
The angle is computed using a variable-length flight quadrature.
"""
from stars import Star, np, roots_legendre
def trial(k,count):
    star=Star(k)
    nodes,weights=roots_legendre(count)
    # density in the turn chart, observing radius one
    a=.42+.23*nodes[:,None]
    b=1.38+.29*nodes[None,:]
    E,l=star.pair(a,b)
    assert np.max(E)<0.
    W=(1-nodes**2)**3*weights
    W=(W/W.sum())[:,None]*(W/W.sum())[None,:]
    t,w=roots_legendre(35)
    def flight(angle):
        total=0.
        for x,q in zip((t+1)/2,w/2):
            s=a+(b-a)*np.sin(.5*angle*x)**2
            D=2*E*s-star.B(s)-l
            total+=q*angle*np.sqrt((s-a)*(b-s)/D)
        return total
    # Orbit from the lower turn to the sensor and upper turn.
    period=flight(np.pi)
    freq=2*np.pi/period
    angle=freq*flight(2*np.arcsin(np.sqrt((1.-a)/(b-a))))/2
    assert np.min(angle)>.1 and np.max(angle)<3.
    target=(W*freq).sum()/2
    rows=[]
    for N in (4,8,16,32,64):
        flux=off=unfocused=cost=0.
        for n in range(N,2*N):
            c=np.sin(n*angle)
            flux+=(W*freq*c**2).sum()/N
            off+=(W*freq*c**2*np.cos(n*freq*14.)).sum()/N
            unfocused+=(W*freq*c).sum()/N
            cost+=(W*c**2).sum()/N**2
        rows.append([flux/target,off/target,unfocused/target,cost])
    errors=np.abs(np.array(rows[-1])[:3]-[1,0,0])
    slope=np.polyfit(np.log(2.**np.arange(2,7)),np.log(np.array(rows)[:,3]),1)[0]
    print('k %.2f nodes %d relative focus error %.3g delayed %.3g unphased %.3g cost slope %.5f'%(
       k,count,*errors,slope))
    assert errors.max()<.002 and abs(slope+1)<.03
    return rows[-1]
for k in (1.3,2.,3.1):
    coarse=trial(k,192)
    fine=trial(k,260)
    assert np.max(abs(np.subtract(coarse,fine)))<.001
print('PASS fixed reading from a vanishing quadratic budget in free harmonics, delay and phase controls miss the focus')

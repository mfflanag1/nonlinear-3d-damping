"""An exact drift test for the long-block rotation argument, away from a fixed star.
In plane polar coordinates with I=|z|^2/2 the Hamiltonian is an autonomous twist
interleaved with time-dependent translations. Track a material pair
and a tangent, comparing the moving-rank average with the launch frequency.
"""
import numpy as np

# Exact Hamiltonian oscillator H0=I+.24 I^2, combined with instantaneous kicks.
# Kicks translate the whole plane. Relative chords and tangents keep their angles
# over kicks. A phase-locked translation moves orbit p outward by 0.55.
def run(N):
    p=.94+0j
    q=.42j
    D=.6+.7j
    step=.33
    C=0.
    L=0.
    predicted=0.
    single=0.
    for _ in range(N):
        h=p*.55/(abs(p)*N)
        p+=h
        q+=h
        o1=1+.24*abs(p)**2
        o2=1+.24*abs(q)**2
        P=p*np.exp(-1j*o1*step)
        Q=q*np.exp(-1j*o2*step)
        E=np.exp(-1j*o1*step)*(D-.48j*step*(p.conjugate()*D).real*p)
        C+=np.angle((p-q)/(P-Q))
        L+=np.angle(D/E)
        predicted+=step*max(o1,o2)
        single+=step*o1
        p,q,D=P,Q,E
        D/=abs(D)
    T=N*step
    errors = abs(C-predicted)/T,abs(L-single)/T,abs(C/T-1-.24*.94**2)
    print(f"kicks={N} moving_chord_error={errors[0]:.5g} tangent_error={errors[1]:.5g} frozen_launch_error={errors[2]:.5g}")
    assert abs(abs(p)-1.49)<1e-10 and errors[2]>.1
    return errors
a,b,c=[run(n) for n in (180,1800,18000)]
assert max(c[:2])<.001 and max(c[:2]) < max(a[:2])/20
print("PASS action drift. Launch frequency fails despite uniformly vanishing kick sizes.")

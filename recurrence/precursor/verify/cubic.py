"""Real translations of velocity and exact free flights, no phase recursion.
Use the full velocity period of the input and all time differences.
Extract one mixed derivative by sign summation. For s1=6/5, s2=13/10,
s3=3/2 only the indicated combination survives the two output projections.
"""
from itertools import product
import numpy as np

def run(size, eps):
    pi = np.pi
    angle = 2*pi*(np.arange(48)+.21)[:, None]/48
    # 60 is a common denominator of the observation and kick times.
    velocity = 120*pi*(np.arange(size)+.31)[None, :]/size
    wave = np.exp(1j*(angle-velocity))
    s1, s2, s3 = 6/5, 13/10, 3/2
    b = (s1+s2)/2
    L = 2*s1-s2
    z = -1j*s1*L/b

    def measure(h1, h2, h3, repair):
        x = angle+(s1-1)*velocity
        v = velocity+2*h1*np.cos(2*x)
        x = x+(b-s1)*v
        if repair:
            v = v+2*h1*h2*(z*np.exp(-4j*x)).real
        x = x+(s2-b)*v
        v = v+2*h2*np.cos(2*x)
        x = x+(s3-s2)*v
        v = v+2*h3*np.cos(2*x)
        pair = np.mean(wave*np.exp(3j*(x+(5/3-s3)*v)))
        triple = np.mean(wave*np.exp(1j*(x+(2-s3)*v)))
        return pair, triple

    answers = []
    for repair in (False, True):
        pair = sum(i*j*measure(i*eps, j*eps, 0., repair)[0]
                   for i, j in product((-1, 1), repeat=2))/(4*eps**2)
        triple = sum(i*j*k*measure(i*eps, j*eps, k*eps, repair)[1]
                     for i, j, k in product((-1, 1), repeat=3))/(8*eps**3)
        answers.extend([pair/(-s1*L), triple/(-1j*s1*L*(2-s3))])
    q = np.array(answers)
    print(f"v-grid={size} kick={eps:.3f} bare pair,cubic={q[0].real:.7f},{q[1].real:.7f}"
          f" repaired={abs(q[2]):.7f},{abs(q[3]):.7f}")
    return q

a = run(512, .036)
b = run(1024, .012)
c = run(2048, .012)
assert max(abs(b-c)) < 1.e-6
assert max(abs(c[:2]-1)) < .002
assert max(abs(c[2:])) < .002
assert min(abs(a[2:])) > 4*max(abs(c[2:]))
print("PASS earlier quadratic observation and cubic cancellation by direct shears")

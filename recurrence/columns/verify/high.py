"""Translation, adjoint and high-band inverse in a finite cyclic example with singular DC.
This diagnostic is deliberately independent of the stellar spectral problem."""
import numpy as np
from scipy.linalg import circulant

rng=np.random.default_rng(173710)
n=256
t=np.arange(n)
p=q=np.ones(1)
for j in range(5):
    p,q=np.r_[np.sqrt(.75)*p,.5*q],np.r_[.5*p,-np.sqrt(.75)*q]
# A one-sided response with mass one and a small alternating high-frequency tail.
a=.97
K=circulant(a**t/np.sum(a**t))
freq=np.abs(np.fft.fftfreq(n))
hi=freq>.24
D=np.fft.fft(np.eye(n),axis=0)/np.sqrt(n)
G=((D.conj().T*hi)@D).real
I=np.eye(n)
assert np.linalg.norm((I-K)@np.ones(n))<1.e-12
R=np.linalg.inv(I-G@K)
assert np.linalg.norm(R-I,ord=2)<.34
T=G@circulant(rng.standard_normal(n)/np.sqrt(n))
Y=T@rng.standard_normal(n)
def train(c,x):
    return sum(v*np.roll(x,h) for h,v in enumerate(c))
if np.linalg.norm(train(q,Y))>np.linalg.norm(train(p,Y)):
    p=q
test=train(p,Y)
assert test@test>=Y@Y-1.e-10
u=rng.standard_normal(n)
forcing=T@u
# Solve the singular problem after fixing the mean, then add a large constant.
mean=np.ones((n,n))/n
observed=np.linalg.solve(I-K+mean,forcing)+400.
assert np.linalg.norm((I-K)@observed-forcing)<1.e-9
direct=(G@observed)@test
h=T.T@R.T@Y
dual=u@train(p,h)
wrong=u@sum(v*np.roll(h,-j) for j,v in enumerate(p))
loss=abs(direct-dual)/np.linalg.norm(u)/np.linalg.norm(test)
print(f"scaled mismatch={loss:.2e} low-mode leakage={np.linalg.norm(G@np.ones(n)):.1e} reversed/directed={wrong/direct:.4f}")
assert loss<1.e-11 and abs(wrong/direct-1)>.2
assert np.linalg.norm(observed-R@forcing)>1000
assert (R@test)@test>=2/3*(test@test)
print("PASS whole-line model with singular mean, high-band comparison and reversed-translation control")

# Angular degrees three and higher

**17 December 2026 · Computer-assisted proof · Independent review pending**

[Paper](paper/main.pdf) · [Proof and reentry notes](HANDOFF.md) · [Verification guide](verify/AUDIT.md) · [Manifest](PACKAGE.sha256)

For each attractive isotropic star with \(k=3/2\) or \(k=2\), no central point mass, the calculation excludes all positive real eigenfrequencies in every angular degree \(\ell\ge3\). The class is the occupied phase space \(L^2(1/(-G'))\) with a finite-energy gravitational potential. The statement includes band edges and embedded positive frequencies. The convention in the paper is \(y(0)=1\) and \(4\pi\int G\,dv=y_+^{k+3/2}\).

## Where the cutoff now stands

The former sufficient threshold was 524,288. The new **single uniform estimate starts at 11**. Separate calculations for every degree from 3 through 10 give **a combined threshold of 3**. No degree in the requested range remains open in this proof. There is no claim that 11 is optimal for the uniform estimate.

| Degree | Positive frequencies covered in each star | Bands | Result |
|---:|---|---:|---|
| 3 | Through \(3/4\) in steps of \(1/256\), then the half-line | 193 | Excluded |
| 4 | Through 2 in steps of \(1/16\), then the half-line | 33 | Excluded |
| 5 | Same coverage as 4 | 33 | Excluded |
| 6 | Same coverage as 4 | 33 | Excluded |
| 7 | Same coverage as 4 | 33 | Excluded |
| 8 | Same coverage as 4 | 33 | Excluded |
| 9 | Same coverage as 4 | 33 | Excluded |
| 10 | Same coverage as 4 | 33 | Excluded |
| Every \(\ell\ge11\) | Entire positive axis | 1 | Excluded |

The response of a mode would equal its field energy. A weighted square along decreasing frequency and a radial comparison bound the response by at most **999/1000 of that energy**. In the uniform estimate the radial coefficients are below 0.75955 and 0.79342. At \(\ell=11\) the corresponding angular coefficients are below 119.174 and 118.600 against a budget of \(132\times0.999\). The ratios decrease or stay constant at larger degrees.

## Evidence

Both 160-bit and 224-bit Arb runs generated their own profile and action bounds and outward binary64 inputs. They give identical integer coefficients and radial witnesses after accounting for the precision field. The [integer check](verify/logs/integers.log) tests 374,392 and 517,704 radial intervals, both endpoints of each, for every precision. The [control log](verify/logs/controls.log) records the pointwise obstruction in degree 3, exact positive examples, and deliberate failures of production checks. Independent Arb samples cover 80 orbits and 64 angle evaluations per precision. The [full replay](verify/logs/full.log) also rebuilds the paper twice.

## Scope and review

This is a local result awaiting independent review of the mathematics and the executed implementation. Lower degrees 0, 1 and 2 belong to separate studies. No lower-degree result enters the proof. Any combined all-degree statement depends on the lower-degree arguments and their common hypotheses. The present work leaves zero frequency, singular measures, spectral types beyond the stated eigenmode problem, linear decay and nonlinear damping outside its scope. No results of a concurrent audit are presumed.

The package contains its own inputs and has no runtime dependency on prior study directories. Its [milestone](milestone.local.json) is a pending local record.

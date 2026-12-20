# Reentry for Release 28 v2

Start with the [scope](STATUS.md), the [finding-by-finding map](DIFF_V1_TO_V2.md) and the [paper](paper/main.pdf). All proof sources are in [paper](paper/main.tex). This is an author revision of the audited v1 draft. Independent review of the new arguments remains pending.

## How to read the revisions

1. **Start at §3.5 and the first part of §4.** At \(E=-1\) distinguish the action Hessian from the \((E,J)\) Jacobian. The multiplier between their determinants is \(1/(2\omega_c)\). For the inverse estimate, first move at constant swept angle, then vary \(J\) at the higher energy. For \(\chi\) use (4.1) globally and the sharper \(d/\min(J,J')\) estimate only when both actions have \(J\le J_c(E)/2\).
2. **At \(p=5/2\) inspect (5.2)–(5.3).** The term from the inverse outer branch has a positive coefficient in \(\partial_J^8 T\). The angle's eighth derivative has an extra \(J\). Check the common overlap \([j_*,2j_*]\), the signed inverse construction through a circle and each step of the three-circles propagation. The power \(1/8\) is local. The much weaker explicit power \(1/N_{\rm v}\) suffices for all lines. Check the removed strips of width \(C\sqrt d\) before differentiating the energy weight. The slice seminorm costs \(CH\), independent of the radial harmonic.
3. **Near five inspect (6.5)–(6.13).** Hold the star and \(\mathfrak a=h+M_\infty/R\) fixed for \(J\partial_J\). Both \(\lambda=\mathfrak a J^2\) and \(u_0=J^2/R\) vary. For \(\mathfrak a\asymp B_0^{-1}\), \(1+J\asymp K\), retain the \(K^4\) in the scaled precession coordinate. Check the symmetric turn Jacobian at coalescence and the interpolation after the sum in \(n\), before the sums in \(K,B_0\). The coordinate lift diverges at five. The mixed response to a cutoff coordinate has a summable bound, and (6.14) uses bilinear symmetry for the translation test.

## Applying §2

In normalized time the sign convention is \(e^{-i\omega\tau}\), with \(\omega_{\rm ph}=(a/b)\omega\). Both physical squared norms acquire \(a^4 b\). The force term for \(g\) is \(-\mathfrak w D\Phi\). The exact test (2.3) requires the phase quotient in the occupied norm and Poisson against every field. A trace cancellation alone is insufficient. At zero use the invariant projection and the first-moment constraint.

Releases 23, 25 v2, 26 and 27 supply the four degree ranges only if their computer-assisted exclusions are accepted. For \(k=3/2,2\) this removes nonzero point frequencies on \(\mathcal Y\). The subsequent Paper 5A statement is a growing-window mean squared error against the evolving static response under its launch assumptions. The normalized limit on slow time intervals can be nonzero.

## Open mathematical work

* Determine the strict limiting radial and second dipole edge tests of §7.1 analytically. Paper 5A Theorem 1.2(2), conditional on its computation, gives the non-strict lower bound one for the limiting top radial eigenvalue via the near-one gap modes. Equality at an edge still requires checking the phase quotient.
* At five, study general finite-energy tails satisfying (7.2)–(7.3). The exclusions in §7.3 use additional tail properties. A compact approximating star's exterior multipole starts at a radius tending to infinity. It need not make the limiting field analytic at infinity.
* To transfer a bounded-frequency exclusion to nearby stars by continuity, exclude all limiting boundary roots in that window, including those with a divergent phase quotient. Absence of limiting eigenvectors alone need not be stable under this limit.

## Local verification

Run `sh verify/reproduce.sh` from this directory. The [author audit](verify/AUDIT.md) describes the serial tests, failure controls and exact PDF comparison. The replay needs only this directory, standard-library Python and a compatible pdfLaTeX installation. It performs no operation on the v1 or audit trees. The [local receipt](milestone.json) uses the inherited historical base and remains unfiled.

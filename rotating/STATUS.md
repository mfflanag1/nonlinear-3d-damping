# Forward III — long-lived rotating quadrupoles

12 December 2026 · Manuscript claim after author checks · Independent review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## Proposed theorem

For each compact isotropic Lane–Emden star without a central mass, \(1<k<7/2\), and each fixed nonzero speed parameter \(\omega\), there is a family of nonnegative compact classical Cauchy data with the stellar mass and zero center, linear momentum and total angular momentum. They have simultaneous inversion symmetry and a nonaxisymmetric leading field. Write \(\nu=\min(1,k-1)\). They are \(O(\epsilon)\) in supremum distance and \(O(\epsilon^\nu)\) in \(C^1\) distance. The manuscript obtains

\[
\sup_{0\le t\le c\epsilon^{-1}\log(1/\epsilon)}
\|\nabla(U_{f^\epsilon(t)}-U_0-\epsilon V(R_{-\epsilon\omega t}\cdot))\|_2
\le C\epsilon^{1+\nu/4},
\]

where \(V=u(r)(\widehat x_1^2-\widehat x_2^2)\ne0\). There is a corresponding phase-space \(L^2\) estimate. The number of tracked periods grows like \(\log(1/\epsilon)\). Already the last complete period rules out a uniform \(o(\log(t)/t)\) bound relative to any fixed field selected for each datum, even without an amplitude prefactor.

The two signs in the orbit weight allow different populations to balance angular momentum. The distribution itself is nonnegative. Only a finite collection of orbital azimuths is inverted, on interior patches with a fixed detuning. No general spectral exclusion, global apsidal derivative bound or numerical assumption enters the proof.

## Scope

The result gives neither a relative equilibrium nor a proof that one fixed small datum fails to relax as time tends to infinity. The prepared data vary with amplitude, including an adjustment of the vacuum boundary. They are not a fixed smooth interior ray. Arbitrary rotation of a template absorbs the leading pattern. [Forward II, Theorem 9](../slow/paper/main.pdf) gives the separate obstruction to rigid motion on an open set of fixed rays.

The proof here is independent of the slow-limit passage in Forward II. The latter uses the static construction here for one example allowing additional fast components, with averaged tracking on fixed slow intervals.

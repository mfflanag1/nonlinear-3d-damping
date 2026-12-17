# Continuation note · 17 December 2026

Start with [the result ledger](STATUS.md), [the manuscript](paper/main.pdf) and [the verification map](verify/AUDIT.md). The source is [main.tex](paper/main.tex). The workspace is self-contained and examines only linear modes with nonzero real frequency around isotropic Lane–Emden stars without a point mass.

## What changed

There is a computer-assisted argument excluding every open gap and both positive lower continuum edges for k = 3/2 and 2. The high-degree cutoff follows from a uniform real response estimate using a certified two-frequency derivative. It is qualitative. The radial sector has at most finitely many positive eigenfrequencies with finite total multiplicity. None of these conclusions rules out every embedded eigenvector.

The motivating equations mix forcing and Poisson signs. In equation (1) use σ = 1 for gravity and σ = −1 for the literal equations. The controls use only the gravitational sign. Frequencies in the package use y(0) = 1, 4πρ_physical = yᵖ, p = k + 3/2.

## Exact reentry problem

With α = 1 find or rule out a nonzero solution of the field equation (9) at an allowed positive frequency that also passes (8). The set still to test satisfies ℓ + ω ≤ M, ω ≥ η and, for ℓ = 0,1, ω ≥ wℓ + η. The proof supplies existence of M and η. No explicit numerical values are certified. The real regularized field operator in §6 is compact and norm-continuous. Its value 1 for gravity or −1 for the literal sign is necessary. Closure of the phase-space solution additionally requires the weighted squared quotient to be finite.

A useful next calculation is a validated finite-rank enclosure of the radial logarithmic form on compact frequency intervals, with a separate controlled tail. Use the exact rank-one virial relation (10) to compress the candidate subspace. Track the residual both in the field norm and along resonant curves. An interval containing a unit eigenvalue of the regularized response alone does not exhibit a mode. Internal endpoints of overlapping bands must be included. For a finite all-degree implementation first quantify the constants in the dyadic estimate of Proposition 6.1.

## Approaches that do not close the problem

- An analytic potential can annihilate every radial trace at the chosen frequency. Proposition 3.1 gives one and computes the residual. Injectivity of a single resonant curve would contradict this example.
- The static response lacks the factor ν²/(ν²−ω²). Even in a gap the dynamic form increases as the edge is approached.
- The largest occupied circular orbit lies at C < R. The limit of a circular orbit at the geometric surface is outside the allowed action set.
- The lower angular gap is absent in degree two because two precession branches overlap. Higher odd degrees have the additional (2,−3) branch. Looking only at radial integer multiples misses these facts.
- A two-precision replay verifies one implementation. A fresh proof audit should focus first on the inverse-potential inequalities, the radial Schur reduction and the boundary terms in §6.

## Reproduction and provenance

Run the commands in [the audit](verify/AUDIT.md). The receipt in this directory is a local pending proposal for this isolated study. It was neither enqueued nor synchronized. The package does not depend on a parallel research lane. No registry or release action is part of this work.

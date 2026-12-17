# Crossing a moving core with fast particles

14 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md)

**Rung 7 remains open with initial phase C¹ smallness and one compact support shared by the family.** This paper tests a proposed route through an oscillating compact core. It gives two different restrictions. Both are proposed proofs pending independent review.

## A field test with no late regularity assumption

Read §11, Theorem 9. Take a radial potential differing from the star by a small modification that is exactly harmonic near zero. Within that harmonic region a compact radial potential travels on a line with displacement η cos t. Even if it changes sign, a slope of the initial distribution on the resonant stellar orbits makes an exact phase return after 6π impossible. In the model transport the squared phase L² discrepancy has a positive lower bound Bₙ up to a fixed factor, by (31). This step only uses initially small phase C¹ error with a fixed compact support.

For the actual gravitational solution the sum of the maximum spatial L² force error from this proposed motion and an initial ordering deficit is bounded below by c Bₙ. For one sign Bₙ is comparable to (η ∫ |u(y)| dy)⁷, with the integral on the line. For changing signs the test integrates the seventh power of an actual delay over a range of angles. The power is sufficient. There is no optimality claim.

The deficit is zero for a class of data decreasing in a test energy at fixed axial angular momentum, with the correct inequality in vacuum. The test can include position observations along proposed trajectories. With just kinetic energy and a position potential one needs only three periods. §11.3 gives examples with the exact proposed initial field, vanishing current, and the stellar mass and total energy. There is an open neighborhood relative to the initial support constraint for each model. The size can shrink with the model. Small C¹ error alone does not supply the low deficit.

## Phase gradients throughout a six-dimensional region

Theorems 1 and 2 concern transport. For a potential defect of one sign, a periodic field sufficiently close to the model forces exponential growth of the six-dimensional phase gradient norm in every finite Lᵖ with p > 1 on a fixed ball. This includes H¹ and extends to fractional regularity above s = 1/p. No symmetry is imposed on the nearby periodic force or the initial data. The admissible force neighborhood may depend on the model. Theorem 2 permits a sufficiently small decaying force error with the smoothness and time weights of (3).

These results exclude periodic phase distributions and even bounded phase H¹ on a subsequence in that setting. They allow increasingly fine phase structure. The earlier axial result appears with its proof as Theorem 3. Its sign-changing assertion concerns the diameter trace only.

## Boundary of the result

A departure from one proposed history in a given frame is a finite-time statement. It proves neither convergence to an equilibrium nor a positive separation between infinitely many late force shapes modulo rigid motions. There is no assertion that phase gradients stay bounded in Vlasov–Poisson. The known periodic examples with distant matter or with missing fast central particles obey different hypotheses.

Run `sh verify/reproduce.sh` here. The standalone review archive contains portable instructions. Nine author diagnostics include direct stellar orbits and separate controlled model problems. No script evolves the entire self-consistent system.

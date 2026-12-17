# Track A · Obstructions, decision tests and conditional closure

17 December 2026 · Research draft for independent review

**Start with the [seven-page low-frequency paper](gap/main.pdf) and the [decision map](MAP.md).** The result to try to break first is the nonlinear estimate (3) in [the proof source](gap/main.tex). It has no dependency on the earlier recurrence tower. The [nine-page paper on equilibrium tests](decision/main.pdf) gives a separate, geometric way to rule out a candidate limit.

## Disposition

| Question | Answer supported here |
|---|---|
| What must a slow oscillation do? | Under the stated stellar energy ceiling, the low temporal frequencies of the entire dipole, and filtered radial changes with the constant part removed, cost at most an O(ε^(1/6)) fraction of the accumulated force error in spatial L², plus O(√ε) endpoints. The theorem fixes the filter before the launch. |
| Can a prescribed wave persist at the surface? | In a sufficiently thin inner annulus, a fixed nonzero finite-degree carrier separated from the radial resonances cannot be the leading force with amplitude t⁻ᵖ for 0 < p ≤ 1 and an integrable remainder in the precise setting of [§5](carriers/main.pdf#page=8). |
| Is a single selected shape an equilibrium? | [Theorems 2 and 5](decision/main.pdf#page=2) characterize bounded weak stationary realizations by phase tests or finite frozen-orbit tests. The mixing version respects all convex excess-mass bounds from the launch. [Theorem 7](decision/main.pdf#page=7) separately treats all possible rotation histories in the bounded weak class. |
| Can one observation exclude a proposed limit even with free rotations? | [Theorem 6 and Proposition 8](decision/main.pdf#page=6) give an outward acceleration test and examples arbitrarily close in Cartesian C¹ with exactly the star's positive set. Every visit close enough forces departure in bounded time under the common box. Unbounded visits would suffice for a counterexample. |
| What suffices to keep all particles confined? | [Snapshot Theorem 4](snapshots/main.pdf#page=5), [signed work Theorem 12](paper/main.pdf#page=15), [long-interval Theorem 1](carriers/main.pdf) and two frequency tests use observations only up to the proposed first loss. These are conditional implications. |
| Is the review record complete? | [All 18 reports are mapped](audits/COVERAGE.md). All 72 staged historical reproduction commands passed on copies. [Corrections](repairs/README.md) are separate from the frozen reports. The new arguments and revisions have author checks only. No percentage of independently verified proofs is inferred. |

**Rung 7 remains open.** The new implications supply neither an open class on which their dynamical hypotheses hold from launch data alone, nor a single uniformly confined classical orbit with unbounded visits to the excluded neighborhoods. A bounded stationary realization of a limiting field need not be classical. No universal sharp rate, computer-certified new continuum estimate, or best exponent is claimed.

## Review files

* [Independent review instructions](REVIEW.md) · [Evidence and failed controls](verify/AUDIT.md) · [Prior-art inputs](audits/SOURCES.md) · [Next research steps](HANDOFF.md).
* The active papers are [low frequencies](gap/main.pdf), [equilibrium tests](decision/main.pdf), [overlapping snapshots](snapshots/main.pdf), [surface oscillations](carriers/main.pdf) and [signed work](paper/main.pdf). Their proofs can be read separately. The revised historical texts are collected under [repairs](repairs/README.md).
* From a fresh extraction in the `track_a` directory run `sh verify/reproduce.sh`. The option `--core` selects the active papers and their tests. The option `--repository` compares the recorded originals when run from this directory in its original project. The [local manifest](CHECKS.sha256) covers the review content. The archive hash and the local handoff receipt are outside the archive.

No older paper, audit or public package is replaced by this directory. The [separate action-shear package](../area_adjoint/HANDOFF.md) predates this review and concerns the orbital-plane equation. Nothing here uses it to infer a result in six-dimensional phase space.

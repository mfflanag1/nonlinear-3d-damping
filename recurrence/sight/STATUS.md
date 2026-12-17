# Which forces can oscillate at the center of a star?

14 December 2026 · [Nine-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Author audit](verify/AUDIT.md) · [Independent reading guide](HANDOFF.md)

**Proposed sharp result, awaiting independent review.** For any compact isotropic Lane–Emden star without a point mass, 1 < k < 7/2, prescribe a force change of the form m b P(t,x/b). Here P is the negative gradient of a fixed smooth spatially compact potential, periodic in time. Let b tend to zero, b² ≤ C m, and m/b tend to zero. Use the time interval from 0 to 1/√m.

Theorem 1 determines the smallest leading error over all classical solutions starting close in phase C¹ on a common compact initial support. Measure the spatial L² error in root mean square over the interval and divide by m b^(5/2). The best possible limit is

**the one-period RMS norm of P minus the spatially odd part of its time average**, with the subtraction performed before taking the norm.

Every stationary odd gradient in this class can be attained to leading order, uniformly through the interval, using data with the exact stellar mass, energy, center, momentum, spin and initial positive set. The lower bound imposes no ordering, symmetry, late derivative bound, or confinement after the initial time.

## Application to Rung 7

For a harmonic core of radius b with a moving potential b⁴ u(x/b−c(t)), take m = b². The relevant error scale is b^(9/2) over an interval of length 1/b. A fixed nonconstant displacement of a nonzero compact profile in scaled coordinates incurs a strictly positive leading error. The earlier matched example is covered without the initial ordering restriction.

With common confinement through that interval and the mass, center and momentum hypotheses of Corollary 2, a positive lower bound survives independent translations and rotations at every observation when the offset length varies. The proof uses the oscillating radial part. For a circular path this lower bound is zero. No sharp formula after optimizing frames is claimed.

Corollary 6 also limits smaller line displacements for the matched harmonic replacement. Exact agreement requires displacement at most a constant times b times the initial phase C¹ distance. It does not exclude arbitrarily small offsets.

## Scope relative to the preceding paper

| Question | Earlier crossing paper, Theorem 9 | Here |
|---|---|---|
| Initial ordering | Deficit must be small for a force conclusion | Unrestricted initial phase C¹ approximation with common support |
| Observation time | Three periods for the simplest ordering test | Grows as 1/√m |
| Potential shape | Can vary with the proposed motion and have very small amplitude | Sharp limit for a fixed scaled pattern |
| Leading error | Lower bound via a seventh moment of the delay | Exact leading RMS optimum in a fixed frame |
| Moving frames | Given frame | Additional radial obstruction under confinement |

The earlier three-period theorem for arbitrary scale ratios has not been proved without its deficit assumption. The long-time question for one fixed confined datum remains open. The limit here concerns families of solutions on growing intervals, and the physical force gap shrinks with b. A sufficiently small oscillation inside a much larger stationary distortion and slow frequencies can evade the present tests.

Run `sh verify/reproduce.sh` from this directory. The standalone archive includes portable instructions. Seven deterministic tests are diagnostics of individual steps. The proof does not require their numerical outputs.

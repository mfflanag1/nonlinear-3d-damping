# Can a compact star cancel its own orbital echo?

15 December 2026 · [15-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Referee guide](HANDOFF.md) · [Inputs](DEPENDENCIES.md) · [Author checks](verify/AUDIT.md)

**Rung 7 remains open.** This is a proposed finite-time theorem, pending independent mathematical review of the proof and its inputs. It concerns classical spherical solutions of three-dimensional gravitational Vlasov–Poisson near any fixed isotropic Lane–Emden star \(f_*=(e_0-E)_+^k\) with \(1<k<7/2\), without a point mass. The evolution from launch is unforced.

## What changed

The [preceding estimate](inputs/window.pdf) forced an intervening gravitational signal of size at least a fixed multiple of \(\sqrt\delta/T\) in space-time \(L^2\). A prescribed acceleration on that scale can already change the measured orbital phase integral enough to cancel its incoming signal. The new construction uses earlier force observations imposed by Poisson's law to rule out cancellation at **every fixed multiple** of that scale. It works before a specified multiple \(dT\) of the arrival time, even for \(d=1.01\).

Fix a rational \(1<d\le2\) first. Choose one background \(\bar f\), arbitrarily close initially in phase \(C^1\) to the star, whose field settles at a stretched exponential rate. The background can depend on \(d\). For each small amplitude parameter \(\delta>0\) and large delay \(T\) there are new data \(f_T(0)\) with connected positivity, stellar mass, zero center, momentum and spin, in a common compact box. The data are nonnegative and satisfy

\[
 \|f_T(0)-\bar f(0)\|_\infty\le C\delta/T,\qquad
 \|f_T(0)-\bar f(0)\|_{C^1}\le C\big(\delta+(\delta/T)^{\min(1,k-1)}\big).
\]

Write \(X=L^2(r^2dr)\) for the radial force norm, \(B=F_{f_T}-F_{\bar f}\), \(U=T^{1/100000}\) and \(J_T=[T+U,dT-\kappa\log\log T]\) for a fixed small \(\kappa>0\). Theorem 1 asserts

\[
 \lim_{\delta\downarrow0}\liminf_{T\to\infty}
 {T\over\sqrt{\delta}}\|B\|_{L^2(J_T;X)}=+\infty.
\]

* The incoming profile \((T/\delta)B(T+\cdot)\) converges on \([-U,U]\) in time and space \(L^2\) to a fixed nonzero function. The later bound excludes this whole window.
* On adding the quiet interval \([T/2,3T/4]\), the conclusion holds for the distance to the best one fixed spatial template. The template may depend on the datum. Translation and rotation may change at each reading.
* For any \(K>0\), take \(\delta\) sufficiently small depending on \(K\), then \(T\) sufficiently large. There are two readings, one quiet and one in \(J_T\), with force distance at least \(K\sqrt\delta\,T^{-3/2}\) modulo rigid motions. Every occupied trajectory stays in a common compact box through the later reading.
* Corollary 5 rules out a uniform \(t^{-3/2}\) bound weighted by the square root of the phase \(C^1\) distance **to this background at launch**, even with a uniform little-oh remainder and observations restricted to the support stop. There is also a time \(L^p\) formulation for \(2\le p\le\infty\).

## How the proof uses self-gravity

A proposed cancellation has to work for every smooth spatial force test. Measuring earlier outputs constrains the same Fourier coefficients that the second variation needs. Distinct orbital harmonics can give the same temporal frequency. A winding wave with successively narrower action supports separates the inner turning radii on selected frequency intervals. There an Abel integral detects one coefficient at a time. The high harmonics have a separate square-sum bound at each angular momentum. Finally a bounded analytic multiplier suppresses errors concentrated on small frequency sets while preserving the zero mean of the later contributions. The diagnostic scripts test individual steps. No numerical estimate enters the proof.

## An all-orders test in a simpler equation

The separate [three-page note](paper/transport.pdf) and [source](paper/transport.tex) address a new obstruction at third order. Three inputs can meet at the target time even though each individual response would arrive too late. Their first pair is visible earlier. In the example, correcting its earlier signal cancels the entire cubic contribution as well.

For the shear \(\partial_s h+\xi\partial_\theta h+A(s,\theta)\partial_\xi h=0\), Theorem 1 controls a triangular region in velocity frequency from its incoming initial data and all angular density traces, with no smallness of the smooth acceleration. For finitely many velocity impulses Theorem 2 shows that a specified boundary Fourier atom retains its full modulus when the initial contribution from the interior vanishes and all earlier crossings are silent. The estimate works for any strengths, with constants allowed to depend on the impulse times. This proof uses direct measurements of every harmonic and an acceleration independent of velocity. A bound independent of the stellar delay in the rescaled forcing norm is also missing. The note is independent of the stellar theorem.

## Scope of the open problem

There is no growth claim in \(T\) for fixed \(\delta\), quantitative power improvement in \(\delta\), uniform estimate as \(d\downarrow1\), or claim of energy matching. The separation can still tend to zero. The construction changes the data with the delay. The support proof ends at a norm stop.

The [earlier periodic construction](../periodic_revision/STATUS.md) has a compact box for each tolerance, with radius diverging across tolerances. A negative answer under a **common** support restriction needs one arbitrarily small connected launch per tolerance, confined for its whole future in that common box, with two sequences of late force readings a fixed positive distance apart on that same launch. A positive answer needs a specified open class and convergence to a selected equilibrium shape. Neither follows from this manuscript.

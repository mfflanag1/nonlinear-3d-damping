# 23B · How to check the autonomous comparison

[Decision](STATUS.md) · [Paper](paper/main.pdf) · [Author audit](verify/AUDIT.md) · [Pinned source list](verify/INPUTS.sha256)

## Start with the quantifiers

One pure star is fixed. Choose the requested **finite** beat count \(N\) first. Two modes of the degree-two static response with an odd dipole background set a relative precession period \(T\). Smoothly approximate their label distributions to the accuracy needed through \(NT\). The even component of the initial mean has only degree two. Its contrast \(\varepsilon\) can depend on \(N\) and is fixed before sending \(\delta\) to zero. The perturbation at the level of the actual phase density also contains the radial correction. Calling that whole perturbation a pure quadrupole would be incorrect.

Use the full slow solution for the comparison. In particular \(T\) measures one relative beat of its first variation in \(\varepsilon\). A rotation of the whole object cannot eliminate the changing relative phase. There is no assertion that the nonlinear distribution returns at \(T\). The family with no dipole also has examples of splitting. The proof of the repeated gaps uses the dipole.

## Proof route

* [Stellar geometry](paper/setup.tex) uses the apsidal advance itself for the resonant strips. A finite analytic cover away from radial orbits and a nonzero first derivative at small \(J\) suffice. No dynamic spectral exclusion enters. The slow response uses the coercive form \(\mathfrak b\) on the whole occupied star.
* [The initial data](paper/launch.tex) use the 22B contour with cutoff at high action, with \(C=c B_{\rm 22B}\), \(c=\alpha/2\). The flight tensors avoid division by \(J\) at the origin. The layer's logarithmic contribution is determined by its tail. Average the trace at fixed line over its perpendicular momentum circle **before** taking the radial Poisson average. The fourth-order contribution survives that average even though the total angular mass vanishes.
* [The slow comparison](paper/outer.tex) estimates the linear term of a modulated energy by one approximate free primitive. Its quadratic term costs only the square root of a logarithm. The argument for the maximum energy of every support point uses two visits to small spatial balls. Retain it even when the force converges strongly in energy norm.
* [The higher accuracy](paper/early.tex) uses a different test. The corrected angular momentum in the proof differs from the launch by a subleading term. The matrix cancellation in (4.2) saves a full factor of \(J\) because one tensor is small at central apocenters. Divide the remaining orders \(0,\pm2\) by a single bounded flight. When the field moves, keep the term \(-V_1\) in (4.3) and the last term in (4.6). The arrival at \(o(h)\) in scaled global phase is essential for the strong tube conclusion.
* [Repeated windows and work](paper/beats.tex) use a positive two-by-two Gram limit to obtain two frequencies of an operator on ordinary orbital means. The response is untruncated. Equation (5.2) evaluates the first degree-four term as a double time integral. A pair of unused radial patches proves this cubic is not identically zero at the chosen beat endpoint.
* [The angular calculation](paper/split.tex) uses two independent pulses. Each passage visits the same line at a different velocity. The ratio of their tail amplitudes fixes a shift by \(2m\). Sum the changes in \(F\) along the entire connection. A single passage gives an incorrect coefficient. The nonconstant periodized integral near the top of the potential supplies the analytic continuation argument to arbitrarily high fixed angular energy.
* [Poisson realization](paper/selection.tex) separates two contributions. At launch the bare Newton kernel acts on an already prescribed density. During the beat the polarized kernel acts on a double angular bracket. At fixed observed radial energy the square of its own quadratic form has zero splitting functional. Varying the form at a different energy can change the result of the Newton integral. For the second test a near-radial regular label bump amplifies the double bracket. Only a fixed positive value of its angular momentum is used for the eventual mean.
* [The true phase lower bound](paper/consequences.tex) tests the exact Vlasov equation on the shrinking tube. Strong convergence of the scaled force suffices at this order. Smoothness of a putative limit would make it a frozen invariant. Velocity reversal and the branch difference contradict the nonzero transverse derivative inherited from the action. The quantitative version sums a finite number of passages before taking any infinite limit.

## Reentry

The two branch coefficients test different limits. The initial field has a specified subleading logarithmic term. In the slow transport calculation \(\delta\) goes to zero first and then \(\tau\) goes to zero. Comparing the two numbers does not justify a transition time. In particular there is no proof of energy loss to radiation, of a last beat, or of a sharp coherence time.

A next test is to control the occupation near both separated branches without assuming an angularly smooth limit. Any such proof has to control the actual field error on this tube at the order needed for the projected slow balance. The weaker global comparison here cannot be inserted into 22B's passive-scalar result. A second route is to characterize exceptional evolving fields in the common null space of the splitting tests. The cancellation for one aligned square is a first-order constraint only. Neither route is a proof of a smooth invariant torus.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

1. **Gravity.** The comparison concerns isolated three-dimensional classical Vlasov–Poisson. The frozen system supplies a necessary test.
2. **Reference.** The star is a fixed pure compact isotropic polytrope with \(k=2\).
3. **Mass and drift.** Mass is repaired inside the star, with center and momentum fixed by inversion.
4. **Initial norm.** The \(C^1\) distance tends to zero at fixed finite train choices.
5. **Positive set.** The stellar positive set is preserved at launch and remains connected under transport.
6. **Box.** A common compact ceiling covers the finite tests. No all-future box has been proved.
7. **Decision.** Neither unbounded time sequences on one orbit nor a positive open-basin result are available. **Rung 7 OPEN.**

The package can be moved as a unit. Run **sh verify/reproduce.sh --with-inputs** for the closed inventory, diagnostic controls and both clean builds. [Local milestone](milestone.json) only. Independent review is pending.

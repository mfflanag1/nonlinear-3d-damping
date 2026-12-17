# A smooth connected star with recurrent force and small phase gradients

14 December 2026 · Proposed proof after author checks · Independent verification pending

[Eight-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review instructions](HANDOFF.md)

**Theorem 1 gives a negative answer under confinement for each individual solution.** For every compact Lane–Emden star with 1 < k < 7/2 there are smooth periodic classical solutions converging uniformly in time to that star in phase C¹, H¹ and L¹, with forces converging in spatial C² and L². Each solution is nonnegative, has the reference mass and energy, has zero center, momentum and spin, and occupies a fixed open ball with a connected positive phase region and connected nonempty velocity fibers. A single fixed datum witnesses two sequences of late observations at positive global spatial L² distance in force even after optimizing translations and rotations.

**The support distinction matters.** Velocities have a common bound. Each datum has one compact phase support bound for all times. The radii and periods diverge across the sequence. The proof uses a distant spherical layer of small mass and a dilute population connecting it to the primary. The primary translates inside the layer. The time-dependent part cannot be removed by one rigid transformation of the entire star. In a frame following the primary the interior is stationary and the field changes in the outer region. The optimized gap tends to zero as the data approach the star.

Corollary 2 uses a different choice of the displacement. In that sequence the initial data converge in the same strong norms. At a quarter period at least half the mass is farther from the fixed barycenter than an arbitrarily prescribed distance, and it returns periodically. The all-time closeness is then in a frame following the primary. Large first absolute moments are permitted, and the corollary gives no instability modulo translations.

The [interior example](../inward/STATUS.md) and its [quasiperiodic extension](../nested/STATUS.md) have a common support cutoff across the family but large phase supremum. The simultaneous common cutoff and C¹-small phase question is open. There is no claim about typical data or a basin of attraction with extra restrictions.

The paper rederives the two harmonic identities it uses. It needs neither a theorem from the prior recurrence chain nor a numerical hypothesis. Run `sh verify/reproduce.sh` here for four diagnostics, a three-pass warning check and a PDF text comparison. The local milestone is a pending research record. No independent report on this manuscript or publication is implied.

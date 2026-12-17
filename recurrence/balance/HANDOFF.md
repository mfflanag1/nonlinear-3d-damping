# Return to the work estimate

Start with [the decision problem](../../handoff/CODEX.md), [status](STATUS.md), and [main](paper/main.tex). Run `sh verify/reproduce.sh` here. Theorem 1 separates transmission on a compact interior band around the stream (T) and slow even peak control (L). Theorem 2 proves that (T) alone suffices via an energy argument and the earlier low-frequency result.

## First audit

Start with Theorem 2. Zero net work forces identity of the limiting isotropic energy labels on the entire occupied domain by convexity. The local action argument requires exact symplecticity, a fixed open action set and two independent pairs on each rectangle. The single-visit implication relies on XXI Theorem 13.

1. Lemma 3 uses an invariant partition in two-frequency coordinates. After transforming in u, the projected full impulse retains k ≤ a t. Check the support of the difference at each dyadic scale and the sum over both angular indices before summing scales.
2. In Lemma 4 vary the transverse frequency by up to √δ. Only one primitive family should survive. The moving potential is C² in its surviving angle because this direction is accessible by the second, spatial rotation angle. The zero-speed limit uses the identity divided by d. Check both signs of the circle coupling and its zero case.
3. Proposition 5 uses the scaled Lipschitz norm on the actual scattering map. Separate the independence of incoming angles from the estimate for the difference divided by d. The latter uses an integrated torque. The proof of Proposition 6 must preserve time order on the true paths. Symmetry applies only to the free triangle after phase integration.
4. Check the factor one in the display labelled energy in the source, the projection on invariant variables, and the velocity term in the filtered kinetic equation. The compression in degree one follows from the exterior dipole. All velocity tests use the actual moving support.

## Further questions

* Estimate directly how much the stellar actions can fail to return in a field-only excursion. A condition just on the end values of the potential is much weaker than (T). A bound on the net work is available even for some histories lacking future visits.
* Zero scalar defect is now handled. Seek a quantitative lower bound for a comparable peak with positive defect. Near the diameters a change of action is cheap in energy, and energy control alone may fail to force angular transmission.
* Under no transmission assumption, preserve exact true time ordering. Try a signed estimate separating near-zero active resonances from the remaining angles. A small error in time-integrated power does not suffice to exclude peaks.

Do not infer an infinite sequence of returns from a single reversible loop. Preserve all predecessor pins. Keep future work under a fresh directory within recurrence and scratch under recurrence/work. No external model review, publication or registry writes are part of this handoff.

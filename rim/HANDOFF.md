# Forward IX · Review guide

Start with [the paper](paper/main.pdf). Run `sh verify/reproduce.sh` from this directory. All test inputs, outputs, source and the shipped PDF have entries in the [manifest](verify/SHA256SUMS). The auxiliary build creates a fresh directory in work. The [author checks](verify/AUDIT.md) identify the diagnostic controls.

## Independent review priorities

1. Try to invalidate the decomposition into two transported populations. Only their sum drives the field. Check that the subtraction of the circular energy on one and the entropy on the other is exactly conserved after the total-field quadratic correction.
2. In Lemma 4 verify the radial orbit measure, the parity and smooth division at both turning points, the cutoff on actions and the exact \(3/4\) in the projected inequality. In Lemma 5 verify the normalized field compactness including possible matter at infinity, the dual argument near vacuum, and orthogonality from angular momentum dependent Casimirs. The ratio estimate is used only when \(m/\sqrt{D}\to0\).
3. Check the quantifiers in the proof of Proposition 6. The oscillator starts at the beginning of each chosen interval. Labels with excessive energy need a pointwise lower bound on the test, with no tracking. Check also the signs for a translated comparison measure, especially sources nonspherical about their comparison center.
4. Recheck that the radius adjustment changes index in the correct direction, and that the constants needed before choosing \(m\) are uniform near the prescribed index. In the no-axis example the distribution changes while the force remains spherical.
5. In Theorem 7 test whether the angular momentum and volume constraints force a positive mass outside the larger ball in every interval. At its midpoint one must follow a new subset of labels in either time direction. The scalar comparison energy is monotone on outward pieces only. Check that no conserved Kepler energy is used.
6. For Corollary 8 the lower bound on a mass density is replaced by a lower bound on the volume where the density is large enough. Neither the shape of the initial boundary nor monotonicity is a consequence of the norm inequalities.
7. In Theorem 9 check uniformity in the impact parameter at the origin and the estimate on high energy segments. The population in the truncated virial contradiction may be arbitrarily small. Its mass is fixed before the late-time limit. Inspect the extension to the entire closed support in Corollary 10, the cases of zero angular momentum and flat central potential, and the interval argument for the radial support.

## Next problem

The key unresolved case is a larger stationary target with a thin, nonmonotone outer population. For fast convergence, any proposed limiting action assignment must be continuous on closed initial support, satisfy all angular momentum resolved rearrangement bounds and reproduce the radial force by averaging its orbits. It must also send the maximum radius to the limiting outer edge. Their compatibility is open. In a fixed potential even very dilute populations can phase mix to shell profiles.

Two concrete tests are worth separating. For a candidate limit, compare its orbital occupation times with the available phase volume **as a function of angular momentum and of phase-density level**, including the entire occupied set. For the unconditional confinement problem one would need a uniform bound on the integrated work on the highest energy particles or a different mechanism. The conserved total budget only controls the instantaneous exceptional mass. The conditional argument in Theorem 9 cannot be used to assume confinement in a proof of decay.

The earlier [force to phase mixing result](../transfer/STATUS.md) includes nonspherical evolutions under additional hypotheses. The uniform energy and support conclusions here use spherical density and allow radial frequency degeneracies. No claim about an unrestricted three-dimensional open set follows.

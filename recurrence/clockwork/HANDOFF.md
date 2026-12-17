# Review and reentry

[Decision and scope](STATUS.md) · [Delayed relaxation](rate/main.pdf) · [Orbital clocks](paper/main.pdf) · [Inputs](DEPENDENCIES.md) · [Checks](verify/AUDIT.md) · [Opening questions](ROUTES.md)

The primary target is one confined classical solution, allowing a fresh translation and rotation at every force comparison. Keep that quantifier separate from the uniform rate problem. This packet gives a proposed resolution of the inverse-square uniform rate question in phase \(C^1\). No baseline manuscript was revised.

## Adversarial review order

Start with the ten-page [source](rate/main.tex). Its counterexample would still use a spherical field if a phase factor removes axial symmetry. Try to invalidate the following claims in order.

1. In §3 recover the response density from the Cartesian velocity measure. Separate the two square roots before differentiating. Look for a boundary distribution at zero inner turn, a lost denominator at coalescence or a failed estimate at \(k\) just above one. Verify the bound on the operator norm of a frequency difference, including the branch step. Just scalar bounds for each input with no common majorant would leave a gap.
2. Check the sign of the outgoing resolvent against Duhamel. Verify that the integrated unweighted density estimate gives \(O(1+|t|)\) growth of the extended phase derivative even on diameters, near circles and at central labels. Test uniform velocity mixing on radii tending to zero.
3. Check the use of [Rapid damping](inputs/traces/main.tex) §7, especially Lemma 8 and the integral weights in Proposition 9. The new terminal law is the star plus a compact linear packet. Check the second-order height approximation in flat \(L^2\), conservation of the Hamiltonian in the infinite terminal limit and that the limiting diffeomorphism respects the uncut box.
4. In §5 verify the coercive estimate at errors much smaller than the amplitude, the velocity-integrated Taylor expansion at vacuum and the small integrated quadratic current. Check the step from the spatial field norm to uniform energy increments along all trajectories. An \(O(\varepsilon^{3/2})\) bound without the vanishing factor would be insufficient for that argument.
5. Independently derive the two-period identity in §6 and the derivative bound holding step lengths fixed. Check the leading coefficient one before iterating and the common compact box as \(L\) increases. The order of the diagonal is essential. Test the inference from the two positive-measure time sets to the infimum over all fields.

For the separate [orbital clocks source](paper/main.tex), prioritize Lemma 6, the endpoint in Theorem 1, the one-sided spectral argument in Theorem 9, the support endpoints in Lemma 10, the launch average and both endpoint costs in Theorem 11, and the geometric denominator in Lemma 13. Distinguish terms changing the observed force from terms changing only the prediction.

## Where to attack the qualitative problem

* The terminal construction has an integrable tail toward one fixed star. A sum of smaller and smaller prescribed packets would still allow convergence. For a negative answer require a mechanism renewing a fixed physical gap infinitely often without changing the initial law. The support proof must apply to every renewed visit.
* Test the smallest uncontrolled case first. For the exact velocity shift of [Material levels](inputs/levels/main.pdf) Theorem 3, the new orbital bound gives a longer box. On one fixed regular energy band a crossing still pays a term proportional to elapsed time in Orbital clocks §8. Try to control the sum of signed work over blocks by an endpoint quantity independent of the number of blocks. A useful first target is a bound for one band between the cutoff and zero with a constant uniform in time and all angular momenta needed by that band.
* For the positive route identify the limit of the field after the inverse energy levels first fold. The proof before that time requires an increasing inverse. The model itself gives a lower bound on its distance to decreasing profiles past the fold. A proof using single-valued levels past this point needs a new comparison. A bound on the density of order-amplitude transients must also exclude infinitely many increasingly separated ones at fixed amplitude.
* For the rate question with stronger topology, determine which regularity or quantitative localization at launch prevents the pulses. The construction offers no uniform control of higher derivatives. The slice histogram version and evolving nonspherical forces remain separate questions.

Keep the archive unchanged for review. Work on an extraction. The local milestone is for evidence tracking only. No external review, registry change or submission is authorized by the packet.

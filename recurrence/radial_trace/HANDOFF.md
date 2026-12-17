# Reentry for the forward single-star problem

The research target is stated in [notes/CONTRACT.md](notes/CONTRACT.md). Start with the [25-page draft](paper/main.pdf) and its [source](paper/main.tex). All new proofs await independent review. See [STATUS.md](STATUS.md) for the exact scope. Earlier packets and their audits do not certify this work.

## Read in this order

1. Read §1 for conventions and the [first predecessor](inputs/work.pdf), Theorem 12, for the global speed, limiting energy and angular momentum estimates used in (6). The proof of the present Lemma 3 is local. Check the mass-step primitive, including at nearly equal radial speeds and on an arbitrary subinterval.
2. For the population estimates read §§3–5. Keep both torus variables in the rational approximation bound. In Lemma 5 a hit cell uses the same lifted integer for the true and predicted angles when the angular error is small. Otherwise the bound uses the total number of hits. The area-dependent term comes from a pair of labels. Check the cap for small shells before summing in radius. For the occupied diameter trace, transfer strict excursions at a fixed finite observation time before integrating the lower limit.
3. For immediate work on confinement read §§10–11, then the stellar comparison paragraph of §9. The block length is $P=d^{-1/10}$, $d=N^{-1/2}$. The high-pass subtraction has physical scale $D=d^{49/50}$ and the local passage cutoff is $S=d^{24/25}$. These symbols have different local uses in §7. The power error is small in the limit and can be very large at accessible times. It gives no practical escape time.
4. To check the independent field criterion, start with Theorem 10, Lemmas 11–12 in §8, and then read §9 again. At the central scaling, force enters the transport equation with size $O(d^2 |y|)$. A compact window in spatial frequency with sufficiently large time frequency can be divided by the free transport multiplier. After cutting off the physical core, polynomial interpolation extends a small frequency reading. Check the order of choosing constants, especially the sinc powers before taking $K$ large and the small coefficient of $L_N/\log(2+L_N)$ last. In Theorem 14 take the signed average of the transport identities before bounding the annular error. Taking absolute values too early recovers only Theorem 10.
5. Read the comparison in §7 against Proposition 13. It has a real transport residual. Check the impact parameter shift of the period, the discrete quadratic form, the vanishing fourth moment of the tangential pressure, compactness of both third-moment primitives and all total residual estimates. A separately constructed transported subpopulation is not the whole source. The examples in the [older pulse paper](inputs/pulses.pdf) have different hypotheses.

## Next attack

The one-dimensional quantity in §11 is
$$
C_N(t)=\frac{d}{dt}\int (\mathcal H_D\log |X|)\rho_f(t,X)\,dX .
$$
Use the current defined with the time derivative at fixed $N$, and equations (51)–(57) in Theorem 18. A single continuous phase now suffices for the confinement decision. Its crossing times remain linked across windows. The small quantity needed is the supremum over its signed sums on whole future intervals, together with small transition cost. An alternative goal is a summable Theorem 14 estimate, which would also give uniform energy convergence.

Check the normalization $G_1'(E)=\sqrt{2(E-U_c)}/2$ and the summable cost of matching clock crossings. The one-clock result bounds net oscillation. The stronger conclusion on the sum of separate window oscillations in Theorem 17 uses separate block suprema. No argument replaces a sum of absolute values by a signed sum in that conclusion.

A next question is whether the signed sums can be bounded for a more constrained clock by giving the frequency its actual energy update from (57). In the present formulation the measured current and the frequency drift are tested separately. In the actual problem a current of persistent sign changes the measured energy and therefore the period of the next readings. The frequency derivative is strictly negative. Try to exploit that feedback together with transport of the same source particles through successive passages. A calculation that just restates (57) would not bound the accumulated work. Check the error over all windows, including partial first and last blocks, and the transition term when $N\ell$ ceases to be small.

For a failure test, try a moving source with its rescaled density Fourier transform confined to the allowed velocity cone. Time-localized prescribed potentials supported in a fixed scaled ball fail Proposition 13 when repeated as in §7. A candidate with tails must still match the global budget, nonnegativity, all Casimirs, the initial regularity and the return of that same source over many blocks. A forced orbit or repeated reset cannot decide the problem.

Even success on this spherical, measured-force branch leaves selection of a nearby equilibrium and a genuinely open class of initial conditions for the three-dimensional problem. A negative answer requires a fixed small connected solution with uniform future phase support and an absolute gap on late subsequences after optimizing over translations and rotations.

## Local reproduction

Run `sh verify/reproduce.sh` from this directory. The script checks both manifests at entry and exit, regenerates 12 diagnostic logs, builds three PDFs in isolated scratch space and compares their extracted layout text. See [DEPENDENCIES.md](DEPENDENCIES.md). The evidence receipt is local and pending. No external review, registry edit or upload is part of this package.

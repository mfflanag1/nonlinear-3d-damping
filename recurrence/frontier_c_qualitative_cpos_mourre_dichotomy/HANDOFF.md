# Frontier C 24A · Guide to the proofs and remaining decisions

**Rung 7 remains open.** This local draft is unfiled. Independent proof review is pending.

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Decision](STATUS.md) · [Audit](verify/AUDIT.md) · [Replay script](verify/reproduce.sh)

## Start with the question about bounded gradients

Take a classical confined spherical orbit from a nonzero raw launch. The launch has zero stellar orbital mean, compact regular interior support and small Cartesian \(C^1\) size. The gravity, support, disk-superlevel transport and energy constraints involve the full star. The arguments use no exterior population.

1. [Lemma 1](paper/main.pdf#page=2) uses the area law at each squared angular momentum. The raw launch sorted in the original star differs from the star by \(O(\delta_0\eta)\) in phase \(L^2\). Sorting saves at least \((1/2-C\delta_0)\eta^2\) in stellar energy. The initial field subtraction costs at most \(3\eta^2/8\). The static margin is independent of the dynamic spectrum.
2. [Lemma 5](paper/main.pdf#page=9) differentiates a tent kernel for the period of the actual well. It only needs bounded density and its spatial \(L^2\) error. With squared turning radii \(a<c\), one loses control at \(c-a\lesssim\eta^{8/15}\). [Theorem 6](paper/main.pdf#page=9) prices the omitted area at fixed angular momentum. The integral of the squared omitted areas is \(o(\eta^2)\). The possible mismatch of the material and sorted free boundaries is counted separately.
3. [Theorem 7](paper/main.pdf#page=10) freezes at the interval mean well, finds two angular values at the start, and varies just one outer turn by \(O_\eta(1/T)\). The final angles match by continuity. Both initial and final comparisons of representatives are close after rotations. This gives a linear endpoint cost when the root mean square field variation is sufficiently small. Constants depend on launch size. The theorem makes no claim of a sharp power of the force tolerance.
4. [Corollary 8](paper/main.pdf#page=12) converts that cost into a same-orbit late gap if gradients stay bounded, or upper Banach density zero for bounded-gradient times under true quiet windows. [Corollary 11](paper/main.pdf#page=16) excludes even a sparse bounded-gradient subsequence if changes of energy in the limiting well vanish uniformly on late segments.

The consequence for a hypothetical negative witness is precise. For arbitrarily small nonzero raw launches in the same future box, a finite gradient supremum on each late orbit, even with no common bound, would suffice. For each orbit choose one fixed long block length from its own bound. Repeat disjoint blocks and take the pair from each. The positive fitted gap may depend on the orbit. No such family is supplied.

## What changes in the positive commutator

The label \(y\) is the area of the disk above a height divided by \(2\pi\). The angle \(\alpha\) disintegrates that area uniformly at launch and is transported, while \(I,\theta\) are coordinates in the original stellar well. For the material circle define \(S_\alpha=I\theta_\alpha-y\) and \(Q=\langle S(\theta_\alpha-1)\rangle\). Equation (3.7) follows from the Hamilton equations and a single integration by parts. Stokes' theorem on the difference between two disks gives (3.8). It is essential to keep the signed derivative \(\theta_\alpha\) at a fold.

The field derivative falls on a fixed regular chart. Integrate against a smooth squared cutoff in rank before estimating the field. A nonuniform angular distribution produces the extra coefficient \(\chi(Y)-\chi(I)\). The boundary variance and the disk difference together control its square, even where the physical point has rank outside the cutoff. In particular the proof does not silently count an exterior rank in the boundary variance. Equation (3.6) uses a fixed forward time average with the window chosen before launch smallness. The corrected derivative is positive when the retained contribution exceeds the small additive loss.

This proves a conditional lifetime under a first derivative bound or any fixed gradient modulus. It allows arbitrarily small Hölder exponents and every positive logarithmic power. Neither a priori retention on a fixed patch nor global positivity of this functional across all shrinking patches has been established. If (R) holds, a sequence with one uniform gradient bound and \(T\eta\to\infty\) must lose its normalized time-averaged phase error on each fixed twisted patch as launch size tends to zero. This is a restriction in a joint limit.

## How the new prefix test avoids retention

At \(k=2\), [Lemma 15](paper/main.pdf#page=21) bounds the moving linear force in time \(L^2\) and spatial supremum away from a small ball with only a logarithmic loss. It also bounds the amount fed into a low-energy ball by the forcing. The proof uses the two signs of the stellar turn derivatives, estimates radial increments on frequency levels, then bisects the time triangle.

In [Theorem 16](paper/main.pdf#page=22), solve for the linear response to the instantaneous stellar orbit mean. Add \(pN B\) to \(Nh\) before Duhamel. This removes the source proportional to the static field itself, leaving only its derivative. The true field still includes the static piece in the nonlinear product. A difference quotient averaged on a spatial ball costs \(\eta/l^{5/2}\) there, while the moving field outside the tiny ball pairs with the ordinary phase norm and costs \(\eta/l\). These two powers give the threshold and horizon in (8.10).

For \(1/2<\alpha\le1\) the required root mean square Hölder seminorm of the gradient of the error is at least \(c\eta T^{1+\alpha}\) up to \(\eta^{-(15+6\alpha)/(20+14\alpha)}\). It diverges at that endpoint across launches. The estimate already contradicts a common fixed bound by \(C\eta^{-1/(1+\alpha)}\). At one half the logarithm and the static contribution are both relevant. Extending the argument below this exponent would require a stronger estimate on the accumulated nonlinear product. This result uses the provisional flat group, observation, dual and approximation estimates. It has no smooth-direction restriction.

## How to use the positive route

The [projected tests](paper/main.pdf#page=14) distinguish almost-every-label work from work on the entire support. The [overlap test](paper/main.pdf#page=17) only measures the actual spatial \(L^2\) force. Its unit costs can be formed from pairwise field distances. One uniform small sum over every prefix before first support contact gives all-future confinement. A truncated last unit uses the preceding mean, even when the fragment is very short. The proof gives a weak stationary limit of the projected laws and uniqueness of all limits of long true phase averages. It gives no strong phase limit.

For the next positive attempt, estimate the sum in (7.9) or a signed substitute on stopped solutions. Applied to a limit of shrinking launch sizes alone this will not control tails at a fixed size. For the bounded-gradient alternative the unresolved case is persistent field motion with loss of the regular interior share. A route to exclude it must track the energy defect toward circular or cutoff labels or obtain an absorption estimate whose constants remain usable there. The mere failure of the upper budget is insufficient evidence of recurrence.

## Dependencies and replay

The first six sections use the arguments in this manuscript. The spectral assumption (R) is needed for the averaged absorption in Lemma 2, Theorem 3's correction and Corollary 4. The whole-star tests in Sections 5 and 6 are independent of (R). Section 7 gives the projection argument and sufficient tests directly. Theorems 13 and 16 use (8.1) and the stated approximation lemma. Corollary 14 uses (8.5) with the provisional 22A hypotheses. The [source archive](verify/inputs/) contains local snapshots of all direct project inputs used for those comparisons. No earlier certificate or imported estimate is revalidated.

Use a writable copy containing this directory alone, Python 3 with its standard library, pdfLaTeX matching TeX Live 2026, Latin Modern, RSFS, and Poppler's pdftotext and pdftoppm. Run

    sh verify/reproduce.sh --with-inputs

The normal replay checks all package and input hashes. The flag repeats the input digest checks and locates the cited source anchors offline. Both modes run the mathematical controls and two clean three-pass builds in temporary directories inside the copy. Absolute origin paths in the [receipt](milestone.json) are provenance. Verification maps them to local relative paths without reading the origin. The [build record](verify/build.log) gives the page ledger. The [audit](verify/AUDIT.md) describes the controls and limitations.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment in 24A |
|---|---|
| 1. Dynamics | Classical isolated three-dimensional gravitational Vlasov–Poisson restricted to spherical solutions. No point mass. |
| 2. Reference | One fixed pure compact isotropic Lane–Emden star. The whole-star quiet test and selection criteria allow every \(1<k<7/2\). The direct prefix tests use \(k=2\). |
| 3. Normalizations | Orbital mean zero gives equal mass on raw data. Equal mass is imposed in the broader criteria. Spherical symmetry fixes center and momentum. |
| 4. Initial size | Raw data admit arbitrarily small Cartesian phase \(C^1\) errors. The smooth-direction estimate has additional hypotheses. |
| 5. Positivity | The raw perturbation leaves the positive set unchanged. Characteristics preserve connectedness. It can also be imposed in the broader tests. |
| 6. Common future box | Assumed in the all-time raw alternatives. Proved conditionally under the stopped sum in (7.5) or (7.9). The direct tests prove only finite prefixes. |
| 7. Decision | Open. No launch-open class is proved to satisfy a sufficient budget. No actual sequence of nonzero confined raw orbits with bounded late gradients or a persistent fitted gap is constructed. |

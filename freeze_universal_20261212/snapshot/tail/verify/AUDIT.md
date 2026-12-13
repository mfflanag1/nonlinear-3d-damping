# Supplement VIII self-audit

12 December 2026 · [15-page manuscript](../paper/main.pdf) · [Review guide](../HANDOFF.md)

**Verdict.** I found no remaining gap in this argument on internal review. It is a manuscript proof, dependent on the earlier manuscripts in the review guide. It has had no independent review or formal verification. No numerical output below proves an infinite-dimensional assertion. The priority for a referee is Sections 4–6 together with the finite residual inverse in V and compact-band argument in VII.

## Logical checkpoints

### 1. What must be contradicted?

Universal necessity would force zero free density whenever the integral diverges and the outgoing free field has the specified one-sided decay. A single admissible weight, star, finite degree and profile with a visible observation suffice. The construction works for every index outside a countable exceptional set and for all sufficiently large fixed even degrees. The true nonlinear solution is obtained only after the entire free profile is built.

### 2. Geometry and admissible actions

* With \(s=r^2\), the mass identity gives \(P''=-M/(2r^3)-3Y^N/2\). The derivative is positive after one more differentiation, including the limiting endpoints. The divided-difference average therefore gives strict uniform signs for both period partials.
* An outer endpoint below \(S-C/\sigma\) has a partner in \((2/\sigma,K/\sigma)\) by the period mesh. Choosing \(C\) after \(K\) keeps the binding energy positive even at the last outer chord. Only this first edge has to be chosen exactly before the central rounding. The residual inverse at a point uses a finite cover with strict slack. Reconstructing the cover for every nearby frequency would create an unjustified continuity step. The cover and working interval are instead frozen locally.
* Three distinct nearby periods have physical open pieces, pass \(a=0\), then reach \(b=S\) with \(a<0\) in the frequency-independent tube of VI. Only the \(m=0\) identities are continued there. The angular calculations never evaluate physical phase coordinates at negative squared radius.
* A possible error is missing boundedness at \(S\) from holomorphy on an open half disk. Section 2.1 bounds the kernel derivative and split forcing of the second-kind integral before taking Cauchy estimates. The regularity used is boundedness of all fixed Euler derivatives, without a uniform constant as frequency increases.

### 3. Moving-turn expansion

* At \(u=0\), \(D=p_1+P[a,S]\) has nonzero derivative in \(a\), so the three distinct periods give different \(D_*\) and \(\partial_D T\ne0\). The parameter \(j^2\) in the continued subtraction may be negative.
* The stellar expansion in \(x,x^\alpha\) follows from a contraction in two independent variables. The unknown test is handled separately with finite-order estimates. The finite part \(\mathfrak b(t)\) vanishes at integers. The calculation never divides by it at an integer.
* The off-level phase starts at the inner turn, so the lower limit in the time integral is \(z\). Replacing it by \(u\) would corrupt the separation into integer powers and the two-scale terms. The near-end estimates differentiate with \(u/z\) fixed. Full derivatives in this ratio are needed only below \(1/2\).
* The logarithm test distinguishes terms assembled exclusively from ordinary powers. Their phase contributions are polynomials times powers of \(\sqrt{z-u}\), which integrate directly. A positive multiple of the irrational exponent cannot turn into an integer after adding half integers. Very small denominators at high orders do not require a common bound, since each expansion is only through a fixed order.
* After subtracting known terms with remainder \(O_{\rm c}(x^L)\), freezing the scalar phase at \(T(D,0)/2\) costs a factor \(z^{1/2}\), and the inverse-turn displacement costs \(z\). Integration yields a Taylor part plus remainder below \(L+1\). Abel inversion loses half a power, giving a strict gain. Analyticity or convergence of the formal series of the unknown is never assumed.

### 4. Lowest offsets and the flat alternative

* First remove the two genuine tests using the coefficients at \(1,x^\alpha\). The sign of the second is fixed by \(\ddot s=2P'-4e\). Choosing a smallest half-integer offset is legitimate only after all finite numerical orders are established. Irrationality makes the powers distinct. Each coefficient comparison involves finite arithmetic.
* At a fractional leading index \(r\) the polynomial in the period series must start in degree \(r\), with the next degree missing by parity. Two slopes force (17). The \(r=1\) case uses the beta recurrence. For \(r\ge2\) the pole comparison shows nonidentity as a meromorphic function of the index. It gives a countable excluded set and does not show that the set is empty.
* An ordinary leading term produces a quadratic in \(c_1/D_*\) at three distinct values. Before the positive beta ratios the gap in its leading coefficient is \(j(j+1)/2\). No division by an individual first chord coefficient is necessary.
* Flatness alone does not imply zero. All regular coefficients vanish by the same lowest-offset argument. The constant coefficient is the actual integral with outer turn fixed at \(S\). Varying \(D\) there is analytic because the terminal segment can stay real. The collapsing chord then has \(|\partial_t K|\le C/t\) at fixed \(x\), and the averaged derivative has the same bound since \(\theta/(x+\theta(t-x))\le1/t\). Flatness absorbs this singularity in a weighted supremum. These are separate steps.

### 5. From a missing test to a physical solution

* The two signed longitude-four arcs require a zero of order at least two at the center. The second period test has derivative \(\sigma^2/2-2\) there. For the large frequencies under consideration this removes both directions. Only the two arcs and the period family need be tested.
* Zero annihilator is used with an actual finite residual inverse from V. Dense range alone would be insufficient. The outputs are solved on the entire enlarged interval with zero target outside the common annulus. The local observation uses the action Jacobian and Haar normalization of V.
* At zero the target \(\sigma^2u(s)\) meets VII's moment condition. Choose the large even degree for a bounded band after the high threshold has been fixed. The envelope is applied only after the lifting. This order prevents a change of degree at arbitrarily large frequency.
* The costs include the global phase \(C^1\) norm of the zero extensions, the supremum divided by binding energy to power \(k\), and an additional Gaussian factor as a lower bound on the costs. The first two permit summation at the vacuum, radial and circular limits and rescaling for positivity. The last makes the scalar time signal entire. The shell sums bound the sums over individual charts even when a chart meets more than one shell, by bounding a supremum by the sum of its restrictions.
* At time zero the integral of \(\sigma^2w\) is strictly positive. A true equilibrium force on a terminal half-line would force the entire signal to vanish. The choice of a harmonic with trivial proper rotation stabilizer uses the dimension of axial fixed subspaces. Inversion symmetry need not be broken. There is no claim that nonlinear evolution remains in one angular degree.
* The common-weight corollary requires an extra local uniformity check. Strict path geometry persists in the stellar parameter, while the inverse costs are controlled only on compact sets avoiding the countably many exceptional indices. Removing open covers of summable small powers of diameter makes the limsup have Hausdorff dimension zero. The proof for an individual star in Sections 1–8 does not require this corollary.

## Reproduction and finite falsification tests

Run `sh verify/reproduce.sh` from the supplement root. The checks used Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0 and mpmath 1.3.0, sequentially at reduced priority, with warnings treated as errors. The auxiliary [star solver](star.py) uses a central recurrence, a DOP853 integration to the first zero and divided differences with short-interval derivative quadrature. The example \(\alpha=4+\sqrt2/3\) serves only as numerical input.

| Check | Observation | Scope |
| --- | --- | --- |
| [Abel](abel.log) | Direct subtracted integrals agree with gamma finite parts to absolute error below \(10^{-36}\). Twofold inversion has error below \(10^{-34}\). | Five noninteger exponents |
| [Coefficients](coefficients.log) | Formal substitution recovers both weighted jets and \(j(j+1)/2\), preserves the second genuine test and checks pole witnesses through \(r=201\). | Exact polynomial arithmetic and finitely many rational pole tests |
| [Geometry](geometry.log) | At \(\sigma=2700\) the three occupied starting energies range from 0.00025955 to 0.00042733. Final continued inner turns range from −0.01563559 to −0.00962401. All three slopes differ. | Sampled points on a normalized star with \(S=29.053642504\) |
| [Period identities](hidden.log) | Both identities have absolute error below \(5\cdot10^{-7}\). Reversing the sign of the acceleration contribution fails the control on every chord at \(p=1\). | Time quadratures at \(p=1,3,7\) on four chords |
| [Collapse](collapse.log) | Over a factor of 64 in width, \(t\max|\partial_t K|\) varied between 171.18 and 185.71. A nonzero flat control has nonvanishing integrated values. | Fixed-\(x\) differences on seven shrinking chords, without a continuum enclosure |

The five logs reproduced exactly. The final three-pass build was clean, with 15 pages and no box diagnostics. Extracted PDF text agreed byte for byte. The page overview and the new nonlinear and scope pages were inspected visually. The source has 1,291 lines. Instructions to check the predecessor hashes are in [the handoff](../HANDOFF.md).

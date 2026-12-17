# Track B Positive | Oscillations, all-time control and recoil

17 December 2026 · Independent research draft · Mathematical review pending

**Rung 7 remains open.** The main positive result is a characterization of the fast variance by actual linear eigenmodes. The main obstruction is a pair of computer-assisted radial mode results for the unmodified polytrope. They give positive nonlinear variance on inverse-amplitude horizons. Their proof does not produce one confined orbit oscillating forever.

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Digests](PACKAGE.sha256)

## Proved in the draft

All results concern the three-dimensional attractive system, no point mass, \(1<k<7/2\). The launch is nonnegative classical, compact in a fixed box, of the stellar mass, and has zero first moment and momentum. We take sequences uniformly approaching the star. Let \(\mathfrak D\) be the nonnegative convex remainder plus exterior energy in (1). The scale \(\delta\downarrow0\) satisfies \(\mathfrak D(f_0)=O(\delta^2)\). The conclusions below are author claims with proofs and local checks, pending independent review.

| Claim | Precise reach | Location |
|---|---|---|
| Uniform cost and centering | All real times. In coordinates translated by a local mass center \(a\), the phase \(L^2\) and field errors are \(O(\delta)\). The center speed, mass and kinetic energy beyond a fixed larger radius are \(O(\delta^2)\). Inversion pins \(a=0\). | §2 |
| Uniform RAGE | Compact observation of a unitary group has a norm-convergent time-averaged Gram operator. It retains exactly the equal-frequency point blocks. The continuous subspace cannot carry an observable quasimode sequence. | Proposition 3.2 |
| Nonlinear variance | On every \(p_n+[0,S/\delta_n]\), after extracting the slow mean, the defect equals the sum of expected squared fields of nonzero eigenfrequency components. Zero defect follows if there is no such point spectrum. No late support ceiling. | Theorem 1.1, Lemma 4.1 |
| Arbitrary long intervals | The average residual from the instantaneous static response tends to zero on any diverging window, uniformly in its origin as \(\delta_n\to0\). Its mean square also tends to zero under the same spectral exclusion. | Corollary 4.3 |
| Signed correlation | A joint spectral cutoff for two commuting Hamiltonian flows cancels the fast contribution even within a degenerate eigenspace. The slow projected equation holds without a variance assumption. Zero initial projection implies zero slow path. | Lemma 4.2, §§4.1–4.2 |
| Uniform-error scale | For \(\|f_0-f_*\|_\infty\le\varepsilon\), the full centered phase and field errors are \(o(\sqrt\varepsilon)\) uniformly for \(|t|\le S/\sqrt\varepsilon\). The tagged initial exterior population retains its leading exterior energy on that horizon. | Theorem 1.2(1), §5 |
| Spectral tests | Equation (17) tests embedded and gap modes in every degree. The radial open-gap criterion is \(b_*>1\) in (18). Any radial gap mode has \(2\omega_0>\min\Omega_r\). | §6 |
| **Computer-assisted existence** | For \(1<k\le1+10^{-10}\) and \(1.01\le k\le1.01+10^{-10}\), there is a radial gap mode and \(2\omega_0\) lies inside the first orbital band. Includes \(k=1.01\). Requires the integer and Arb inequalities in §7. There is no interpolation between these two intervals. | [Certificate](verify/certificate.log) |
| Nonlinear persistence | An interior canonical launch of size \(O(\delta)\) in Cartesian \(C^1\), with unchanged stellar positive set, has zero slow mean and normalized integrated variance at least \(c\min(S,S_0)\) in lower limit on every fixed \([0,S]\) in slow time. A second construction is tangent to the exact mode, with \(O(\delta)\) uniform and \(o(1)\) Cartesian \(C^1\) errors. | Theorem 1.2(2), §8 |
| Conditional waveform | For the exactly tangent launch, absence of a radial point mode at \(2\omega_0\) gives uniform tracking of the linear sinusoid on the entire \(S/\delta\) interval. This extra exclusion is unproved for the two certified bands. | Proposition 8.1 |
| Permanent displacement | Smooth connected launches with an **initially unbound** component of mass \(m\) force the local center to move with signed speed at least \(c m\) for all future times. The complement of the escaping tag has exact limiting barycenter velocity \(-p_\infty/(M-m_g)\). | Theorem 1.3, §9 |
| Strictly bound launches | The first loss from \(E\le e_a\) to a higher fixed \(e_b<0\) takes at least \(c/[\delta(1+|\log\delta|)^{3/4}]\). This applies to every label and uses only the initial ceiling. | Proposition 10.1 |

These two sizes have different content. If a launch has uniform error of order \(\delta\), then \(\sqrt\delta\) is a larger normalization and \(1/\sqrt\delta\) a shorter horizon. The smallness result in §5 therefore coexists with §8. A formal tangent \(wq\) can fail to have bounded first derivative at the cutoff. This is why §8 distinguishes its two launches.

## Counterexample / obstruction

- Centering alone leaves infinitely many static responses. Equation (12) constructs them. The oscillatory space must also remove the invariant projection.
- A cosine with physical frequency \(\sqrt{\delta}\) multiplying a centered static solution has \(o(1)\) physical residual and positive slow variance. Small forcing alone does not imply compactness of the static part. Section 4 specifies sufficient residual and invariant-pairing hypotheses.
- The nearly radial packets in degrees 0, 1 and 2 have growing coherence times and vanishing fields. The degree-two frequency tends to zero. Losing phase compactness this way cannot sustain an order-one observable.
- Positive integrated variance from launch can be supplied by a fixed positive prefix in slow time. An arbitrarily late subinterval estimate requires further control. Resonance at the second harmonic permits radiation kinematically. It gives no nonzero coupling by itself.
- The recoil example destroys fixed-frame closeness on the \(1/m\) scale. A reflected pair of outgoing clouds can escape with the center fixed. Neither construction has a strictly bound launch. The tag complement may include further ejecta. No exact limiting velocity for the local center is claimed.

## FP diagnostic

The [radial scan](verify/spectral.log) assumes the radial-edge period is maximal, uses a 12-function space and finite quadrature, and samples the first ten dynamic corrections. At the finer resolution it gives the following values of the largest trial quotient at the assumed edge.

| \(k\) | Value |
|---:|---:|
| 1.01000000 | 1.35248033 |
| 1.24000000 | 1.00274196 |
| 1.24253548 | 1.00000741 |
| 1.24500000 | 0.99736744 |
| 1.50000000 | 0.79990903 |
| 2.00000000 | 0.64419769 |
| 2.50000000 | 0.59548527 |

The two resolutions differ by about \(3.4\times10^{-5}\) at the proposed threshold. These values do not fix its last digits, establish monotonicity in \(k\), or exclude modes. The [matrix and test-particle runs](verify/controls.log) test identities and broken alternatives. They do not simulate a self-consistent star.

## Rung 7 contract

| Required decision | Disposition |
|---|---|
| Original compact isotropic star, no central mass | Yes throughout. The variance reduction allows all degrees. The existence witness is radial. |
| Open set of 3D bound launches with a common all-time phase box | Open. The finite interval and small tail bounds do not control every label forever. |
| Convergence of the instantaneous field for one fixed launch modulo translations and rotations | Open. Small-amplitude limits and averaged norm bounds have different quantifiers. |
| One selected limiting shape and an equilibrium realizing it | Open. No limiting equilibrium selection or regularity follows. |
| Negative contract with connected positivity, one uniformly confined orbit and two separated sequences of times going to infinity modulo rigid motions | Open. The radial result varies the amplitude. The recoil class leaves every fixed box. |
| All-degree absence of nonzero point spectrum at \(3/2,2,5/2\) | Open, including embedded eigenvalues. Absence of a principal radial gap mode alone would not suffice. |
| Sharp \(k\) classification, second-harmonic radiation and \(O(\delta^{-2})\) damping | Open. The interval witness is local in \(k\). No Fermi golden rule is proved. |
| Slingshot across zero starting below a fixed \(e_a<0\) | Open. An interior-only perturbation is possible. Forcing the entire positive set below \(e_0-\eta\) at fixed \(\eta>0\) excludes arbitrary uniform closeness. |

## Independence

All inputs beyond ordinary analysis and classical VP are identified in the paper. The only specialized external stability result used is LMR (2012). Track A supplied the question, the orbit-average notation and context. The reductions used here are proved in full. No result from the parallel positive track, the perturbed-equilibrium work or an independent audit is an input. No external model or reviewer was contacted. No publication or submission decision is implied.


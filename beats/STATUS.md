# Forward XV · Two rotating quadrupoles in a compact star

13 December 2026 · Proposed manuscript proofs with author checks · Independent mathematical review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [SHA-256 manifest](verify/SHA256SUMS)

**The proposed advance is a failure of uniform inverse-time decay even in moving and rotating frames. Fixed-datum asymptotic force convergence remains open.**

## The claim

Fix any compact isotropic pure Lane–Emden star with \(1<k<7/2\) and no point mass. Use global spatial \(L^2\) for the gravitational force. Choose any single comparison field, even after seeing the trajectory. Translate and rotate it separately at each observation time. Theorem 1 gives classical solutions whose root mean square distance from that field on the final half of their observation interval is at least

\[
 b\,\frac{\sqrt{\log T}}{T},
 \qquad T=c\varepsilon^{-1}\log(1/\varepsilon).
\]

It also gives a lower bound on **every complete beat interval** within that horizon. There are at least a constant times \(\log(1/\varepsilon)\) such disjoint intervals for small enough amplitude. The comparison may be selected anew on each interval. Thus no common \(C/t\) bound with an amplitude-independent starting time holds in the indicated neighborhoods, even without multiplying that bound by the size of the perturbation. The same applies to powers 2 and 5/2.

The initial perturbations are smooth and supported strictly inside the star. The positive phase region is unchanged, mass and energy are the stellar ones and center, linear momentum and total angular momentum vanish. A third population cancels angular momentum. The phase region stays connected by classical transport. All occupied trajectories remain in a common compact negative stellar energy sublevel and change stellar energy by \(o(1)\) through \(T\). The support margin of the additive perturbations to the original edge can shrink with amplitude.

## Strength and limits

| Claim | Initial data | Late-interval lower bound up to a positive constant |
|---|---|---|
| Theorem 1 | For any prescribed finite \(d\ge1\), additive perturbations tending to zero in \(C^d\) | \(\sqrt{\log T}/T\) |
| Corollary 7 | For any fixed \(\gamma>0\), the relative \(C^1\) ball of radius \(\varepsilon^{1+\gamma}\) around the chosen examples, among nonnegative data supported on the closed occupied set. No symmetry or moment condition on this ball | \(\sqrt{\log T}/T\) |
| Corollary 8 | One family tending to zero in every fixed finite derivative norm | \(\sqrt{\log T/\log\log T}/T\) |
| Corollary 9 | Additive Gevrey perturbations of any fixed order above one, or small polynomial multipliers of the star tending to zero on every fixed complex ball | \(\sqrt{\log\log T}/T\) |

In the last row the polynomial is the perturbation of the multiplier from one. The stellar cutoff still limits regularity of the product. Corollary 9 uses an earlier project estimate from Forward XIII **only for its additional particle confinement assertion**. All field bounds and the particle bounds in Theorem 1 and Corollaries 7–8 include the required geometric arguments in this manuscript. Published inputs include global classical existence and the generalized Antonov inequality of Lemou, Méhats and Raphaël. There is no numerical premise, spectral exclusion or global precession sign assumption.

## How the field changes

Two self-consistent quadrupoles with different radial profiles rotate at different angular speeds. The force determines two traceless matrices. Their trace pairing oscillates like a cosine. Common rotation leaves that pairing unchanged, and small translations of the star have zero first variation under the two observations. One pattern alone would not give this argument.

Proposition 4 follows the nonlinear motion of orbital planes through slow time of order \(\delta^{-2}\) for relative wave size \(\delta\). The proof corrects both angular speeds and uses conservation on each sphere to control the remaining resonance. Proposition 6 transfers smooth solutions of the orbital-plane equation to the original self-gravitating dynamics for growing slow times under the explicit integral bound (18). These are prepared Cauchy data.

## Scope of the advance

Forward II and XIV overlap on the earlier moving-frame obstruction at fixed slow times. Forward III follows one pattern for logarithmic slow time, where a rotating comparison absorbs its leading signal. Forward X treats a different issue with one fixed datum and convergent pulses. Its same-datum rate violations do not give persistent force oscillation.

The family here varies with \(\varepsilon\). Neither a fixed ray nor a single nonzero datum observed forever is provided by this construction. The relative balls in Corollary 7 shrink. The comparison cannot deform arbitrarily in time. There is no exclusion of eventual decay with datum-dependent onset and constant. The method does not certify a maximum possible decay exponent or a priority claim.

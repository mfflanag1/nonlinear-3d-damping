# Frontier C · Shot 7 v2

18 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Audit](verify/AUDIT.md)

**Rung 7 remains open.** This is an analytic draft for independent review. It gives an exact stationary nonuniqueness construction, a stronger conditional selection theorem and a delayed echo obstruction for specified iterates. No computation enters a proof.

## Finding A from v1 to v2

The [Shot 7 review](../independent_audit_frontier_c_shot7_20261218/REVIEW_FRONTIER_C_SHOT7.md) concerns v1. This draft preserves all 34 results and 93 labeled equation numbers. In the table \(X=|\xi|\) and \(\nu\) denotes the dyadic speed called \(d_1\) in v1.

| Finding | v1 defect | v2 repair | Consequence |
|---|---|---|---|
| A1 · LRG · [Lemma 9, (5.4)](paper/main.tex#L785) | Lines 815–839 used a cubic width and the Schur exponent \(p+5/2\). | Rescale the energy support of length \(O(\nu^2)\). The width is \(\nu/X\) and the continuous norm is \(O(\nu^{p+3/2}/\sqrt X)\). Treat \(v\le 2/X\) by length. | The sampled sum for \(p=0,1\) costs \(O(X^{-1/2})\) in norm. |
| A2 · SG · [Lemma 9, (5.2)–(5.3)](paper/main.tex#L890) | Lines 853–879 summed the sampled inverse speed from \(1/X\) with the wrong power. | Split the observation at \(X/N\), use the primitive above it and start the sampled inverse speed at \(\max(X/N,1/X)\). The two leg endpoints cancel. The cutoff has variation at most two. | \(d_N=N^{-1/2}\) pays for the square root of the number of blocks. |
| A3 · SG · [Lemma 11, (5.13)](paper/main.tex#L1279) | Lines 1239–1250 used the same invalid sum after label differentiation. | On each time unit use disjoint frequency intervals and one frequency derivative. Apply the continuous bound to \(b,\tau b\), including the inverse speed singularity. | \(\lVert\nabla_\lambda q_i\rVert_2\lesssim D^{1/2}e_i\) with no extra logarithm. |
| FS-1 · [exact](verify/identities.py#L355) and [numerical](verify/falsify.py#L449) checks | Line 355 accepted \(5/2\) at \(p=0\) and rejected \(3/2\). The passage claim depended on the gaps. | Exact turn moments test both exponents and reject the cubic width. Eight new adversarial pairs include singular values, an uncancelled smoothing and a missing cutoff derivative. | The repaired analytic estimates support the conditional passage result below. The diagnostics are finite checks. |

One additional correction in Proposition 12 restores \(\sqrt L\) in the intermediate sum after (5.21). The resulting \(L^2\bar z\) term is already in (5.21). The two logarithm exponents remain \(47/13\) for summability and \(40/13\) for an actual crossing.

## What changed

**Full joint distribution.** For every compact isotropic reference of kinetic index \(1<k<7/2\), every phase \(C^1\) neighborhood contains a continuous arc of classical spherical equilibria with distinct fields. They have the reference mass, zero center and momentum, connected positivity and a common compact phase box. One can use a common enlarged box as the neighborhood shrinks. On each arc the pushforward of phase volume by positive height and \(j=|x\times v|\) is identical, as are mechanical energy and field norm. All integrable joint Casimirs agree. The leaf can vary with the neighborhood. There is no claim of equimeasurability with the reference star.

The action profiles differ only in a regular rectangle inside \(I(I+j)^2\le C\delta^2\). It is flat for the harmonic member. No flatness for the other members is assumed. [Theorem 20](paper/main.tex#L2165) uses an oscillator correction of identically zero spatial density to create a fold, moves both inverse branches equally at each height and \(j\), then solves Poisson with the changed action law. The energy derivative and a localized outer-turn test distinguish the solutions.

**The one-orbit restriction.** [Proposition 21 and Theorems 22–23](paper/main.tex#L2430) track the potentials actually visited on each late passage. Under the improved weighted cost, if all cluster pairs of comparison potential and action law belong to the constructed short arc, they reduce to a singleton. The arc passes even the global joint-height test with equality in Jensen. Its local variation runs into a strict sign from Poisson feedback. Under unweighted finite square cost, just one sorted limiting profile that retains the launch's full joint law forces the spherical launch itself to be stationary. Arbitrary weak limits need neither sorting nor equality of convex moments.

**Passage power.** Write \(X=L_nU\), \(L_n=(1-K_0*)^n\), and \(e_n=\|X\|_{\mathcal H}^2=\|L_nF\|_2^2/(4\pi)\), with the filter and initial size \(\delta\) of §1. [Theorem 1](paper/main.tex#L136) uses

\[
 \int_n^\infty(1+t)^{7/13}\log^b(2+t)e_n(t)\,dt<\infty,
 \qquad b>47/13 .
\]

Any pure power strictly above \(7/13\) suffices. This improves \(3/5\). With no geometric hypothesis, cumulative action differences are supported in the limiting critical union (5.28), inside a layer of label volume \(O(\delta^2\log(2/\delta))\). The late field diameter in \(\mathcal H\) is at most \(C\delta^{11/6}\). If the union contains no nontrivial action interval for almost every \(j\), there is selection. This includes uniform and spatial \(L^2\) force convergence and a unique stationary limit (3.4) of long spherical phase averages uniformly in starting time.

Under only \(e_n(t)\to0\), a fixed late gap above that diameter threshold costs at least

\[
 \int_s^t e_n(u)\,du\ \ge\
 c(1+t-s)^{-7/13}\log^{-40/13}(2+t-s).
\]

With the no-interval hypothesis this holds for every fixed positive gap. The charge is within the crossing. For a general gap without geometry the available power is one. The proof uses moving angular translations, the two legs of each orbit and transport of a differentiated observation. It assumes no late phase derivative bound.

**Spectral bridge.** [Theorem 32](paper/main.tex#L3288) places every integrable spherical real-frequency mode of (9.6) with finite field energy in the occupied \(L^2(p_*^{-1}dz)\) generator domain for \(k=3/2\) and \(2\le k<7/2\). Conversely weighted modes meet that integrable criterion. Thus a Hilbert-space exclusion in this precise class suffices for the radial inverse, including at \(3/2,2\). The paper gives no mode verdict from numerical enclosures.

**Delayed observation.** [Theorem 33](paper/main.tex#L3542) tests the fixed-star version of (9.1) on a specified ordered Poisson term. For each \(p\ge2\) there are a smooth real background input and one real \(C^1\) seed for which the term with \(p\) quadratic interactions has infinite delayed time square norm for every fixed finite delay and filter. The focused building blocks have bounded \(C^1\) input and output of size at least \(cT^{p-1}\) near \((p+1)T\). The potentials at the vertices are generated by the preceding phase density. The calculation uses free stellar transport between vertices. It leaves linear polarization, the other orderings, moving comparison potentials and nonlinear saturation to be controlled in the actual solution.

## Decision boundary

The [contract](../angle_time/notes/CONTRACT.md) fixes one star and requires a common future box, matched mass, centering and momentum, connected positivity and phase \(C^1\) smallness. The evolution estimates assume confinement. They neither prove it nor produce an open class of launches converging to an identified equilibrium. Unweighted square-cost selection, arbitrary critical continua under the weighted cost, and uniform or absorbable delayed observation for the actual evolution remain open. A negative witness requires two sequences tending to infinity on each individual arbitrarily small launch, retaining a positive absolute spatial \(L^2\) gap after independent optimization over rigid motions. The stationary arc and the ordered echo terms do not supply such a witness.

## Evidence

The [build record](verify/build.log) covers 53 pages, 34 numbered results and 93 labeled equations. The [162 exact checks](verify/identities.log) and [76 adversarial pairs](verify/falsify.log) are deterministic diagnostics. Run `sh verify/reproduce.sh --with-inputs` in this directory to check the [package](PACKAGE.sha256), read-only fingerprints, logs, final-pass warnings and PDF bytes. Omit the flag for standalone replay. The [milestone](milestone.json) stays local and pending. No registry was changed.

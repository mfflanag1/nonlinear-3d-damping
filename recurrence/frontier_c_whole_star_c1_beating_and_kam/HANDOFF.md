# 15C · Proof guide and reentry

19 December 2026 · [Scope and contract](STATUS.md) · [Manuscript](paper/main.pdf) · [Checks](verify/AUDIT.md)

## Read the quantifiers first

The longer result is [Theorem 7](paper/main.pdf#page=15), with the conclusions of [Theorem 1](paper/main.pdf#page=2) and the stronger comparison (5.2). Fix the star, then \(m\), all finite orders and the reference geometry before taking \(b\) small and \(\delta\downarrow0\). The contrast is \(\varepsilon=\delta^b\), the absolute quadrupole scale is \(\delta\varepsilon\), and slow time is \(\tau=\delta t\). The two rectangles are tuned separately for each launch, with distinct limiting speeds. No derivative is taken through the choice of rectangles. The pulse count on one launch is finite.

### Imported estimates

Use [main.tex](paper/main.tex) and the first part of [extension.tex](paper/extension.tex) with the sources pinned in [INPUTS.sha256](verify/INPUTS.sha256).

1. The static inverse, signed physical blocks, energy and Casimir bound, angular smoothing and individual work bound come from [10B](../frontier_c_alltime_negative_witness/paper/main.tex). Polarize the full occupied star before restricting either exterior factor to the active patches. Omitting the interior response changes the operator.
2. The finite polynomial \(B\), the angular conjugation, tangent columns and radial resonance chart use [11A](../frontier_c_arbitrary_order_beats_and_dipole/paper/main.tex). The axial variable is handled by conservation of the height distribution. The four tangent coefficients have a square-zero constant block. The sign splitting is on the other nonzero even orders after removing these four directions.
3. The detuned spectrum, covariant weak norms and truncated inversion use [13B](../frontier_c_high_order_beats_and_offplane_poisson/paper/beats.tex). Its [range test](../frontier_c_high_order_beats_and_offplane_poisson/paper/range.tex) supplies the dilation estimate at the equator and poles and the full stellar Gram factors. Their use below is on the actual evolving solution. No exact inverse for the time-dependent diagonal equation is imported.

## Two ways beyond seven

### Uniform graph estimate

In [extension.tex](paper/extension.tex), Sections 3–5, take \(\beta=1.998\) and \(K=c_*'\varepsilon^{-\beta}\). The original error \(\varepsilon^3 K^{-2}\) costs just \(6.996\) powers. Proposition 2 isolates the tail of \(X\) from the products in the graph by retaining the inverse gain near \(K\). For each shell at \(q\gtrsim K\), the relevant degrees are essentially at least \(q/\varepsilon\) up to a small power loss.

Lemma 3 estimates a time average of a radial factor squared over an interval of length \(r=\varepsilon^{1/40}\). After limiting longitude on the output, enlarge the input space **before** forming the adjoint product. This puts the two radial means on the same orbit label. A time sublevel estimate and integration by parts along dilation use only one label derivative of the sphere map. Polar caps are treated by a phase derivative. The mean gain \(63/4000\) leaves a margin \(7/4000\) above \(7.01\). The triangular primitive absorbs the oscillatory part. The commutator retains \(S_0+L+A\) and the projected orders of magnitude two.

### Energy integrated along the transverse solution

For the full \(7<m<10\) result use Sections 2, 3, the physical lift in Section 5, then [refined.tex](paper/refined.tex) and [kato.tex](paper/kato.tex). The short-time lemma and the triangular correction are unnecessary for this route.

* Put \(\omega=(10-m)/100\), \(\beta=2-\omega\), \(p_*=4\omega\), \(\kappa=1-2\omega\). Use eight fixed iterations and \(\lceil7/\omega\rceil\) further iterations. In Lemma 6 the high part of the penultimate iterate acts from angular \(H^2\) into \(L^2\). The estimate one step earlier uses four negative weights. This gives order \(4+3\beta\) for both the error after subtracting \(X_{\rm tail}\) and the products of \(C\) with \(X_{\rm tail}\).
* Lemma 8 pushes the free speed measure to temporal frequency. At fixed output longitude and fixed frequency only a strip of phase indices overlaps. Use Hilbert-space Parseval **before** paying for overlap. On a degree band \(L'\), retaining \(|D|\le\varepsilon^{1-\omega}L'\) narrows that strip further. A dyadic decomposition into disjoint input and output intervals converts the full square to the retarded integral at the cost of one logarithm. Keep the last triangles.
* Lemmas 9 and 10 first estimate orders above \(H_{\rm M}=\varepsilon^{-1-p_*}\), then above \(H=\varepsilon^{-1-\kappa}\). For the intermediate map restrict the input to \(H_{\rm M}\le |D|<D'\) with \(D'\asymp H\) and the degree to \(L'\ge\varepsilon^{\omega-1}D'\). A projection on the input cannot be estimated by deleting outputs. The source estimate also needs the upper longitude cutoff on the high output of the response. The product with the remaining low input gains \(42\omega\).
* If both orders are below \(H\), covariance and \(H/K\to0\) give a divisor comparable to \(|p|\) in the tail. Use two time primitives. Differentiate the projected homogeneous part once and keep the source undifferentiated. This includes orders \(\pm2\) without a free-density estimate there. In the moving metric \(1-C^2\) the uncancelled products have margin \(4+3\beta-m=97\omega\). Estimating the two factors separately would lose powers.
* On the longer interval \(S\le\varepsilon^{-10}\), the flow loss in the angular reduction is at most 42 powers, leaving a gain of 49 in the axial test. Absorb the prefactor of at most 28 powers. The physical comparison retains the full polynomial through (5.2), including its higher harmonics. The individual work error is \(O_b(\varepsilon^{10-m}\log^2(2/\delta))\) in the long-time term. Only after confinement is proved should the field be reduced to two rotating quadrupoles. The rotation-invariant norm of the two extracted coefficients tests the signal, and mass and zero center control translations.

## Two different obstructions

[Theorem 11](paper/resonance.tex) uses a phase line of size \(\varepsilon^{-2}\), a projected order two and a large opposite order. The axial speed near its maximum is \(m_0+u-(w')^2\). The critical density integral has exponent \(-2\gamma-1/2\). On successive narrowing strips, rapid oscillation in the second label makes the compressed directions and any fixed compact corrections negligible. A summable series puts all tests into one right side. Below \(\gamma=1/4\) sufficiency is only for the uncompressed axial problem. The singular test vectors have no asserted realization as forcing from a classical star.

[Sections 9 and 10](paper/gradient.tex) use a different perturbation, a small interior logarithmic cusp with a nonzero Newton signal. Near radial orbits put \(h^2=\delta\varepsilon\), \(\eta=\delta/h\). An odd fiber test recovers the angular projection against the orbit mean \(W\). An even test commuting with \(K+W\) measures its change in squared strength. The oscillatory test controls the fast corrections. The lower bound \(ch\eta/(\eta+e_h)\) uses the normalized spatial gradient error in \(L^6\) plus \(h\log(2/h)\). The [central logarithm calculation](../frontier_c_high_order_beats_and_offplane_poisson/paper/poisson.tex) ensures both mean quadrupoles can be nonzero on one low energy band. There is no uniform Hessian assumption at the center.

## What would change the decision

At \(m=10\) the mixed energy gain disappears in this proof. Even a higher angular exponent would require the physical block and work estimates at the matching contrast. An exact iteration must control the range of its own successive forcings, including compact corrections at small longitude and losses in regularity at radial motion. A uniform \(O(\delta)\) perturbation gradient on the radial band is incompatible with the tracked beat. A larger gradient is allowed by the contract. To decide C-NEG, prove confinement and a positive independently fitted gap along two unbounded sequences on **each fixed orbit**, or prove the required open-set convergence result. Rung 7 stays open.

Run `sh verify/reproduce.sh --with-inputs` here. The evidence receipt is pending and local only.

# Shot 12A · Proof guide and reentry

19 December 2026 · [Status](STATUS.md) · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · **Rung 7 OPEN**

## Start at the unresolved estimate

For the force problem read [pp. 19–23](paper/main.pdf#page=19). Fix a negative margin at launch, a common ceiling \(K\), then the averaging length and smallness threshold. Use a causal average \(P_t\) of the potential, \(Y_t=\partial_t P_t\), \(H_t=U-P_t\). Let \(I_t\) be the radial action of the true trajectory in that well, \(j\) its conserved angular momentum and \(dm_0=f(0,z)\,dz\). Until first contact with \(K\),
\[
 W_t=\dot I_t=(Y_t-\Pi_{P_t}Y_t-w H'_t)/\Omega_{P_t}.
\]
The formula holds for almost every label. The ceiling concerns the entire support, including points of height zero. It supplies a negative margin because the radial action diverges uniformly at zero energy for bounded \(j\).

**Target (8.9).** Prove that \(\sup_{t\ge s\ge s_0}\mathcal V(s,t)\) tends to zero as \(s_0\to\infty\) on a specified open class. The limit can be orbit dependent. The test is set to infinity at or after first contact. This convention includes the unresolved support barrier. There are two sources of information within the finite test.

1. The mass integral of the absolute **net** work on each path divided by \(1+t-s\) detects every bounded lag. The bound on actions takes care of long lags for this part. Translating in time gives conservation along almost every limiting trajectory. On a regular leg the derivative of \(Y-wH'\) vanishes almost everywhere on its occupied subset. Multiplication by \(w\) gives (8.8). A polynomial in \(w,j^2\) which vanishes on a set of positive area has all coefficients zero. This yields a stationary limiting force even for merely measurable occupied fibers. Where density vanishes, so does current.
2. Project both endpoint action laws to space in the same starting well \(P_s\). Vanishing of the difference means every pair of cluster wells solves the Poisson equation for a common action law. The fixed-law comparison forces equality. This allows several laws at one force. For uniqueness of the law in the long phase means, use the stronger test (8.3)–(8.4). The coefficient \(1/(1+t-s)\) on the derivative in the starting action preserves the bounded-lag test and lets that argument be discarded at large lags.

The available (8.10) gives at most \(C_Kd\sqrt{l(1+ld^{2/3})}\) by absolute Cauchy–Schwarz for lag \(l\ge1\). It is independent of the starting time. It gives no Cauchy tail and no supremum over individual labels. [Shot 11A, Theorem 14](../frontier_c_zero_lowband_and_binding/paper/main.tex) requires harmonic transfer on subpassages and stationary cluster pairs. Neither follows by applying Chebyshev to (8.10). A next estimate must track signed work and the support up to possible first exit. Keep any finite-lag argument separate from long-lag comparison of action laws. Merely proving that each translated limit has a constant force would still permit slow drift between them.

## Why the two small parameters matter

The phase radius is measured from the fixed pure star in Cartesian \(C^1\). The convex scale \(d\) charges exterior material at launch even where the stellar density vanishes. Lemma 1 identifies the loss exactly in order. A fixed negative margin alone still permits \(d\asymp\sqrt\delta\). For arbitrary fixed-box launches no all-future support assertion is plausible without an additional restriction, as [Shot 10A, Theorem 3](../frontier_c_selfconsistent_poisson_and_wall3/paper/main.tex) shows. The positive results use no assumption of a future box.

| Read-only source | Exact interface used here |
|---|---|
| [Paper 5A](../track_b_alltime/paper/main.tex), Theorem 1.1 and Corollary 4.3 | Joint \(o(d^2)\) time mean square relative to an instantaneous projected field, with convex cost \(O(d^2)\). Spherical symmetry fixes the center. The theorem alone cannot replace \(d\) by \(\delta\) for general launches. |
| [Slow drift v2](../track_b_slow_drift_v2/paper/main.tex), Theorem 10.1 | Spherical Casimirs lock the first-order projected trace. They do not prescribe a unique finite-amplitude equilibrium. |
| [Radial exclusion](../radial_embedded_exclusion/paper/main.tex), Theorem 1.1, and [Shot 7 v2](../frontier_c_delayed_echo_closure_v2/paper/main.tex), Proposition 31 and Theorem 32 | A real nonzero kernel yields an integrable radial mode, which belongs to the occupied weighted generator domain. The earlier computer-assisted radial theorem excludes it at \(3/2,2\). The static gap deals with zero. No nonspherical sector is required. |
| [Shot 10A](../frontier_c_selfconsistent_poisson_and_wall3/paper/main.tex), Lemma 1, Proposition 2 and Lemma 4, and [Shot 6](../frontier_c_harmonic_core_witness/paper/main.tex), Proposition 7 | Strict energy comparison, potential stability without a box, averaged enclosed mass before a stop and uniform speed. The global bound on velocity does not bound the radius. |
| [Angle–time](../angle_time/paper/main.tex), Theorems 7 and 10 and Lemma 11 | Confinement through \(c d^{-9/7}\log^{-4}(2/d)\) with launch margin. The arbitrary-origin signed mean and mean square in (5.4)–(5.5) use the force sign change described on p. 12. The orbit-mean approximation for varying wells is detailed on p. 7. |
| [Material levels](../angle_time/inputs/levels/main.tex), Theorems 1 and 2 | Physical prediction and linear scattering on \(dt=o(1)\), and the separated-profile bound for fixed relative thresholds. No uniform estimate as the threshold decreases is assumed. |

All these sources are provisional. The analytic implications in the paper may be read with the explicit spectral premise (1.4) if earlier computer assistance is excluded.

### Two different time estimates

* [Theorems 10–11](paper/main.pdf#page=12) first realize the linear static correction by a smoothed, mass-normalized energy law and a compact fixed-point map. Error in the potential is \(O(\delta^{3/2}+d^2)\) in \(C^1\) and energy. The normalized square-root launch directions form a compact family up to closure. The surface trace is \(O(d^{1/8})\) by exterior volume and price. Scattering therefore applies at moving times, giving \(o(d)\) at \(t\to\infty,\ dt\to0\).
* [Theorem 12](paper/main.pdf#page=14) keeps \(\delta\) even for a signed launch difference with exterior matter on a fixed negative band. In (6.6)–(6.7) perform Hardy integration before summing harmonics. Apply the causal inverse to the free and nonlinear signals. The secular part of the static force cancels in the corrected clock for the transported launch difference. This closes the current and energy bounds simultaneously. Stop every initial label in the band, including those at which the two transported summands cancel. The nonlinear error in \(L^2_t\mathcal H\) is \(O(\delta^2 T^2)\). At the endpoint \(T=c_a\delta^{-1/2}\) this is \(O(\delta)\). For pointwise \(o(\delta)\) use the strict condition \(\delta t^2\to0\).

For later intervals use [Theorem 13 and Proposition 14](paper/main.pdf#page=17). For example, a forward window of length \(d^{-b}\) has error at most \(d^{1+\alpha}\) on a set of starts of lower Banach density tending to one if \(b,\alpha>0\) and \(3\alpha+b<2/3\). At fixed \(d\), arbitrarily late isolated pulses are compatible with all these estimates.

## Rechecking the cost argument

1. [Pages 2–5](paper/main.pdf#page=2) flatten slow energies on a band of width \(O(\eta^2)\). The Abel correction adds fast particles crossing the center. Equation (2.4) cancels its angular integral using a second bump inaccessible inside the core. This keeps the potential change \(O(\eta^4)\) without a logarithm. The surface slope and slow derivatives impose the two parts of \(q=\min(1,4(k-1))\).
2. Use a **positive** tag with a constant plus a first sine harmonic. Normalize the combined mass once. The background alone has slightly less than \(M\). Its defect and the tag's energy above the bottom together control the full field by \(B=\sqrt\varepsilon\,\eta^4\) for every time. The direct tag has energy norm \(O(W)\), \(W=\varepsilon\eta^{11/2}\). These bounds do not assert perpetual confinement.
3. [Pages 7–9](paper/main.pdf#page=7) split at \(Q_n(T)=W^2T\). Above it the total lower bound holds already. Below it the low-frequency estimate gives \(X=\|U-P\|_{L^2_t\mathcal H}\lesssim B\). The mass-averaged scaled oscillator error is \(O(\sqrt{c_0})\), including exits. The localized resolvent at width \(\eta^2\) bounds the oscillatory background pairing. Choose \(H\) large, \(c_0\) small and finally \(\eta\) small. A lower bound on the actual tag is needed only on this second branch.
4. The optimized coherent signal budget is \(W^2T=c_0\varepsilon\eta^8\). For \(q=1\) it has order \(\delta^{10}\). The total upper bound at the same horizon is of order \(\delta^5\). Neither identifies the optimal infinite-time cost at the two stable indices. [Theorem 8](paper/main.pdf#page=10) gets the very different order \(\delta\) from an actual pure-star gap mode by testing twice with its resolvent. The gap premise comes from [Shot 4 v2](../frontier_c_fgr_and_crossing_v2/paper/main.tex), Theorem 1, for \(1<k\le1+10^{-4}\).

## Reproduce

Run `sh verify/reproduce.sh --with-inputs` in this directory. See [the build record](verify/build.log), [local manifest](PACKAGE.sha256) and [input manifest](verify/INPUTS.sha256). The [receipt](milestone.json) remains local and unfiled. The [contract](../angle_time/notes/CONTRACT.md) requires an actual forward result on an open set or the full confined same-orbit negative witness. Both remain open.

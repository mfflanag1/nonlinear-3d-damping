# Referee check of Section 7

**Verdict.** I found no gap in Theorem \(\ref{power}\) conditional on the preceding comparison formulas, twist, high-frequency estimate and sorting argument. In particular Section 7 needs no quantitative continuation from the central observation. The conclusion is existential in the exponent and applies to a fixed compact interior action set.

## 7.1. Initial potential and bootstrap

- The subtraction in \(A\) does remove invisible stationary data. If \(A=0\), the adjusted perturbing potential vanishes globally by the two collars and the vacuum formula. Then the initial law is invariant under its own flow. For \(A>0\), the Taylor error is proportional to \(|V^0|\) before division, which is essential when \(A\ll\delta\).
- I checked the sign and angular factor in the energy. With \(\mathcal X=L^2(r^2dr)\), \(\partial_t B_{Y'}=4\pi\int wY'\,dv\) cancels exactly the terms involving \(B_{Y'}+b\). The two densities in the coercivity comparison can differ by \(O(\delta)\) because \((U^0)'/r\) has a fixed positive minimum on the occupied box. Only \(Y'\) needs the weighted estimate. The unweighted error \(z\) may cross the weight cutoff.
- Near circular or radial degeneracy the turning amplitude is the Euclidean norm of \((q_1,\dot X/\sqrt8)\), giving a uniform derivative bound wherever nonzero. The planar solutions have Wronskian of magnitude \(j\). No uniform inverse Wronskian is needed, since the trace bound and bounded one-period matrix suffice for polynomial growth. Higher variations use the resulting bound on every intervening propagator. Thus the two absorptions, first for \(q\) and then for the flow derivatives, cost only powers of \(1+P\). The interior \(C^2\) estimate avoids differentiating \(G\) twice across the surface.

## 7.2. Whole-line observation

The changed normalization gives a uniform constant in place of the unit bound in the source estimate. This alters the error constant and leaves high-frequency absorption available. Schwartz sampling costs \(O(1+P)\). Analytic continuation applies to the time derivative on the central ball, so an unknown constant signal there is harmless.

The potentially dangerous frequency is zero. The crossing identity uses \(\sin(\nu T)=\nu(\sin(\nu T)/\nu)\) on the transform of \(\partial_t B_\infty\), yielding the equation for \(\partial_t^2 B_\infty\) up to a constant factor. No frequency distribution is divided by \(\nu\). After compact frequency cutoff the Abel kernels act boundedly on \(H^{-2}\), with scalar positive diagonal on the support. Boundedness removes a possible affine slope. The remaining constant field is ruled out by taking weak time averages and using zero orbital mean and coercivity. A weak limit need not inherit zero temporal mean.

## 7.3. Recovery at time zero

The combined numerator has a zero trace at resonance by \(H^1_u(L^2_d)\) continuity and square integrability of the quotient. Separate cancellation is unnecessary. The \(l^2\) tail bound followed by the undivided equation controls the \(\nu_n^2\) sum, so time evaluation costs only \(O(\sqrt{1+P})\) in norm. The \(l=0\) low modes incur at most the stated extra factor \(O(P)\).

The compactness estimate survives the moving Newton kernel kink. One \(u\) derivative moves a step in \(R\) through measure \(O(|\Delta u|)\). For a change \(b\) of evaluation point the squared divided-difference increment integrates to \(O(b^2)\) near the divisor and \(O(b^2\log(2/b))\) away. This suffices for every fractional order below one. Large \(|l|\) are uniformly nonresonant on the cutoff band. Consequently the inverse kernels converge in \(L^1_t\) in Hilbert–Schmidt norm, enough for finite-rank approximation against weak-star convergence without any rate in \(P\).

## 7.4. Detection

The shrinking energy collar yields global weak convergence by testing against fixed \(L^2\) functions. Compactness is used for the potential, whose spatial kernel is locally square integrable. The sign in the averaged transport equation agrees with \(B=-\partial_r V\). The small-\(j\) crossing patch lies in a fixed regular compact set for all large sequence indices. Its inner collar controls the orbital constants and its positive area detects the full radial norm. The remaining projected launch term has fixed compact interior support, completing the contradiction.

**Optional clarification.** After the averaged equation, explicitly restrict the inversion to an invariant \(E^0\) sublevel containing all supports. There \(\Pi^0\bar R=0\) by averaging that equation in angle, and the inverse on nonzero harmonics has multiplier \(1/(ilu^0)\) with \(u^0\) uniformly separated from zero. This makes clear why no estimate near escape energy is required.

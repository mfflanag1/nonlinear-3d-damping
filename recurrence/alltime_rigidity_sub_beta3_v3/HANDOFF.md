# Paper 4B v3 · Proof and revision guide

The [source](paper/main.tex) proves [Theorem 1](paper/main.pdf#page=1) under the same assumptions as v2. The [patch table](STATUS.md) maps the seven requests in the [v2 audit](../independent_audit_sub_beta3_v2_20261219/REVIEW_SUB_BETA3_V2.md) to the revised proof. That report applies only to v2. All 73 numbered labels retain their numbers.

## Notation in v3

| Role | Symbols and location |
|---|---|
| Field operator, geometric factors, differentiated product, dyadic block | \(\mathscr K_z\) in (3.3), \(\Gamma_\xi\) in (5.1), \(\mathscr M\) in (6.8), \(K\) in §9 |
| Label density, unit band, duration ratio | \(\mathfrak J=w/\Omega,\ \mathcal U_j=[j,j+1],\ J=T/W\) |
| Velocity, generic input, frequency shift, endpoint data, time thresholds | \(v,\ X,\ \vartheta,\ g(t'),\ v_s\) |
| Harmonic, depth, endpoint superscript | \(m\) in Lemma 6, \(j\) in the induction, \(t'\) in (8.1) and §9 |
| Reference time, diameter exponent, signed real parts | \(s,\ \mathfrak s,\ \pm\rho\) |
| Radius, narrow width, variable widths, pole position | \(r,\ r_\circ,\ r_m,\ i\) |
| Period and test duration | \(\mathscr T(R,z)\) in Lemma 2 and \(T\) in (4.1) |
| Displacement, smoothing lengths and marked position | \(h,\ h_m=d/\lvert m\rvert,\ h_D=L^{-200}/(TD),\ \ell_*\) |
| Local coordinate and averaging bump | \(\Phi_0\) in Lemma 2 and \(\phi\) in Lemmas 8 and 11 |
| Interval length, duration exponent, width exponent | \(\lambda,\ \lambda_T,\ \lambda_H\) |
| Euler's number, crossing coefficients, smoothed mean, initial derivative order | \(\mathrm e,\ e_m,\ e_{0,h_D},\ \delta_*\) |

## Proof route

1. [Lemmas 2–4](paper/main.pdf#page=3) construct the stationary projection and both signed resolvents. In (2.4) take the square norm at one time, on one orbit in one chart before taking the joint supremum. Freeze a chart exceeding half of the witness. In Lemma 4 the integration variable is the physical crossing radius, so changing an orbit never differentiates the continuous input.
2. [Lemmas 5–6](paper/main.pdf#page=8) offset the frequency loss from averaging and gain \(d^{1/4}\) on large harmonic changes. Both speeds cancel in the adjoint kernel. For (5.3) differentiate at fixed crossing radius before smoothing. The sine vanishes at each moving endpoint. During integration by parts the factor \(u\) or the primitive of the cosine removes the boundary term.
3. [§4](paper/main.pdf#page=9) proves continuity of the bootstrap quantities. Free rotation on unit intervals gives the fixed-angle estimate (4.9). In (4.13) take the square sum in the output band first. For the far field tail apply the unit-band inequality to the transform of the time-restricted product.
4. [Lemma 7](paper/main.pdf#page=15) uses a single active projection per history. When a time multiplier changes its interval, previously extracted coefficients keep their intervals. The next expansion uses the new interval on both factors. Each old pole copy contributes a separate choice. After the uniform extra-ratio estimates, fix all thresholds, take the frequency supremum at each index and only then the square sum. The [backward estimate](paper/main.pdf#page=18) makes the order explicit. At a marked index use the ordinary matrix on the suffix and the conjugated matrix on the prefix. This permits either empty product.
5. [§§7–8](paper/main.pdf#page=20) first smooth the observation against the instantaneous mean. The smoothing scale changes at \(T^{-1/2}\) and transfer stops near \(T^{-2/3}\). Distinguish the common-width inversion from the wide estimates. The reciprocal denominator differentiated in §8.2 yields (8.6). The bootstrap closes before the shear test.
6. [§9](paper/main.pdf#page=25) uses the same duration \(W=Td/(C_d K)\) on both disks. The shift changes every phase in the block by chord length at least \(\sqrt2\). The jump (9.7) involves both signs. The arc limit is taken at fixed width before estimating the real integral. Sum on the original orbit to obtain the contradiction to (2.4).

## Remaining scope

The unique cutoff balance in [§6](paper/main.pdf#page=20) has zero slack. The logarithmic margin in the number of steps cannot compensate a fixed loss in a diameter power. The theorem needs a fixed exterior gap, one-direction confinement and uniform gradient control. **General Dini gradients, bare \(C^1\), a connected stellar interior and Rung 7 remain OPEN.**

The [checks](verify/AUDIT.md) concern this package. Independent review of v3 is pending. The [receipt](milestone.json) preserves the provisional lane ID and base revision zero because the read-only inventory has no matching permanent lane. Reconcile before filing. No registry or publication action was taken.

# Author checks · Shot 9

This document records derivations and finite checks, with independent review pending. The [Shot 8 v2 report](../../independent_audit_frontier_c_shot8_v2_20261218/REVIEW_FRONTIER_C_SHOT8_V2.md) covers that predecessor. Its verdict does not carry over to this [manuscript](../paper/main.pdf). No numerical quantity or diagnostic success is an input to a proof. Rung 7 remains OPEN.

## What changed in the argument

The square and comparison arguments, the continuous and sampled speed estimates, the commutator, the translation modulus and the harmonic-core construction come from Shot 8 v2. The input check compares eight common passages byte for byte. The work proof here uses the exact action velocity including the low-frequency time derivative. The square-primitive correction, its comparison term and the capped triple product from the earlier proof are unnecessary for this pathwise estimate.

The [all-time shell handoff](../../alltime_rigidity_sub_beta3/HANDOFF.md) motivates separating the width of a frequency sample from the total width of a label patch. No shell inverse, Dini hypothesis, long-time phase derivative or numerical spectral result is used.

## Regular patches

1. On a unit, the time transform is sampled in disjoint intervals at each fixed label. The continuous leg estimate for an amplitude \(v^p\) uses energy support \(O(\nu^2)\), kernel width \(O(\nu/X)\) and a norm \(C\nu^{p+3/2}/\sqrt X\). One label derivative of the angle at fixed radius costs \(C/\nu\) after removing the harmonic. The remaining speed series has exponent \(1/2\). The sine kills the moving boundary terms. This part applies even in the absence of twist. The coarea estimate in Lemma 6 is used separately when there is a distinguished partial.
2. Only completed units move by the exact integral of \(\Omega_v\) between their base points. The derivative on a completed sum can be moved under the phase integral, leaving a translated suffix. The cross term uses the sign of one partial throughout the accepted block. The reciprocal derivative is smoothed inside its buffer. The logarithm from the translation modulus and the harmonic series produce one logarithm after taking a square root.
3. On a fixed family of paths every suffix, prefix and child has the same displacement majorant \(A\). An arbitrary sign used on a discarded contribution is transported along the true flow for that estimate. Within each unit the full smoothed derivative costs \(O(N)\). The sum of unit errors costs \(N e^2\). The spatial and angular tails each cost at most \(C\sqrt{R/N}\,e\). Paths exiting the regular patch have volume \(O(Re^2)\).
4. In (5.2) use \(|\Delta I|+|\Delta\theta|/r\). The two midpoint evaluation measures are dominated by phase volume. The first derivative of the free primitive in angle costs \(\sqrt D\), while the action derivative costs \(r\sqrt D\), apart from a common \(\ell_R e_H\). A common scale on the two coordinates would leave an extra power of \(r\) in the exceptional-volume estimate. This was corrected during the internal calculation. The independent test of the time tree in [falsify.py](falsify.py) distinguishes true and free angle at the midpoint.
5. With \(u^3=A e_L/(r^2D^2)\), both terms in (5.3) are \(D^{-1/6}(r A e_L)^{1/3}\). The level count contributes \((R/r)^{1/3}\). In the resulting inequality \(A\le C[\ell+Re+\ell^2(ReA)^{1/3}]\), dominance of the last term gives \(A\le C'\ell^3\sqrt{Re}\). Thus the endpoint threshold \(Re\le\ell^{-4}\) loses one logarithm in the accepted work.

### Rational LP ledger

The [exact script](identities.py) enumerates vertices using rational elimination. Lower bounds follow also from the individual inequalities, without a bounded search domain. The logarithmic objective is twice the crossing denominator exponent in the regular row.

| Balance | Required inequalities | Minimizer |
|---|---|---|
| \(N=R^n,\ u_{\rm spatial}=R^{-w},\ e=R^{-q}\) at \(r=R,D=1\) | \(1\le n\le q,\ 1\le w\le q\) | \(q=n=w=1\) |
| Work \(\ell^u e\) at \(e\le R^{-1}\ell^{-v}\) | \(u\ge1,\ 2u+v\ge6,\ v\ge0\) | \(3u+v=7\) at \(u=1,v=4\) |
| Bottom width \(R^{-a}\) in §6 | \(2a\ge1,\ 3a\le q,\ 3/2\le q,\ 1+a\le q\) | \(a=1/2,\ q=3/2\) |

These are constraints on the estimates as used. The separate lower construction in Theorem 18 is needed to test arbitrary repetitions of transport in a specified external class.

## Mixed derivative and the small-gradient patches

* Write \(D=(s-a)(c-s)\) and \(F=DQ\). At fixed interior \(s\), \(F_aF_c=\kappa D\) with \(\kappa<0\). Mixed differentiation of the integral with endpoints cut off gives the finite part after the moving boundary terms are included. Those terms carry no constant power. The affine interpolant also has zero finite part. The residual of the convex tangent inequality is pointwise nonnegative and zero at both endpoints. The chord defect of \(p^{5/2}\) has the opposite sign. Equality requires constant \(Q\).
* A one-sided mixed derivative bound on a patch controls the area of \(|\nabla T|\lesssim\sigma\) by slicing. For gradient regularity at an anchor, the input for the orbital law uses **that same** potential. The projected density is uniformly half-Hölder on annuli by translation of the inverse-square-root kernel. The \(\mathcal H\) error \(R^{-3/2}\) becomes \(R^{-1}\) in annular force, then \(R^{-1/2}\) in the period gradient. The smoothed gradient mask is held fixed until the next anchor.
* Write \(b_s=c\sigma/\ell_R\) for the side of each sampling square. There are \(O(\sigma/b_s^2)\) squares touching a level. When \(D\sigma\le1\) only boundedly many nodes occur in a square. Its sampled mass costs \(C b_s/(D\sigma)\). For \(D\sigma>1\) the averaging interval \(c'/(X\ell_R)\) fits. The very slow speeds in this case use the coarser mass bound \(C\ell_R/\sigma\), obtained by allowing all \(O(D)\) nodes. The amplitude used in the continuous speed estimate carries only a fixed patch cutoff.
* On each piece of length at most \(r\asymp R/D\) the bound in a level is \(C\sqrt{\ell_R/(D\sigma)}\,e_i\) in phase \(L^2\). Its \(L^1\) cost gains \(\sqrt\sigma\). The indirect derivative gains \(\sigma\) from \(\Omega_I\). The position error uses the angle derivative after projection. The four leading powers before the piece sum are \(rD,\ r\sqrt R,\ r^{3/2}\sqrt D,\ \sqrt r R^{1/4}\sqrt D\). The frequency mismatch uses angular \(L^1\), with the \(\sqrt{\ell_R}\) flight estimate. One log from level counting and a half from sampling cost \(\ell_R^{3/2}\), so each band uses at most \(\ell_R^2\). Summing bands gives \(\ell_R^3\).
* On a piece shorter than the nominal length the use of its own mean square still requires at least a fixed fraction of one unit. Equal subdivision ensures this. The entire interval below one uses the trivial bound.

## Time summation

For accepted root cost \(R^{-q}\ell_R^{-v}\) and work \(C\ell_R^u e\), the parent charge in (7.1) uses \(\ell_R^{u+v}\). Children of failing parents are summed at the scale of the parent. The two logarithmic powers must be kept separate.

| \(q,u,v\) | \(p\) | Crossing scale \(T^{1/(1+q)}\ell_T^{(u-v)/(q+1)}\) | Octave power on \(x^p\) | Strict \(b_0\) | \(d_0\) |
|---|---|---|---|---|---|
| \(1,1,4\) | \(4/3\) | \(T^{1/2}\ell_T^{-3/2}\) | \(7/3\) | \(4\) | \(7/2\) |
| \(3/2,3,0\) | \(5/4\) | \(T^{2/5}\ell_T^{6/5}\) | \(3\) | \(27/5\) | \(24/5\) |

The endpoint sequence \(x_i=i^{-(b_0+1)/2}(\log i)^{-1/p}\) separates square summability from the desired summability of the displayed majorant. It only tests the last sequence argument. For an actual crossing, exterior convolution tails are controlled by distance from the closer endpoint. Smallness on any fixed edge piece follows from decay, with no measured cost outside the interval on the final right hand side.

## What the geometry establishes

The normalized secant (8.4) freezes the law \(b_1\) along a straight segment in potentials. Its direct term is evaluated at \(P_2\). The compactness lemma uses the endpoint \(L^2\) bounds to control annular Hessians of interpolations. Center control uses oddness of the primitive kernel on a diameter. The maximum principle follows from concavity of \(s^{3/4}\) in (8.5), including an endpoint at zero.

For a pair in a limiting passage one must take the subpassage joining their visits, in either time order. A single intermediate field can be chosen separately at each label only after establishing the closed active support. The equal \(j\) marginal permits subtracting the circular step at every \(j\). Taking absolute values earlier could leave the full mass of one side. The coefficient in ordinary turns is \(a b(b^2-a^2)\). Short sweeps cost \(h_0^3\), and a crossing within a relative edge strip costs \(h_1^{3/2}\). At a zero inner radius the convention removes no inner interval. With ordinary trims and disputed radius \(r\lesssim h_1\), one must use the total signed density bound at that radius.

The signed test is exact up to uniform constants. The auxiliary bound on edge motion is sufficient only. Neither the example of a swept critical union nor the compatible height laws prove the existence of a nontrivial limiting set of one trajectory.

## Prescribed pulses and controls

The frequency cell advances by \(2\pi/K\) at each kick. For \(\rho=K^{-\epsilon}\) use a finite order \(M>2+1/(2\epsilon)\) independent of \(K\). The model is exactly area preserving in the scaled coordinate. The actual map in that coordinate need only be within \(O(K^{-1})\). The correction of the polynomial follows from area comparison on the local component of a shrinking disk before changing the parameter. The three error powers after \(\sqrt K\) steps are \(o(\rho^2)\). Total initial volume is of order \(\rho^2\) across order \(K\) cells. This calculation allows a varying weight and uses no source equation. A uniform \(q<1\) claim for all such weights would fail. The self-consistent case remains open.

## Replay scope

The [rational log](identities.log) contains 230 paired checks. It covers LP vertices and infeasible dual bounds, scaled transport, sampling, time and logarithm balances, secant interpolation, turn widths, the null operator and pulse powers. The [second log](falsify.log) contains 50 finite tests and 20 source mutation checks. Period differences recompute the full physical chord before comparison with a separate finite-part integral. Other tests exercise a discrete transport tree, moving critical sets, the circular subtraction, independent turn quadratures, the adjoint density identity away from its singularity and elliptic versus hyperbolic model maps. Finite values cannot certify the distributional identities, trace estimates, compactness, long-time stability, or sharpness for the nonlinear system. A missing-hypothesis string test is a document guard, with no logical implication beyond the tested text.

The [build log](build.log) records the local toolchain. A clean replay checks package and input digests, compares the two logs byte for byte, runs three serial TeX passes with shell escape disabled inside a private directory, checks numbering against the local ledger and compares the PDF bytes. The final pass requires zero warnings, unresolved references and box issues. Pages 2 and 16 were also inspected as rendered images. The [receipt](../milestone.json) is local, unfiled and pending review.

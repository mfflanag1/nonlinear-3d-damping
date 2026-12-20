# Reentry · Shot 11A v2

[Results](STATUS.md) · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** Keep the reference fixed, the initial phase \(C^1\) topology, mass matching, connected positivity, and one compact phase box common to the sequence and the whole future. Independent v2 review is pending. The [local receipt](milestone.json) is pending and unfiled.

## 1. A signed reaction that remains to be controlled

Read [Section 2](paper/main.pdf#page=2) with [Shot 9, Theorem 18](../frontier_c_sub_half_passage/paper/main.tex) and [Shot 10A, Section 4](../frontier_c_selfconsistent_poisson_and_wall3/paper/main.tex). Differentiate the moment of inertia twice, eliminate the kinetic term with the conserved energy and use a spatial test equal to \(r^2\) only on the common ball. A mean-zero time test below the pulse band removes the arbitrary constant exactly. The Fourier transform of the squared field norm is positive in real part near zero. This argument survives time truncation to a fraction of the spacing and works for vector-valued Schwartz profiles.

For a separable profile the linear projection vanishes only when the spatial factor is orthogonal to both the static potential and the inertia test in the field norm. This exception is real. Two bumps outside the working orbits impose the conditions without changing their impulse. A third spatial direction with zero inertia moment solves the remaining scalar quadratic equation. It has no force on the chosen patch. In the interaction variables center the incoming and outgoing angles using their respective frequencies. The weighted time moments of the Schwartz tails are uniformly small even with \(\lfloor\sqrt K\rfloor\) pulses.

A productive next test is an equation for the complementary particles with the additional action multiplier \(\phi_I/\Omega\) in (2.4). A bound on ordinary signed work, even at quadratic precision, leaves (2.6) available. The constructed flux satisfies continuity. There is no demonstration that one advected phase density realizes it. Arbitrary transported signs can still move coherently in that prescribed field. The general self-consistent half-power question survives.

## 2. Two different binding questions

[Theorem 3](paper/main.pdf#page=5) preserves the entire initial density by adding and removing velocity-reversed packets. On \(0.35\le g_*t/v_0\le0.45\) the shifted packets satisfy \(r_-<r_b<r_+\), so just the subtracted packet lies inside the probe. For the rest of the outward flight the paired packet contribution is nonnegative. The surface test follows a zero-height boundary label to its radial turn and only then uses continuous dependence to recover open positive mass. The error from transporting the background is \(O(\lambda t)\) in mass by integration of the radial force over the stellar ball. Over a surface arc of length \(O(s)\) and time \(O(\sqrt{s})\) it costs \(O(\lambda s^{3/2})\) against a gain \(c\lambda s\). Fix the collar before decreasing amplitude. No argument iterates this small gain to the escape threshold.

For the all-future box, [Section 4](paper/main.pdf#page=6) chooses \(H=L_nU\) itself. The complementary smooth average can have signs. Only the positive long comparison used inside the preceding low-frequency proof requires the central mass lower bound. The shift in the annular trace has absolute total coefficient bounded in terms of \(n\). Stay inside the stopped interval when applying that estimate.

* The moving weight is sharp for the dyadic calculation in the sense that \(s^{-2/5}W_{ik}^{-3/5}\) loses its radial power exactly. The summable central work below \(s_i\) is \(O(\tau^2)\). Fix \(\tau\) before the input threshold. A strict improvement in the measurement at fixed radius need not change its worst power near the moving radius.
* The frozen integral (4.9) is an independent observation of a field on short autonomous flights. It includes the low derivative \(Y\) and the signed force work. Smallness of its absolute time integral after averaging is a strong extra assumption. The proof follows the actual particle only to bound the quadratic comparison error. An implication from square cost to signed cancellation cannot be assumed.
* The shrinking rearrangement in [Proposition 7](paper/main.pdf#page=11) preserves every distribution of heights on every angular slice. Each particle spends \(O(s)\) time near radius \(s\), but the packet can still focus during one visit. The logarithm in the full root cost comes from integrating \(1/r\) on individual paths and then averaging \(|\log j|\). The obstruction to a power better than \(2/3\) allows large snapshot derivatives. For \(C^1\)-small snapshots the obstruction proved is to powers larger than \(3/4\).

A possible next step is an estimate on the number of refocusing visits at the radii \(s_i\), using the same advected particles across many windows. The one-visit estimate cannot exclude this scenario. Controlling the measure of a set of labels reaching a shell leaves the support question open.

## 3. Three separate bounds reach the new horizon

Read [Section 5](paper/main.pdf#page=12) after [Shot 10A, Sections 6–7](../frontier_c_selfconsistent_poisson_and_wall3/paper/main.tex). Enlarge the plateau multiple before shrinking the core, then keep the normalized equilibrium fixed. The seed must be below an energy sublevel strictly contained in the harmonic ball. A buffer to the upper edge of the plateau is needed even where the equilibrium derivative is zero.

1. The unconditional prefix bound gives \(G_s=O(\varepsilon(1+s))\). Use the enclosed-mass estimate \(r^{-1/2}G_s\) inside the work integral. The high shell gives integrable residence and the work is \(O(\varepsilon(1+s)^2)\). Run this argument backwards across the plateau buffer as well. Otherwise there is no first-harmonic separation for the nonlinear error.
2. The *difference of squared turn gaps* is Lipschitz in energy at fixed angular momentum. Divide by the current gap before taking the one-third power. Its inverse first power is integrable against the turn Jacobian. The primitive subtraction then costs \(D_b^{2/3}\). On the small-cost bootstrap this costs \(O(\varepsilon^{4/3}T^{2/3})\).
3. Differentiate \(Z(X_\tau)\) at fixed periodic phase first. The secular derivative has factor \(\tau w\Omega_E\). Only the radial velocity derivative occurs. A strip of width \(u\) has \(w^2\)-weighted velocity volume \(O(u)\), including at the center by using fixed \(l=j^2\), with \(l\lesssim r^2\). After frequency testing, Cauchy–Schwarz first in velocity gives a lag factor \(O(T^{3/2})\). The paired nonlinear error is \(O(\varepsilon^2T^3)\) against a signal of order \(\varepsilon T\).

The common condition is \(\varepsilon T^2\) small. A further advance needs a joint improvement of support, static projection and resonant control. A lower bound at a growing finite horizon gives no divergent nonlinear series at fixed amplitude.

## 4. Weak limits and moving harmonic edges

Read [Section 6](paper/main.pdf#page=17). The useful tests have derivative \(a_0(r)u'_Q(r)\), where \(u_Q=r^3Q'\) and \(Q\) is the observing field. Subtract the circular value at each conserved \(j\). The averaged acceleration vanishes, so the remainder on a short sweep is quadratic in width without a third derivative of the potential. For an interval test the two jumps cost an extra factor of width in the range of \(j^2\). The resulting fourth power controls integrated force on every subinterval. It does not imply uniform smallness of a normalized peak.

At a residual base the affine condition persists on compact subsets of each genuine harmonic component. A weak limit can jump at an endpoint. The single-core result avoids taking an endpoint trace by using a positive exterior inverse and the energy of the stationary pairs. It requires the stated monotonicity and radial gap for the limiting law. For the arc statement use countably many scalar derivatives in the force variable. Metric absolute continuity alone does not provide a norm derivative.

The remaining regime includes changes carried by long sweeps near arbitrarily flat sets and unit peaks with weak limit zero. Showing a field singleton under harmonic transfer would still leave the identification of the mean law. The critical-union alternative at the half power supplies no harmonic transfer by itself.


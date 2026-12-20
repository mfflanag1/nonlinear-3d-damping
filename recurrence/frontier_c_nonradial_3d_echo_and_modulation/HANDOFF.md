# 17C · Proof guide and open estimates

19 December 2026 · [Scope and rates](STATUS.md) · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md)

**Rung 7 remains open.** These are proposed analytic results. No diagnostic supplies a bound in a proof. The manuscript needs independent mathematical review. Do not infer a mode certificate, an unconditional future box or submission approval from reproducibility.

## Where to start

* For the original unrestricted projection question read [Section 2](paper/jeans.tex) and [Section 8](paper/moving.tex) together. The first constructs a finite retraction and shows why it cannot freeze every invariant direction. The second evolves the full mean in a limiting equation. The order-\(\delta\) change of shape for a pure quadrupole uses a nonzero orbital mean.
* For rate counterexamples with zero orbital mean read [Section 5](paper/cascade.tex) with its [nonlinear estimate](paper/strongerr.tex). Every wave is part of the initial datum. The larger norm of later windows survives comparison with the complete linear solution and a common quiet observation.
* For the damping statements use [Section 6](paper/general.tex) for an arbitrary fixed smooth mean-free direction and [Section 7](paper/long.tex) for selected packets. The table on [p. 36](paper/main.pdf#page=36) lists the different norms and horizons.

## Premises and conventions

At \(k=2\) write \(E=|v|^2/2+U_*\), \(p=-\varphi'(E)\), \(D=\{\cdot,E\}\). The occupied eigenvalue premise excludes nonzero real \(\xi\) in \((D-i\xi)b=-pD U_b\) in the free generator domain of \(L^2(p^{-1}dz)\), with zero exterior extension, in all angular degrees. The release on [real frequency response](../general_k_analytic_stability_v2/paper/main.tex) and [16D](../frontier_c_nonradial_3d_damping_k2/STATUS.md) supply provisional fixed-star geometry and linear facts. In particular use the full response before projecting out dipole translations. The finite prescribed-field construction and coefficient expansion of 16D enter the packet test. [16A](../frontier_c_echo_cancellation_vs_cascade/STATUS.md) supplies the earlier radial comparison and time decomposition. The present estimates keep both fast indices. [15A](../frontier_c_modulated_well_global_damping/STATUS.md) is the spherical calibration comparison. Use the exact versions in [INPUTS.sha256](verify/INPUTS.sha256).

Use \(\mathcal H=\dot H^1_x\) with gradient norm divided by \(\sqrt{4\pi}\). The second force norm adds the gradient supremum. The spacetime norm \(X(I)\) is \(L^2(I;\mathcal H)\). The mean \(\Pi\) acts on phase functions, at fixed \((E,J,\omega)\), with \(J=|x\times v|\). Spatial degree is the degree under simultaneous rotations for phase functions and ordinary spatial rotations for potentials. The angular index \(j\) of a lifted spatial function is the orbital azimuth. It can differ from the spatial degree and the magnetic order.

## Projection and obstruction

1. Fix one axis and finitely many independent tests of \(E_P,L_e\), including the constant. Include enough energy tests for the static Schur complement to have a gap on even potentials. The energy-only gap follows by the radial shell identity and the differentiated Poisson equation. The IFT solves for both moments and potential, including mass. A separate scaling calculation verifies nonzero degree two when one prescribes a coefficient of \(L_e^2\).
2. Freeze the tests in differentiating their moments. Both the reference law in the current potential and the tests commute with the frozen Hamiltonian. The remaining terms contain the residual force times the phase error. An assumed integrable force bound before the two first contacts gives an \(O(\delta)\) change in the defining energy on every path. The improved height then gives the quadratic tail of the limit in Corollary 2.
3. For \(Q(\omega)=\omega_1^2-\omega_2^2\), put \(A=aQ+J\omega_3 d\). The linear tangent with invariant part \(pA\) has potential \(V_A\) and phase \(p(A-(1-\Pi)V_A)\). Testing a putative stationary curve against regular invariants leaves a nonzero torque. The same calculation for a slow weak limit excludes one static potential even when it depends on the datum. In the moving-axis argument take fixed physical time first. A half-turn controls translations. Degree two has a fixed positive angle from every zonal line. A vanishing field contradicts the invariant mean of the linear Cesàro limit.

## Estimates that carry the delay

* [Lemma 4](paper/slices.tex) uses unweighted volume even on the enlarged negative band. For a spatial dyadic input \(N\) the free potential estimate gains \(N^{-1}\) up to logarithms. For high fast indices the angular derivative gains an unspecified power. Control the exceptional circular resonances in the sum over radial indices before discarding the small-momentum region. In the regular part the numerator in (3.7) is a linear combination of \(1,r^2,U_*(r)\). Its sublevel estimate and the mixed-derivative argument give an operator bound on a resonant line.
* [Proposition 5](paper/rough.tex) differentiates the free return at fixed elapsed time. At small \(J\) differentiate the rotation exponential in the vector \(x\times v\). The perpendicular term gives an integral over frequency shifts. The parallel starting coefficient must remain in (4.3) near the center. For the mean distinguish the compact patch bound (4.4) from the whole-band estimate (4.5).
* [Lemma 7](paper/strongerr.tex) is the place to audit the endpoint scale. Fix \(u_0>0\) small relative to the rough gain \(\lambda_0\), also below \(1/200\) for Section 7. At each spatial frequency \(N\le T^{5/4}\) use intervals of length \(T^{1-u_0}N^{-1/2}\). Above \(T^{3u_0}\), pay for the local field with (5.11), including the invariant contribution. Below it, sum by Cauchy–Schwarz using the total field norm. A single partition would lose the savings in (5.12).

## Checking the echo chain

For fixed \(d\ge2\), \(\ell\ge1\) choose small regular eccentric tori near the center. Fix \(\kappa\ge1\), then let \(L\) grow with \(M=L^\eta\), \(\varepsilon=\kappa/L\) and \(b=\tau\varepsilon L^{-h}\) for a fixed \(0<\tau\le1\). The phase law is
\[
 f_*+\varepsilon S(M)u+bS(-L)v_d+e_L .
\]
The correction enforces dipole moments and is rapidly small. The free fields of the two profiles decay in both time directions. Their phases at launch have opposite time shifts.

* The output times are \(t_j=(dL+jM)/(d-j)\), \(0\le j<d\). The raising sign would give an earlier time. Nonparallel indices have oscillation tangent to the output resonance line. Use strong \(X\) convergence to iterate the bounded operator. The weighted inverse cost is exponential in fixed \(\kappa\), so the lower threshold of \(L\) depends on it.
* For the azimuthal transfer the visible lowest degrees are \((d-j)\ell\). All higher permitted degrees enter the positive angular matrices of Lemma 8. For two degree-two launches use fast radial indices \((1,0),(d,0)\). The degree-two diagonal of multiplication by \(P_2\) is \(2/7\).
* The response on a radial slice need not be positive. Lemma 9 isolates a common operator of singular-value order \(j^{-3}\) after both energy identifications. Changing spatial degree or inserting the compact correction to the multiplier gives \(o(j^{-3})\). Vary the old amplitude, retaining the direct derivative in (5.20). A finite polynomial argument produces one amplitude for all windows.
* For the \(H^s\) endpoint take \(h=s(1-\eta)\), with \(\eta\) sufficiently small. Use \(s=1\) also for \(C^1\). The last-to-quiet ratio in the proposed inequality forces a bound on \(\tau\kappa^{d-1}\). Set \(\tau=\kappa^{-(d-1)/2}\) and let \(\kappa\) increase before choosing \(L\). The fraction of the norm in higher degrees can vanish. Exact degree one has only the strict obstruction because a visible dipole input has orbital azimuth of absolute value one.

## Checking the damping intervals

[Theorem 11](paper/general.tex) needs neither a prescribed future field nor a selected packet. Its leading mean must vanish on the occupied star. The phase estimate up to box contact uses energy and the full family of height Casimirs. A translated linear limit is excluded by exact centering. The field gain uses a time-weighted free estimate, the Hölder modulus of the centered multiplier and the rough operator bound. The exponents are existential.

[Proposition 12](paper/long.tex) inserts the weight \(\exp(-M_0\sqrt{\delta t})\) and treats the invariant output separately. On a short delay of length \(l\) at age \(A\), a surviving proportional ray needs fast index at least a constant times \(A/l\). Its two traces gain powers \(1/2\) and \(3/2\). The sum of the resulting squared delay ratio costs \(O(M_0^{-2})\). This is the source of the second logarithm.

For [Theorem 13](paper/main.pdf#page=29) the finite auxiliary comparison ends at \(L_0=(A_0\log(1/\delta))^2\). Test (L) bounds only the invariant part of the error against two calculated coefficients. In the late phase proof take \(b'=\delta^2\) for (L), \(b'=\sqrt T\delta^4\) for the cubic test, and \(b'=\sqrt T\delta^2\) for the unrestricted quadratic radius. In the last case \(T=\delta^{-\rho}\), \(\rho\le4/5+u_0/64\), gives \(b'\le T^{-2+u_0/10}\). The late force is bounded by \(T^{1/3+3u_0/2}b'\) up to logarithms. The longer time for selected directions leaves open the same estimate for a generic smooth zero-mean direction.

## Slow limit and a fixed change of shape

[Theorem 14](paper/moving.tex) uses the full distribution \(a=\Pi g\) in unweighted label measure. The potential \(\mathcal V a\) solves the linear static problem including polarization. The limiting law satisfies \(\partial_\tau a+[a,\Pi\mathcal V a]=0\). It need not parametrize exact equilibria of the original equation.

1. Define a center by cut-off position moments. The conserved excess after adding the squared field error controls phase \(L^2\), tail mass and tail kinetic energy. A tail outside a fixed slack band costs \(O(\delta^{5/3})\) in the force norm. This suffices even if its spatial diameter is large.
2. On physical blocks of length \(\delta^{-1/5}\), subtract the stationary linear state associated to the mean at the left edge. Sum the squared errors in slow time. A compact operator applied to the weakly equicontinuous means yields strong force convergence. The complement pairing cancels by skew symmetry.
3. Renormalization in angular charts conserves the labelwise squared norm. Compact regular labels then suffice. The two spherical averages and one Poisson inversion give (8.5). The angular gradient of the velocity has logarithmic growth in the angular \(H^1\) norm. This permits continuation and uniqueness on arbitrary fixed slow intervals.
4. For the pure quadrupole part of Corollary 15, use a first zonal patch and a second tilted component. A reverse Abel argument places the second population on an orbit extending past the first while still seeing its polarization. The degree-four part of the second slow derivative is detected outside the radial range of the first. Translation of the leading spherical well contributes only degree one to first order.

## Open questions

An all-time result would need either the common box and infinitely many separated observations on a single small orbit, or convergence to an identified equilibrium on an open set. The stopped criterion has no verification on such an open set. The two-window slow limit permits arbitrarily long fixed slow intervals only before taking \(\delta\) to zero. The finite echoes use delay-dependent seeds. The exact dipole endpoints, removal of the static mean test at the longer horizon, and control of individual labels in the slow limit are separate open issues.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

The local [milestone](milestone.json) is unfiled. The proofs depend on the stated analytic inputs. Independent mathematical review is pending. Reproduction checks the artifacts and finite diagnostics only.

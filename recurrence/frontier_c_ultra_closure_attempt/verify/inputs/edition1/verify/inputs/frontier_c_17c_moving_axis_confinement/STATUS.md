# 19D · Confinement and changes of shape for stellar quadrupoles

19 December 2026 · Local analytic draft · **Rung 7 remains open.**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Source pins](verify/INPUTS.sha256) · [Inventory](PACKAGE.sha256)

For the isolated attractive Vlasov–Poisson equation in three dimensions, fix any pure compact Lane–Emden star with \(1<k<7/2\), in particular \(k=2\). The paper proposes two finite confinement theorems and a fitted force separation on the true nonlinear orbit. Neither theorem assumes the absence of radial or nonradial point modes. The proofs use provisional analytic project inputs. Independent mathematical review is pending. There is no compensating force or added component.

**Correction to the premise about 17C.** Its [framework](../frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex) assumes occupied mode exclusion in every degree. Its [Theorem 14 and Corollary 15](../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex) invoke those inputs. The earlier torque and moving-axis arguments in its [Section 2](../frontier_c_nonradial_3d_echo_and_modulation/paper/jeans.tex) are separate. Here the proof for the fixed raw quadrupole uses signed averaging and symmetry, with no assumption that the fast variance vanishes.

## What holds for the launches

Write \(\delta\) for the phase height scale and \(\tau=\delta t\) for slow time. Both perturbations have exactly degree two under simultaneous rotation of position and velocity. The stellar positive set is unchanged at launch. The center, momentum and total angular momentum vanish, and the mass equals that of the star. The perturbations can be smooth and compactly supported in the interior. The star retains its natural boundary regularity.

| Launch | All support labels in one box | Force observation |
|---|---|---|
| [Theorem 1](paper/main.pdf#page=2), prepared quadrupole including the regularized linear stationary polarization | Through \(\tau\le c\log(1/\delta)\), the stellar energy of each label changes by at most \(C\delta^b\), some \(b>0\) | Instantaneous force error at most \(C\delta^{1+b}\) in spatial \(L^2\) relative to the star plus the autonomous slow field. Every pair in two specified slow windows has fitted gap at least \(c_S\delta\). |
| [Theorem 2](paper/main.pdf#page=2), fixed mean alone as in the 17C pure quadrupole construction | Through some \(S_\delta\to\infty\) in slow time, energy and squared angular momentum magnitude each change by \(o(1)\) uniformly. No rate. | [Theorem 3 and Proposition 11](paper/main.pdf#page=18) give gap at least \(c_S\delta\) for a positive fraction of pairs in any sufficiently long physical subwindows of two specified slow windows. No pointwise force expansion for this family. |

The fixed perturbation is \(f_*+\delta w A_0\) with \(w=-f_*'(E)\) and \(A_0=a_1(s)(n_3^2-1/3)+a_2(s)(n_1^2-n_2^2)\), on two regular label patches. Its phase \(C^1\) distance is \(O(\delta)\). The prepared perturbation has the same limiting orbital mean but its cutoff depends on amplitude. It tends to the star in phase \(C^1\) with no claim of a uniform derivative bound after dividing by \(\delta\). In both cases the fitted windows can be chosen inside any fixed \(0<\tau<S\). Translations and rotations can be chosen afresh at each time. The perturbation may depend on \(\delta\) only in the prepared case apart from its amplitude.

[The unprepared confinement proof](paper/particle.tex) covers more generally compact nonnegative classical launches of matched mass, invariant under simultaneous inversion, tending uniformly to the star, initially supported in \(E\le e_0\) and with quadratic convex cost \(\mathfrak D(f_\delta(0))=O(\delta^2)\). The [end of Section 6](paper/barrier.tex) also allows initial support in \(E\le e_0+o(1)\) with the same quadratic cost and other hypotheses. The proof uses the [analytic upper bounds on degrees and frequencies](../general_k_analytic_stability_v2/paper/main.tex) and the small-frequency bound for the fixed star. Every mode in the remaining band is allowed. A finite number of possible orbital indices suffices even if the admissible temporal frequencies accumulate. No numerical mode certificate enters.

## What the fitted observation leaves open

The gap rules out a relative error tending uniformly to zero on these windows to one orbit of any stationary template, including triaxial ones. For each fixed launch, the windows end. The lower bound itself shrinks along the small-amplitude family.

If future confinement were proved for a fixed launch with the specified half-turn symmetries, vanishing late fitted diameter would imply actual convergence of its force in the original frame. Compactness would yield a stationary weak representative by late averaging. [Theorem 4 and Section 8](paper/competitor.tex) construct exact spherical and axisymmetric equilibria with the same energy, mass, first moments and spin as each launch and all convex height inequalities of a weak limit. For the fixed smooth mean and for the smoothed prepared launch, [Section 8.3](paper/competitor.tex) gives a stronger obstruction. A continuum of **exactly equimeasurable** axisymmetric equilibria has the same conserved energy and moments. Their degree-two fields have size comparable to \(\delta\) and the shapes remain distinct after rigid fits. Even preserving every height Casimir leaves these candidates. The argument supplies no orbit approaching a competitor and no classification of triaxial Jeans laws. [Equation (9.1)](paper/main.pdf#page=25) restricts even a weak tangent of hypothetical stationary representatives under a common future box. The initial orbital mean and every rotation of it fail the necessary torque condition. Other means remain possible.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Disposition for the two quadrupoles |
|---|---|
| 1. Classical isolated gravity | Yes. No external force. |
| 2. Fixed pure star | Yes. Any one admissible index fixed first. |
| 3. Mass, center and momentum | Exact. Spin also vanishes. |
| 4. Arbitrarily small phase \(C^1\) launch | Yes. The two normalizations differ as above. |
| 5. Connected positivity | Yes at launch and by transport. |
| 6. Common compact box for the entire future | Open. The growing horizons remain finite on each datum. |
| 7. Positive late fitted separation on each orbit | Open. Two finite windows alone give no infinite sequences. |

There is no convergence theorem on an open set. For offline verification run the following command from this package.

~~~sh
sh verify/reproduce.sh --with-inputs
~~~

The [milestone](milestone.json) is unfiled. Diagnostics and reproducibility supply zero proof inputs. No release or submission is authorized by this draft.

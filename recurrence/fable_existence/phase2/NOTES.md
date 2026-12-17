# Phase 2 notes (second attempt at Rung 7)

The reviewed package in the parent folder stays frozen. Everything new goes here. Saved after every step.

* 17 Dec 08:05. Review `independent_audit_fable_existence_20261217/REVIEW.md` read. Reviewer: Claude Opus 5.5 (different model, same family). Verdict: all results hold, no gap. Six minor items F1 to F6, none load-bearing. Rung 7 not affected, still open.
* Target, unchanged: one launch per eps, one common box for all t >= 0, force not converging modulo rigid motions. Or relaxation of all small launches.
* A second review, by Codex (different family), started 08:23 in `independent_audit_codex_fable_existence_20261217/`. No report yet at 08:30.

## Routes to Rung 7 considered on 17 Dec (argued, not proved unless stated)

1. **Conserved quantities alone cannot decide it (looks provable).** Let K(f) be all mixtures of rearrangements of f at each angular momentum, inside the box. Nested mixed sets K_s go from K(f) to the single most mixed state. The minimum of H on K_s is attained, at a stationary state, and moves continuously from the minimum to the maximum of H on K(f). So some stationary state in K(f) has exactly the energy of f. No argument from energy, Casimirs and angular momentum distribution can exclude settling.
2. **Exactly periodic C1 motion.** Where grad f is not 0 the period map must be integrable, at every angular momentum in an interval. At time harmonic n about c*n radial harmonics are resonant, each giving one condition for every L, against one free function U_n(r). Overdetermined. The only solutions known are of Ermakov type and need uniform density.
3. **Motion that approaches a periodic weak solution (solve backward from t = infinity).** Weak periodic solutions probably exist by a Kakutani argument, because invariant densities form a convex closed set. But a C1 launch has grad f not 0 on a dense set of thin chaotic layers, where no convergence is known. Blocked.
4. **Ever slower drift along a continuum of equilibria (new idea).** The time dependence would have frequency tending to 0, so no orbit is resonant and all errors are integrable. Needs a curve of spherical equilibria with the SAME distribution over actions. Near a polytrope the static radial operator is invertible, also after C1 small changes, so such a curve does not exist. Nonspherical curves fail because the orbits are not integrable.
5. **Drift driven by a decaying field.** C1 data give fields o(1/t). Coarse transport is quadratic in the field, so it is integrable in time and the distribution settles. Blocked.
6. **Baire category.** Pointwise convergence of the force is consistent with dense jumps that shrink with the size of the perturbation. No contradiction.
7. **Two patterns with different rotation speeds, harmonic core, moving cluster.** Each needs matter that does not feel the other part. Excluded near the star, where orbits with grad f not 0 cross everything.

## Statement 1 (proof sketch complete, to be written)

For spherical bounded f >= 0 with compact support and H(f) < 0 there is a stationary g = G(E,L), nonincreasing in E, compact support, g(.,L) majorized by f(.,L) for each L, same mass at each L, H(g) = H(f).
Proof: dilute, f_s*(a,L) = f*(a/(1+s),L)/(1+s). Minimize H over the weakly compact set K_s in a large box. H is concave, so the minimizer sorts by its own energy, and its support stays inside a fixed ball. The minimum E(s) is continuous and nondecreasing, E(0) <= H(f), and E(s) -> 0 because H >= -C |g|_inf^(2/3) M^(7/3). Intermediate value theorem. No other lane has this (searched).

## Regularity ladder for exact periodic motion of an exterior shell (the star feels nothing)

* Measures: trivial. One thin shell of mass mu obeys r'' = L^2/r^3 - (M + mu/2)/r^2 and oscillates forever.
* Bounded or Lipschitz: plausible. S is constant on resonance gaps and varies only across invariant curves with Diophantine rotation numbers, the SAME set of numbers for every L. Patch = one number. Lipschitz = a Cantor set of positive measure, and then S can have Lipschitz norm below eps.
  Scheme: U -> invariant curves of the period map (Moser) -> density -> new U. Loss of derivatives 1 + tau in the curves, gain 2 from Poisson and about 1 from averaging over L (linear level). Net gain for tau < 2. Nontrivial solutions by Krasnoselskii bifurcation from an undamped mode as in Theorem 7.
* C1: impossible for periodic motion if the gaps are dense, since grad S would vanish on a dense set.
* This would NOT meet the contract: the perturbation is Lipschitz and not C1, and the positivity set is not connected. With matter that connects shell and star, only W^{1,p} smallness (p < infinity) can be expected.

* 08:52. `note/main.pdf` (4 pages): Statement 1 proved (same energy state always exists, close to the star). Statement 2 proved given the known Antonov type bound (no slow drift along equilibria with one action distribution near a polytrope). Author check only. `verify/same_energy_state.py` tried to break Statement 1 on three kicked stars: all properties hold, dilution s* = 0.0046, 0.0012, 0.0003 scales like the square of the kick.

* 09:00. Codex review finished 08:45 (`../../independent_audit_codex_fable_existence_20261217/REVIEW.md`, 350 lines). Verdict: no fatal flaw and no substantial gap in Theorems 1-5 and 7, Corollary 6 for a positive speed cutoff. Rung 7 stays open. To repair in the revised copy:
  C1 remark after Theorem 4 (lines 625-629) is FALSE as stated: counterexample with a plateau in the displaced minimum, the logarithm survives. Needs a transversality condition.
  C2 Corollary 6: write V > sqrt(2|U(0)|).
  C3 Theorem 7(a): with an arbitrary core EVERY positive frequency can be resonant with core orbits (explicit example f=A L^2 (E_c-E)^{3/2}). Restrict "meets no orbit" to the new shell.
  C4 include: finite-period proof of norm continuity on the real axis (Thm 7), uniform averaging step (Lemma 14), inverse map and tail estimates (Thm 5).
  C5 citations: topology at line 106, restrictions of HRSS, weaker wording on necessity, companions.
  C6 AUDIT wording: dipole_finite harmonics cut at 14 (explains the RAW discrepancy, gone at 48), gap_mode control endpoint lies inside the continuum, "decreasing" wrong, 2.66 is a sample minimum, reproduce.sh header overstates coverage.

* 09:12. `paper/main.tex` (23 pages, clean): revised copy with C1-C5 of the Codex review and F1, F4, F5 of the Opus review. The reviewed package in the parent folder is unchanged. Not applied: F3 (renaming letters), F6 (article number of HRSS, cannot be confirmed). Still open: C6 (wording in AUDIT).
* Next: numerical test of an exactly periodic breathing shell in the bounded or Lipschitz class. Success = a periodic field U(t,r) whose matter fills regions bounded by invariant curves, reproducing itself to rounding level under refinement, with nonzero amplitude. Control = same iteration with a resonance inside the filled region.

* 09:31. `verify/breathing_shell.py`: exactly periodic breathing shell, bounded densities, every angular momentum with the same irrational frequency ratio 1+1/(30+golden). Nontrivial branch found: residual 1e-13, amplitude up to 0.03 of the radius, shell mass 0.033 of the star, enclosed mass at r=1 varies 0.887 to 0.908. Grids (4,25,9) and (6,33,13) agree to about 1 percent in the critical mass. This is evidence, not a proof. Next: independent time integration and a control.

* 09:50. `verify/breathing_time.py`: independent time integration confirms the periodic solution (distance 2e-4 to 4e-4 over 40 periods, oscillation 0.05). Controls with 70 percent mass or no shell gravity drift to 0.05 and 0.12.
* PROOF PLAN, Lipschitz version of the negative alternative (NOT the contract: Lipschitz instead of C1, positivity set with two components).
  Claim: for every polytrope and eps there is f=f0+S, S>=0 spherical Lipschitz with norm <= eps, support in one compact set, whose solution is exactly T-periodic with nonconstant force.
  S = kappa beta(L) |{Om' in D : z in D_{L,Om'}(t)}|, D = Diophantine set |m Om + n om| >= gamma |m|^-tau in I=[om+w, om+Delta], 1<tau<2, D_{L,Om} = inside of the torus with frequency Om. Outside the star, so the star is not affected.
  Unknown: field y(phi,r)=du/dr, even in phi. Equation y = T(kappa,y), T = mass inside r over r^2.
  1 KAM as a smooth tame map y -> K_Om[y](psi,phi,L) (Bost, Fejoz), Lipschitz in Om on D, linear interpolation over gaps.
  2 DT: r^2 DT y1 = int G 1{R<r} eta, (Om d_psi + om d_phi) eta = - d_psi (V1 o K), plus mean eta_0 from the twist.
  3 Small divisors after integration over Om in D: ||eta||_{H^j} <= C ||y1||_{H^{j+tau/2}}, because sup over an interval of length 1/|m| in Om costs only |m|^{1/2}. Multiplier commutes with d_psi, d_phi, d_L.
  4 d_r(r^2 DT y1) = P(G eta), om d_phi(r^2 DT y1) = -P(G(P eta + R_psi W)) (continuity equation), P push forward, bounded on H^j since (psi,L)->R is a submersion. So DT gains 1-tau/2 > 0 derivatives, tame.
  5 Spectrum at the equilibrium: harmonic n has form kappa log(Delta/w) (A_n + O(Delta) + O(1/log)), A_n(z)=int beta a_n^2, |a_n(z)| <= a_1(|z|) since |sin n psi| <= n sin psi, A_1 has positive kernel, so eigenvalue 1 at kappa_* is simple, only n=1, and crosses with nonzero speed.
  6 Nash-Moser (Hamilton) for a^{-1} G(kappa, y_kappa + a(e+v)) = 0. kappa_* ~ 1/log(1/w) -> 0 gives Lipschitz norm -> 0.
* 10:00. periodic/main.tex written (part1, part2): complete proof draft of the Lipschitz theorem. Author check only, needs adversarial review.
* 10:03. verify/derivative_formula.py confirms Lemma 4 (2e-4, three controls fail). periodic/main.tex is now the single source (parts removed). Next: independent adversarial review.
* 10:06. verify/AUDIT_CORRECTIONS.md written (C6, F2).
* Correction: two entries above first carried the times 10:20 and 10:55. These were guesses. The file times show 09:31 and 09:50.
* 09:55. `verify/breathing_stack.py` (grid 3,25,9): three nested tori per L with ratios 1+1/(30+g), 1+1/(22+g), 1+1/(17+g) breathe together in one exactly periodic solution. kappa_* = 0.0405, amplitudes 0.0005 to 0.004, residuals 5e-14 to 1e-13, tori stay nested (gap 0.017). Files `b1.log`, `b2.log` are the two grids of `breathing_first.py`.
* 10:17. References checked by search: Bost 639, Asterisque 133-134 (1986) 113-157; Hadzic et al. ARMA 249, article 45 (2025); Kurth, Quart. Appl. Math. 36 (1978) 325-329; Fejoz ETDS 24 (2004) 1521-1582 exists, with an erratum list by its author. To compare: arXiv 2512.07746 (bifurcation from the Kurth solution).
* CONSEQUENCE for the positive alternative (`periodic/corollary_draft.tex`, not reviewed): relaxation is not uniform on any C1 ball. Mollify the Lipschitz solution and add a thin bridge: smooth, connected, C1 small launches oscillate with one fixed amplitude c(eps) up to any time T. The launch changes with T, so this is NOT the contract. It rules out every proof of relaxation with a rate that depends only on the C1 norm.
* WHY C1 STOPS HERE: if a C1 launch had a force converging fast to that of the periodic solution, its averages A(Omega) over the tori would be C1 in Omega (Whitney) and equal at both ends of every gap. Gaps are dense, so A' = 0 on D, but the law has A' = kappa beta at density points. So a C1 launch must be nonconstant across every resonance layer, and one needs mixing rates inside the chaotic layers. No tool for this is known to me.
* Single C1 launch without any rate (Baire argument or infinitely many nested shells): fails for now, because a later shell needs an all-time barrier against the matter of the earlier ones. Only the pericenter bound r_p >= L^2/(2 M_tot) holds for all time.
* 10:48. Referee B (Sections 3, 4): no fatal error, two small gaps with repairs, see periodic/REVIEW_LOG.md. Edits wait for A and C.
* 11:01. Referee A (Sections 2, 6): no fatal error. Real gap in Lemma 2 (citation too weak) closed by a direct Nash-Moser proof. Repairs wait on a scratch copy until referee C reports.
* 11:08. Referee C: no fatal error. periodic/main.tex is now version 2 (12 pages) with all repairs, the corollary and the literature. New parts need one more check.
* 11:10. CORRECTION. "No uniform relaxation near polytropes" is NOT new. Forward XVI has it in every finite derivative norm, and Corollary 6 of the first package has it for all compact spherical equilibria. The corollary in periodic/main.tex adds only that the force keeps oscillating with one fixed amplitude during all of [0,T]. Abstract and text of periodic/main.tex must say this (edit after referee D is done).
* 11:32. Referee D: no fatal error. Version 3 of periodic/main.tex (13 pages). STATUS.md written. Novelty corrected against recurrence/periodic_revision.

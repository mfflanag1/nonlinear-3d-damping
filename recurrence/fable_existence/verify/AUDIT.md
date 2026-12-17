# Audit notes

## What each script tests

| Script | Tests | Negative control |
|---|---|---|
| `dipole_identity.py` | Lemma 13 (a), (b) pointwise: error 7e-7 against a source of 0.26, density to 2e-6 | Wrong sign (error 0.36), wrong vector (4.4), missing term (0.04 to 0.10) |
| `dipole_slow.py` | Operator in the light shell limit. Neutral mode at zero rate: eigenvalue 0.99998 at n = 1201. Formula for Q. Two-part shell: eigenvalue above its neutral value by 7.1e-5 | Main part alone and light part moved inside: never above the neutral value |
| `dipole_finite.py` | End to end. Self-consistent shell of mass 0.1% to 0.9% of M. Raw definition of the operator along true orbits, all harmonics, no identity and no averaging. Compressed to two functions its top eigenvalue is 1 + 2.7e-5 at Lambda = 3.7e-4 and 1 + 2.0e-5 at 5.6e-4. Quadrature error about 1e-6 | Same two controls, both negative. Wrong sign of the eccentricity vector fails |
| `c1_shell_kepler.py` | Growth law of the radial mode: log(1/gamma) - 1/(2 kappa a) tends to 2.862 | See next line |
| `c1_shell_controls.py` | Number of zeros by the argument principle: 2 for the aligned minimum. Independent time domain run: 0.011008 against 0.010912 | Maximum instead of minimum, no kink, misaligned kink: 0 zeros. Hoelder kink: eigenvalue stays below 1.503 |
| `c1_shell_selfconsistent.py` | Shell gravity included: contraction factors 3.5e-2, 1.8e-2, 1.1e-2, same growth law | - |
| `c1_shell_misaligned.py` | - | Minimum displaced by an amount proportional to kappa: top eigenvalue 0.12 to 0.32, below 1 and decreasing. Aligned: 0.53 to 6.3 |
| `c1_size.py` | Size of the radial effect: at relative gradient distance 0.1 the rate is about 1e-12 | - |
| `c1_shell_nonlinear.py`, `..._analysis.py` | Nonlinear radial run. Oscillating part grows from 1e-6 to 5e-4 and stays there. Second shell (`_second.log`): it stays between 0.8e-4 and 1.25e-4 from t = 1600 to t = 6000, but the slow mean field grows steadily to 3.1e-4, 2.5 times the oscillation. This run was made at time step 0.05 only. The first shell shows the same drift at 0.05 and not at 0.025 | Maximum instead of minimum: oscillating part stays at 4e-7 |
| `static_flow_growth.py` | Lemma 17 for an empty center and for a density that vanishes at the center: the derivative of the flow grows linearly | Repulsive core: growth to 1e68 at s = 200 |
| `gap_mode.py` | Theorem 7(a) with the shell's own gravity: top eigenvalue 0.01 to 0.03 at omega/2 and 1.38 to 2.03 at the edge, so it equals 1 at a real frequency between. log(1/(omega - z)) - 1/(kappa a) settles: 2.818, 2.849, 2.856, 2.859 | Edge with zero slope: at most 0.20. Edge not aligned in L: at most 0.17. No mode |
| `gap_mode_time.py` | Theorem 7(a) in the time domain, with the particle code, which never uses the operator. After a small kick the oscillating field stays between 6.8e-6 and 8.1e-6 up to t = 1500. Measured frequency 0.9920, predicted 0.9910. The window resolves about 0.01, as much as the distance to the edge at 1, so the constant amplitude is the stronger evidence. A first attempt with a kick 100 times smaller was lost in marker noise | Edge with zero slope: falls from 1.7e-6 to 1.0e-7 by t = 450. After that marker noise between 1.5e-7 and 9.8e-7 |
| `action_balance.py` | Whether K - W stays constant, as the lead in `HANDOFF.md` needs. **Not decided.** Five runs on one shell, which differ by up to 45% of W after t = 500 | None. The exact energy should be constant and drifts by more than W in every run |
| `frequency_bound.py` | Theorem 7(b): all sampled orbits of six polytropes have radial frequency at least 2.66 sqrt(M/R^3). The proof needs 1 | Potential with a hollow center: 0.14 |
| `d1_*.py` | Door 1 spectral screens | Wrong potential, wrong power, wrong frequency |

`reproduce.sh` reruns everything except the long nonlinear runs (`c1_shell_nonlinear_long.log`, `c1_shell_nonlinear_second.log`, 10 to 20 minutes each, and `gap_mode_time.log`, `action_balance.log`, 3 to 8 minutes per run).
The scripts support the proofs. They replace no step of them.

## Errors found and corrected

1. The first misalignment control gave eigenvalues above 1 (1.03, 1.43, 11.2). The quadrature did not resolve the displaced kink. Replaced by `c1_shell_misaligned.py`, which grades the mesh at both points.
2. The bare C1 norm on phase space does not control mass. The metric now includes the uniform distance of densities.
3. The first quadrupole screen missed the branch 2(Omega_r - Omega_phi) and reported an interior gap for k <= 1.5. There is none.
4. The first nonlinear run (time step 0.1) was invalid, since its control grew. Repeated at 0.05 and 0.025. The slow drift of the mean field at 0.05 is a time stepping error: it appears in the control and is 10 to 100 times smaller at 0.025.
5. The first two-part dipole shell was stable (Q > 0). The light part sat where the main part is exponentially thin.
6. An early draft said that any relaxation theorem in C1 fails to be uniform "for the first time". Forward XVI already had this for polytropes. The text now says so.
7. An early draft said that C^{1,alpha} small matter cannot produce a growing mode. This is false for dipole modes. The theorem is now restricted to radial modes.
8. Theorem 1 at first bounded only the C^m norms of the shell. That does not bound its mass, so density in the metric of Theorem 2 did not follow from its wording. The statement now includes the mass bound, which the construction gives.
9. The first support argument in Step 1 of Section 9 used the pair (energy, angular momentum). It fails for an equilibrium with an empty center whose innermost orbits have angular momentum tending to zero. Replaced by a comparison with the static flow.
10. The first list of possible fates of the solution h as t -> +infinity was incomplete.
11. A draft of Section 10 said that the question whether motion persists has a negative answer for the linearized equation. The logic was reversed. By Theorem 7 the answer is affirmative, for equilibria near f_0. Found in review round 4.
12. The first record of `action_balance.py` said that the balance holds to 2.5% up to t = 800. It used the error of the exact energy to dismiss the late drift and the coarse run, but not the early agreement, where this error is just as large. Three more runs did not confirm the agreement. The test is now recorded as not decided, with all five runs.
13. A relative path once wrote one new script into the baseline `verify/` folder. It was moved here at once. No existing file was touched.

## Reviews so far

All by agents of the same model family as the author, each starting without the earlier discussion.

| Round | Scope | Outcome |
|---|---|---|
| 1 | Five reviewers, first version | Sound after minor repairs, all applied |
| 2 | Dipole section, nonlinear section, scope of the claims | Sound after minor repairs (3, 6 and 13 points), all applied. The dipole reviewer rederived the identity, the limit formula and its sign, and confirmed the mode with an independent eigenvalue solver |
| 3 | Generalized nonlinear theorem, and one full read | Sound after minor repairs (5 and 10 points). Applied except one on notation: the letter Q still has several meanings in the paper |
| 4 | Theorem 7 and the repaired passages of Section 9 | Sound after minor repairs (6 and 4 points), all applied. The repairs themselves were not reviewed again |

## Where a hostile reader should look first

* Section 5, Lemma 14: averaging over one fast angle, uniformly on the support and for bounded slow time.
* Section 5, Lemma 15: order of the choices delta, eta, Lambda, kappa.
* Section 4: uniformity of the remainder bound on the cone, and the count of zeros.
* Section 9, Step 1: no constant may depend on n, and C_0 may not depend on N.
* Section 9: the representation of the solution as a composition, with the loss of one derivative recovered by Schauder estimates.

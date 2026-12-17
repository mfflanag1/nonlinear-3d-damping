# Work log (fable_existence)

- 2026-12-16 22:17 EST. Earlier attempt ended in the reading stage (output limit). Nothing was saved. Directory created now.
- Read-only inputs: chains/notes/CONTRACT.md, periodic_revision, return_cost (drift, paper), single_orbit/paper, independent_audit_return_cost_20261216.
- Next: Door 1 radial spectral screen (verify/d1_radial_spectrum.py).
- 22:20 EST. Slip: a relative path after a `cd` wrote d1_harmonic_check.py into the baseline verify/ folder. Checked it was a new name (untracked, nothing overwritten), moved it here, baseline verify/ clean again. Absolute paths only from now on.
- Door 1 at k=3/2: c(Sigma)=0.799902 (9 digits stable over 3 grids). The brief quotes 0.999966; provenance being checked.
- 22:35 EST. Radial screen done for 17 indices, k_c=1.24253548. Second harmonic overlaps the continuum for all sampled k<k_c. DECISION.md started.
- Next: second-harmonic coupling (golden rule) for k<k_c, then the C1-small rotating pattern question for Door 2, then Door 3.

## 2026-12-16 23:53 EST
User asked for ~3 h of unattended work. Resuming.
- Paper analysis (not yet theorems unless marked):
  * W1 Kohn wall. If a star-carrying component translates relative to an outer one and some matter sees both, the common
    potential must be quadratic along the motion. The overlap layer must enclose the star (else the vacuum potential continues to
    infinity), so the mean density inside it is the harmonic one, ~M/D^3. Not C1-small in a fixed box.
  * W2 Isochronous potential w^2 r^2/2 + b/r^2 needs only density O(tau) at thickness tau near r_a=(M/4w^2)^(1/3), so it looked like
    a way round W1. It fails: matter confined to a thickness tau has velocity volume tau^2, so f ~ 1/tau.
  * W3 Time-periodic C1 solutions need an open set of exactly integrable orbits wherever grad f is nonzero (dense resonance gaps force
    grad f=0). For spherical motion this must hold for an open set of L at once. The Ermakov family is the only one found, and Poisson
    then forces uniform density. No general no-go proved.
  * W4 J-only rotating bodies with exactly spherical exterior field are axisymmetric (unique continuation). Not written up.
  * W5 C1 is critical for radial resonance: eps*log(1/w). Exterior spherical matter never acts on the star, so a C1-small shell can be
    designed freely. TARGET THEOREM: in every C1 ball about every star, in one box, there are smooth equilibria with a growing radial mode,
    rate ~exp(-C/eps), and this is sharp (C^{1,alpha}-small shells cannot do it). Nonlinear consequence: force gap c(eps) at arbitrarily
    late times, so no uniform relaxation on any C1 ball. This does NOT solve Rung 7 (launch depends on the horizon).
- 00:32 Kepler-limit test of W5 passed (verify/c1_shell_kepler.py): log(1/gamma)-1/(2 kappa a) -> 2.862 as kappa->0, a=1.40996.
  Controls (c1_shell_controls.py): wrong sign / no kink / misaligned kink give 0 zeros, aligned valley 2; Hoelder kink keeps K bounded.
- Proof plan (to be written in paper/main.tex):
  T1 (open+dense): among nonneg. spherical static C1_c states in a fixed ball, "has a growing radial mode" is C1-open and C1-dense.
     open: K_f(lam) norm-continuous in f in C1 (strong conv. of flow composition + compactness of H1 ball in L2loc).
     dense: add outside shell kappa*beta(Omega,L)*sqrt((Omega-om)^2+w^2), Omega = frequency in the SELF-CONSISTENT potential (contraction).
     mode: K(z)=t A + kappa R0 + small, t=2 kappa log(Delta/(-i zeta)); operator Rouche in |t-t1|<kappa/2.
  T2 (star): smooth, connected, common ball, ||f_eps-f0||_C1<=eps, log(1/gamma)<=C/eps.
  T3 (nonlinear): launches g_n -> f_eps in every C^m, force gap c(eps) at T_n->infty. Wave map f_eps o W_t keeps positivity; needs only
     subexponential growth of derivatives of the static flow (zero Lyapunov exponents, pointwise polynomial growth).
  T4 (sharp): shell of C1 size eps => gamma<=exp(-c/eps); C^{1,alpha} size eps => no growing mode.
- NOT Rung 7: one launch per horizon.
- 00:39 Self-gravitating shell: contraction factor 3.5e-2, 1.8e-2, 1.1e-2 (proportional to kappa), growth law unchanged.
  ERROR FOUND AND FIXED: my first misalignment control gave eigenvalues >1 (1.03, 1.43, 11.2). Cause: quadrature graded only at the resonance,
  so the displaced kink/pole was unresolved. Replaced by c1_shell_misaligned.py (graded at both points): 0.20,0.32,0.28,0.19,0.12 -> 0.
- Writing paper/main.tex now (title: radial instability is open and dense in phase C1).
- Gap found while writing: bare C1(R^6) does not control mass (shell of mass m, speeds m^1/2, f~m^-1/2). Metric of E_R now includes sup|rho_f-rho_g|.
- 00:46 paper sections 1-6 drafted (statements, openness, shell, growing mode, connected smooth version, sharpness). Next: nonlinear section.
- 00:48 complete first draft of paper/main.tex (Theorems 1-4 + corollary). Next: hostile self-audit, numerics logs, independent blind review by agents, then package.
- 00:53 Quadrupole (l=2) band screen. First version omitted the branch 2(Om_r-Om_phi) and wrongly reported an interior gap for k<=1.5.
  ERROR FIXED at 01:00 (verify/d1_quadrupole_bands.py): with all branches there is NO interior gap for any sampled k in [1.05,3.4], so no isolated
  l=2 mode outside the continuum. Floating point screen only.
- 00:52 Size of the effect: at relative velocity-gradient distance 1, 0.5, 0.2, 0.1, 0.05 the asymptotic law gives gamma = 10^-2.4, -3.5, -6.8, -12.4, -23.5.
- 00:58 First nonlinear run (dt=0.1) INVALID: the hump control, which must stay quiet, grew linearly. Growth falls 32x at dt=0.05: RK4 energy drift near
  pericentre. Run discarded, repeated at dt=0.05.
- 01:06 Reviewers 'smooth-sharp' and 'nonlinear' returned: sound after minor repairs. Real gaps: (1) Theorem sharp needs a bound on the mass of S;
  (2) support bootstrap needs exact conservation of L; (3) Lemma growth must be uniform in the mass of the star; plus sign c+m/r, a_0 used twice, wording.
- 01:12 All five reviewers returned "sound after minor repairs". Overlap reviewer: (1) Forward XVI (tumbling/paper, Thms 1-5) ALREADY excludes uniform
  relaxation in every finite derivative norm near every polytrope (nonradial, rate eps^3, streaming). So that consequence is NOT new here.
  New here: radial sector, all spherical equilibria, density/openness, sharp C1 logarithm. (2) Missing precursors: Hagstrom-Morrison 2010 (same kink
  mechanism for homogeneous plasmas), Guo-Lin 2008, Wang-Guo-Lin-Zhang 2013, HRS 2022. (3) Abstract sentence on C^{1,alpha} is false for nonradial modes.
- 01:11 Theorem nonlinear upgraded: ONE smooth solution h(t), t in R, tending to f_eps in every C^m as t->-infty, force different at t=0.
- 01:18 NEW: exact dipole identity (verify/dipole_identity.py, errors 7e-7 with failing controls). With psi0=d_1 U_S, G=(M/L)S_L e_1 (e=Runge-Lenz):
  K_f(lam)[psi0,psi0]-|psi0|^2 = 4 pi lam int psi0 (lam+D)^{-1}(S_E psi0+G). In the light-shell limit this is -(4pi/3)M^2 Lam^2 Q(Lam) kappa^2,
  Q=int s_L (e^2/L^2)|w|/(w^2+Lam^2).  Q<0 can be arranged by a light narrow part of the shell whose apocentres sit at the inner edge of the main part.
  => EVERY compact spherical equilibrium is a C^m limit (all m) of equilibria with a real growing dipole mode, rate ~ size of shell.
- 01:19 Numerical test: first geometry gave no instability (light part where precession switch is exponentially flat; formula agreed, Q>0). After moving the
  light part, Q<0 over a wide range and the top eigenvalue exceeds its neutral value by 7e-5 (mesh independent, n=401,1201), then falls below.

## 01:34 EST, 17 December
- Manuscript rewritten around the dipole theorem (18 pages, `paper/main.tex`). Second review round started (three reviewers: dipole section, nonlinear section, claims and scope).
- `verify/dipole_finite.py`: self-consistent shell at finite mass (shell mass 1e-3 to 9e-3 of M). The form of K on the test function from the raw definition, from the exact identity and from the limit formula agree
  (differences below 1e-6 of the norm). The control with the main part alone has the opposite sign. In the first geometry the margin of the test function is only 2e-7, so a geometry with a larger margin is being chosen.
- Nonlinear radial run: the part of the field oscillating near the resonance frequency grows to 5e-4 and then stays between 4.1e-4 and 5.5e-4 up to t=3000. In the hump control it stays at 4e-7. The slow rise of the mean field is the same
  in both runs and is a time stepping error. This is numerical evidence for one finite time interval, not a proof of persistence.
- 01:38 `dipole_finite.py` finished. At finite shell mass the raw operator compressed to two functions has top eigenvalue 1 + 2.7e-5 (quadrature error about 1e-6), both controls are below 1.
- 01:44 Nonlinear radial run at half the time step: slow drift gone, oscillating part 4.0e-4 to 5.1e-4 from t=800 to 3000. Still numerical evidence only.
- 01:43 Theorem 5 and Corollary 6 extended from equilibria near a polytrope to every smooth compact spherical equilibrium. The support argument in Step 1 is now a comparison with the static flow, because the old one fails for an equilibrium with empty
  center whose innermost orbits have angular momentum tending to zero. Numerical check of the flow lemma for such centers: `static_flow_growth.py`.
- 01:46 Reviewer of the nonlinear section: sound after minor repairs (six wording points, applied). 01:52 Reviewer of claims and scope: sound after minor repairs (thirteen points, applied). Most important: Theorem 1 did not state that the shells are small in mass,
  so density did not follow from its wording. The list of possible fates of h for t -> +infinity was incomplete.

* 02:04 Dipole reviewer: sound after minor repairs (3 points). It rederived the identity, limit and sign by hand and numerically. Applied.
* 02:04 First dry run of reproduce.sh: all 14 logs identical, then stopped at the LaTeX step, because the flag -no-shell-escape itself produces a package warning. Flag removed.
* 02:04 Second unstable shell (kappa a = 0.20, rate about 0.005): oscillating field saturates at 1.2e-4 and stays between 0.8e-4 and 1.25e-4 up to t = 6000.
* 02:15 Round 3 reviewers: sound after minor repairs (5 and 10 points). Applied.
* 02:15 New idea. The shell does not act on the star, so its radial spectrum is its own. A law with a one-sided kink at an aligned edge should have an undamped mode just outside the edge. `gap_mode.py` written before the proof: root found, constant settles, both controls give no mode.
* 02:19 Written as Theorem 7 with Section 8. For the connected case one needs that no orbit of the star is as slow as the shell. Proved by comparison (Omega^2 >= min m/r^3), checked in `frequency_bound.py`.
* 02:10 to 02:20 Nonlinear all-time persistence considered again. Exactly periodic C1 solutions fail because resonances are dense and the distribution must be constant on every island. Conservation of H and of the distribution at each L alone does not exclude settling, since mixed stationary states with the same energy exist. In the zoomed one-resonance model the extra conserved action does exclude it. Recorded as a lead in `HANDOFF.md`, first with an overstatement (the sign of K holds near the resonance only), then corrected.
* 02:28 Round 4 reviewers on Theorem 7 and the repaired Section 9: sound after minor repairs (6 and 4 points). Applied. One was a reversed sentence: the question asks whether persistent motion exists, so the answer for the linearized equation is affirmative.
* 02:28 Full run of reproduce.sh on the version of 02:22: 16 logs identical, PASS.
* 02:28 Time domain check of the undamped mode, first attempt with a kick of 1e-5: inconclusive, the signal was below the marker noise, also in the control. Repeated with 1e-3.
* 02:31 Time domain check with the larger kick: the oscillation persists at constant amplitude up to t = 1500 at frequency 0.9920 (predicted 0.9910), the control decays to the noise level. The prediction came from the operator, the run from the particle code.
* 02:34 and 02:38 Action balance of the lead measured at two time steps. First reading: holds to 2.5% of W from t = 400 to 800 at the finer step, not resolved later. This reading was one-sided, see 02:38.
* 02:38 Package pinned, full reproduction started. On rereading, the energy error exceeds W also in most windows where the balance looked good, so it cannot be used against the late drift alone. Third run started with the time step halved again.
* 02:44 Full run of reproduce.sh on the version of 02:38: 16 logs identical, PASS.
* 02:46 Third balance run, time step halved again: K - W at the end is again -28% of W. So this is not a time step error.
* 02:53 Two more balance runs, twice the particles and a second estimator. The early agreement is not confirmed (-21% of W at t = 600). The test is not decided with this code. `HANDOFF.md`, `AUDIT.md` and the log corrected.
* 02:54 Final pins. The scripts and logs that reproduce.sh covers and the paper are unchanged since the run that passed at 02:44.

# Phase 3 notes

* 17 Dec 11:57. Start. Handoff read in full (26 lines).
* FREEZE. `fable_existence/` and `fable_existence/phase2/` are read-only from now on. All pins checked and OK at the start.
  * sha256 of phase2/PACKAGE.sha256: a093b960fa04116dfad063ebbfb567acde78b34a1df6b6c4cd3373636e55df0e (24 files)
  * sha256 of PACKAGE.sha256 (first package): 61e34a987fad0cc0aa69849a2cc2c290e5d1b447342db001d2a5456cbb66ce70 (48 files)
* All new work is in this folder. Git, registries and other lanes are not touched.

## Choice of direction
**Chosen: option 2 in a sharp form. "Periodic shells cannot be smoother than Lipschitz."** Same class as Theorem 1 of phase 2 (spherical shells outside the star, T-periodic, S varies at fixed L only on a compact set of noncircular orbits).
* (A) Rigidity: if grad S is small and has a Dini modulus of continuity (for example S small in C^{1,alpha}, any alpha > 0), then S is stationary. Period T <= c/eps.
* (B) Amplitude: if S is only eps-small in W^{1,infinity}, the oscillation of the force is at most exp(-c/eps). So the tiny amplitude in phase 2 is forced, not an artifact.
* Gap that stays open: C^1 with a modulus that is not Dini.

Why it should work (plan). With z = time-dependent part of the field and static mean Hamiltonian: (Omega d_psi + omega d_phi) g = z(phi,Q) S_p, g = S - mean over time. EXACT and linear in z, no iteration, no KAM. Pair the mass of g with a test function E = int eta:
 sum_{mn} int dL dOmega F_mn conj(E_mn) / (m Omega + n omega), |F| <= eps|z|, |E_mn| <= |eta_n|/m.
* Each dyadic distance to resonance costs O(eps |z||eta|), because sum_m m^-2 sum_{|n|<=Cm}|eta_n| converges. So bounded S_p gives eps log(1/s), and the core |x|<s gives eps*s because S is Lipschitz. Hence (B).
* Dini modulus: principal value converges, no log. So |z| <= C eps |z|, hence (A).

## Why not the others
* Option 1 (connected, small in W^{1,inf}). Elliptic periodic orbit z0 of the period map: some iterate is close to a half turn, so f(z0+h) = f(z0-h) to first order and |grad f0(z0)| <= C eps. So the time dependence may not enter the star where |grad f0| > C eps, once there is one island. The bridge would have to hide it exactly at every harmonic ("cloak"). Static bridge matter cannot do this (Abel equation forces the field to vanish). I see no way to prove or disprove the rest quickly. A connected version small only in W^{1,p}, p < infinity, looks possible but is weaker in norm.
* Option 3, two rotating patterns with different speeds. Exact smooth version: each pattern f_j = F_j(Jacobi integral), non-axisymmetric potentials with disjoint compact supports. Impossible: density is a Lipschitz function of the effective potential, so unique continuation from the axisymmetric outside makes each pattern axisymmetric.
* C^1 launch with non-periodic persistence: still blocked by mixing in the resonance layers.

## Falsifier and stop rule
1. Numerics first: the bilinear form above on Kepler orbits. Bounded S_p must show growth like log(1/s), a Hoelder S_p must not. Negative control: wrong sign of the resonance (no growth).
2. Test against phase 2: its Lipschitz solutions must violate (A) exactly through the log.
3. Stop if the constant in (A) depends on the solution (for example through small divisors or through circular orbits) and this cannot be removed by a stated hypothesis.

## Falsifier results (both passed)
* `verify/twist_rough_potential.py`: mean field with only three bounded derivatives. d_L Omega at fixed h (energy above the circular orbit) stays O(eps)-close to Kepler down to h = 1e-5. Control d_h Omega at fixed L: error grows like eps/sqrt(h). So coordinates (h, L) also cover circular orbits, and the hypothesis "noncircular" can be dropped if the modulus of S_p is taken in (r,p,L).
* `verify/neutral_mode_dini.py`: smallest kappa with an oscillating mode -> 0 (1.00 to 0.097 for ramps w = 3e-2 to 1e-10), but the Dini size stays >= 2.2 in both families. Wrong side of the resonance: no mode (ratio 0.028 down to 0.003).

## Proof, simplified
Since g = S - mean is bounded, F_mn = i(m Omega + n omega) g_mn VANISHES on the resonance curve. So no principal value is needed:
 |F_mn(h,L)| = |F_mn(h,L) - F_mn(h,L*)| <= modulus(|L-L*|), |m Omega + n omega| >= c m |L-L*|.
Only the twist in L, the Lipschitz dependence of the orbit on L, and |e_m| <= 1/(pi m) are used.
 (B) outer zone: C eps |z| log(1/s); core |L-L*| < s: C eps s because S is Lipschitz.
 (A) Dini: no log. Condition C eps (1+T) < 1.

## Unified statement (written between 12:15 and 12:40; proof worked out by hand, all steps checked once)
Setting: f = f0 + S, S spherical, T-periodic, supp S(t) in a fixed box {r1 <= |x| <= r2, |v| <= V}, r1 > R0. eps = Lipschitz constant of S(t), w(s) = modulus of continuity of grad_v S(t), a = sup |F - time mean of F|.
**If S is not stationary and eps <= eps0, then 1 <= C (1+T) (eps + int_a^1 w(s) ds/s).** C, eps0 depend only on M, r1, r2, V.
* Dini-small => stationary.  * only Lipschitz: a <= exp(-c/((1+T) eps)).  * w = eps/log(e/s): a <= exp(-exp(c/eps)).
Answers the open remark in phase 2 ("We do not know whether this is necessary"): yes, necessary.
Note: the box bound |v| <= V is needed. Very heavy, fast shells (mass ~ eps^-2) are also small in C^1.

## For the connected case (option 1), rigorous but only a necessary condition
If |f - f0|_{W^{1,inf}} <= eps and |phi'(E)| > C eps, then f is strictly monotone across tori: at fixed L the star region is foliated by invariant curves of the period map, rational ones consist of periodic points. So the star would have to stay EXACTLY integrable in a time-dependent field. Also |phi'| |(p z_n)_m| <= eps |z| on every resonance.

## 12:44 Paper version 1 (paper/main.tex, 9 pages) sent to two independent referees (E: proof, F: hypotheses, star section, novelty)
Precedent found: Lin and Zeng (arXiv:1003.3005), Theorem 3: for a plasma near a homogeneous state, solutions that stay small in L^2_x H^s_v, s > 3/2, for all times have zero field. Same idea (absorb the nonlinear term). Different here: gravity with trapped orbits and unknown mean field, end point class (Dini), bound for the amplitude. Weaker here: only periodic solutions, constants grow with T.

## 13:14 Referee F done: no error, but title overclaimed and credit was missing. All points repaired (scripts in scratch)
Stronger corollary from F's remark: for fixed T the C^{1,beta} seminorm of nonstationary shells is >= eps exp(c beta/eps). So bounded in C^{1,beta} + Lipschitz-small => stationary. Linear level of this threshold was known (Hadzic-Rein-Schrecker-Straub, shells around a point mass). Cited now.

## EXTENSION TO THE WHOLE STAR (connected solutions included). New key lemma, proved by hand
q = r^2/2, u = x.v, P(q) = 2 q U(r). Motion at energy E: q' = u, u' = 2E - P'(q), u^2/2 = 2Eq - P(q) - L^2/2.  P'' = M(r)/r^3 + 4 pi rho.
For turning points a < b:  E = P[a,b]/2,  u^2/2 = (q-a)(b-q) P[a,b,q],  q = (a+b)/2 - (b-a)/2 cos(th),  dt = dth / sqrt(2 P[a,b,q]),
 **T(a,b) = sqrt2 int_0^pi P[a,b,q(th)]^{-1/2} dth**  (P[..] divided differences).
P'' decreasing (density decreasing outward) => T strictly increasing in a AND in b, uniformly, also at circular (a=b), radial (a=0), central orbits.
Phase space volume: dx dv = 8 pi^2 (w/Omega) dpsi da db, w = (b-a) P[a,a,b] P[a,b,b]/2.
Numerics (verify/polytrope_twist*.py, six polytropes k = 1.05..3.4) had shown monotonicity before the proof.
Vary b at fixed a: the source vanishes at b = a (circular orbit, m != 0), at resonances, and at the outer end. No boundary problem at L = 0.

Plan: Theorem 3: spherical periodic solutions f_j -> f0 in W^{1,inf}, bounded in C^{1,beta}, periods bounded, common box, density C^2-close at the centre => T_j -> T > 0 and the LINEARISED equation at f0 has a mode of frequency 2 pi n/T. Proof by compactness of z_j/|z_j|.
Falsifier: formula against direct integration; a star with non-monotone density must be able to violate monotonicity.
Why the condition at the centre: a tiny isochronous core could carry an oscillation that concentrates at r = 0.

## 13:26 Referee E's report (its message had not reached me; read from its transcript)
No error, no counterexample. Small gaps: c = min{eps_0, 1/(8C)} (done in v2); case a=0 first (done in v2); right limit of varpi in (g3): use |b-b'| <= 2|b-b_*|; trivial case L0>=L1; choice of J. Own numerics of E agree (period derivative, e_m bounds on 71,821 samples, field formula to 3e-4, mode search kappa(1+Dini) >= 7.1).

## Plan for version 3 (two theorems with one proof)
Coordinates = turning points (a,b) in q = r^2/2 for both theorems. Vary b at fixed a. Replaces the (h,L) lemma of v2 completely.
Lemma "one frequency": i nu g + v.grad g - grad U.grad_v g = G, G in C^alpha spherical => |z|_{C^alpha'} <= C (1+nu)^{-1+2 alpha'} |G|_{C^alpha} for every alpha' < 1/2, and g bounded in L^p0, p0 > 1.
 Reason: coefficient g_m(a,.) vanishes at b = a (circular), at a resonance (s_m in L^p), and at b = q_1 (support). |m Omega + nu| >= c|m||b-b_*|.
Theorem 3 = this lemma + compactness of z_j/|z_j|. Corollary: short periods excluded without any spectral assumption.
Literature read in the PDFs: HRS (2102.11672) Thm 8.15 needs L0>0, k+l<=0, so no proof of modes for isotropic polytropes. Straub (2405.01235) Obs. 4.1 numerics for isotropic polytropes: undamped for small k, damped for larger k (transition near 1.2-1.3).

## 13:41 Paper version 3 (two theorems, coordinates = turning points) compiled, 14 pages; sent to two new referees G (Sections 2-3) and H (Section 4)
verify/star_coordinates.py: volume element, field formula (constant 16 pi^3) and bound (d) confirmed for k = 1.1, 1.5, 2.5, 3.2 (errors <= 1e-3, max ratio 0.74).
First run of that script was unusable for k = 3.2 (2% mass error: grid too coarse for the concentrated core) and was replaced.
The old Proposition "time dependence inside the star" (v2, checked by F) is dropped from the paper; it stays in paper/main_v2_shell_only.tex. twist_rough_potential.py and polytrope_twist*.py belong to v2 / to the search for the lemma.

## 13:48 STRONGER STAR THEOREM (to become version 4; v3 is still with referees G, H)
Theorem 2 (new): f0 isotropic polytrope, 1<k<7/2, no oscillating mode with frequency >= 2 pi/T1 (T1 = infinity allowed: no mode at all). Then every spherical T-periodic solution, T <= T1,
 supp in B, Lip(S) <= eps <= eps0, |d_r rho_S| <= eps0 r near the centre, is stationary or satisfies 1 <= C(1+T)(eps + int_{a_F}^1 varpi ds/s), the SAME inequality as for shells.
 So a_F <= exp(-c/((1+T)eps)) also for connected solutions that move the star. No C^{1,beta} bound is assumed, long periods up to c/eps are covered.
Proof: source = z d_p f0 (Hoelder, part g0) + z d_p S (part g1). Total coefficient vanishes at b_*, so |g_mn| <= C|b-b_*|^{al/2}(N_n + eps N) + C varpi(C|b-b_*|^{1/2}) N.
 => |z_n|_{C^{1/8}} <= C(1+nu)^{-3/4}(N_n + B(s)) + C nu^{-1} eps N,  B(s) = eps s + (eps + int_{sqrt s}^1 varpi) N;  the N_n term is absent for shells. m = 0: mean of z d_p f0 over an orbit is 0.
 Contradiction argument: if (1+T_j) theta_j -> 0 (theta = B(N)/N), pick n_j with N_{n_j} >= Lambda_j M_{n_j}; then nu_j bounded, z_{n_j}/N_{n_j} compact, limit = mode with frequency lambda = lim 2 pi n_j/T_j.
 lambda = 0 impossible (Antonov): u = q' solves u'' = -P''(q) u and vanishes at the turning points, so int h'^2 >= int P'' h^2 on each orbit; P'' = mu/r^3 + 4 pi rho > 4 pi rho.
 Also N >= a_F^2, so sqrt(N) >= a_F and no change of variables is needed any more.

## 13:54 Version 4 written (paper/main_v4_draft.tex, 16 pages, compiles cleanly); verify/static_modes.py confirms the constants of the static-mode lemma (quotient <= 0.57 < 1)
The lemma is Antonov's coercivity estimate with weight U0'/r = mu0/r^3, as in Hadzic-Rein-Straub Prop. 7.1 (read in the PDF). Waiting for referees G and H on version 3; then a fresh check of version 4.

## 14:11 Referees G and H reported on version 3
G: no error in Sections 1.1, 2, 3; hypothesis l >= 0 missing in the turning point lemma, two wrong numerical statements (repaired in v4). H: no gap in Section 4, but two side remarks false:
* An explicit solution with an exactly harmonic core: smooth, spherical, periodic, nonstationary, C1-close, connected, common support, with STATIC force. It violates only the condition at the centre. So that condition is necessary for 'stationary', and the open question must be asked for solutions whose force depends on time. To be checked by me and then included.
* The solutions of [Per] are not spherical and their periods tend to infinity, so they say nothing on the need for a common support.
H also finds numerically modes below the lowest orbital frequency for k = 1.02, 1.1, 1.2 and none for k >= 1.3 (agrees with Straub).

## 14:16 Example with static force verified, gap modes computed
verify/static_force_pattern.py: exact algebra confirms H's example (transport residual 0, rotation residual 0, density 0, time derivative not 0), density of the corrected core constant to 1e-10. So the condition at the centre is necessary in Theorem 2.
verify/gap_modes.py (own code): modes below the lowest orbital frequency at 0.9384, 0.9632, 0.9911 (k = 1.02, 1.1, 1.2), none for k = 1.25, 1.3, 1.5, 2, 2.5, 3. Same values as H, threshold agrees with Straub. max A/B at frequency 0 is <= 0.603 < 1 (static lemma).

## 14:22 Version 5 (paper/main_v5_draft.tex): example with static force (Prop. 11), corrected remarks, modes paper of Moreno, Rioseco, Van Den Bosch cited after reading Theorem 1.2 and Corollary 1.3 in the PDF. H checks the write-up, I checks the proof of Theorem 2 (version 4).

## Idea for a next step (NOT carried out, NOT proved): solutions for all times that are not periodic
Goal: a solution with f(t) in a small ball around the polytrope for ALL t in R, in a norm slightly stronger than C1, has a static force. Consequences: periodic solutions of any length, quasi-periodic and recurrent ones would be excluded in this ball, and every nonstationary solution would have to leave the ball (filamentation).
1. Periodicity is used in two places: the mean field, and no initial data. Replace z = F - mean F by the rate dF/dt, and the orbits of the mean field by the orbits of the frozen potential U(t). In the action-angle variables of U(t) the equation is (d/dt + Omega(t,I) d/dpsi) f = {K,f} with K linear in dU/dt. So slow drifts of the orbit averages do not matter, and the twist stays uniform.
2. Data at the time -tau contribute at most C eps/tau to the field, so they disappear for tau to infinity (as in Lin and Zeng).
3. Contradiction argument as in Theorem 2: normalise sup_t |dF/dt| = 1. The limit is a bounded solution on R of z = K * z. If K is integrable in time, its spectrum consists of frequencies of modes, so z = 0.
Difficulty: integrability of the kernel needs the decay (m tau)^(-1-beta) of int exp(-i m Omega(b) tau) G(b) db. For S only in C^{1,beta} one gets (m tau)^(-beta). A condition like S in W^{2+beta,1} along b is needed (the polytrope itself satisfies it for beta < k-1), or an L2 theory in time with slowly varying coefficients. Circular orbits and the centre need separate care.
This would still not decide Rung 7: the C1 contract concerns launches that may leave every such ball.

## 14:28 Referee I on version 4: no error in the proofs of Theorem 2 and Corollary 3
Version 6: overstatements removed, four explanations added, Theorem 2 strengthened as I suggested (condition at the centre only for the time mean, mode assumption only as distance of the multiples of 2 pi/T from the mode frequencies). Waiting for H's check of the example.

## 14:32 Final version of the paper (19 pages)
H checked the write-up of the example: correct. Last repairs applied (literature statement on [HRS], range of beta, letters in Section 7). All logs in verify/ match their scripts. Result of the stop rule: no counterexample found, theorem proved for shells and for perturbations that move the star. Rung 7 stays open.

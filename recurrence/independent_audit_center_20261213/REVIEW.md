# Independent adversarial audit — central-force papers ("Local" and "Critical")

Date: 2026-12-13/14. Sole project input: `recurrence/center_test/central-force-review.zip`,
SHA-256 `503b01641ca7394a70d880aeaa31156e68d64ccb8ca144dfcaced9e0af4980fe` (verified at start and finish,
`pin_start.log`, `pin_end.log`). Extracted privately to `extract/`; reproduction run on a second copy `repro/`.
Everything I wrote is inside this directory. No delegation, no external services, single worker.

Line numbers refer to `extract/recurrence/center_test/paper/main.tex` (**Local**) and `…/paper/critical.tex`
(**Critical**). Order kept: both TeX files read in full before README, STATUS, HANDOFF, AUDIT or any `verify/*.py`;
my diagnostics were written and run before the authors' scripts were opened.

## 1. Bottom line

- **I could not falsify any named result.** No false statement, no counterexample, no major gap in either paper.
- Everything is conditional on one external theorem I could not check against its source here: the non-radial
  generalized Antonov coercivity with translation kernel, cited as Lemou–Méhats–Raphaël Proposition 3.6. It carries
  Local Lemma 4 in three dimensions, and in Critical the uniqueness of the bulk response and the degree-two elliptic
  problem. Normalisation (phase density ×4π) is consistent with how the papers use it.
- **Strongest surviving claim:** Critical Proposition 7 (l.960–1024) — from an initial negative energy margin alone,
  three-dimensional solutions stay in a common negative sublevel through c/(η√log(2/η)), with the trajectory
  impulse bound C(1+t)η√log(2/η). I re-derived every step; it uses only Local Lemma 4 and elementary two-time
  geometry, and it is what turns the other theorems' confinement hypothesis into a consequence on that horizon.
  Among the headline results, Critical Theorem 4 (free plane averaging fails at radius d≍√η) survives every check I
  made of its normalisation and signs.
- All claims are joint limits (amplitude, radius, interval length coupled). None is a statement about one fixed
  datum for all time; the papers say so, correctly.

## 2. Theorem-level verdicts

Vocabulary: holds | holds conditional on named input | repairable gap | major gap | false | unchecked.

### Local (`main.tex`)

| # | Result | Lines | Verdict | What I did |
|---|---|---|---|---|
| 1 | Local selection, 3D part, incl. (slow) and (smooth) | 168–190; proof 538–614, 761–794 | **holds conditional on Lemma 4** | every estimate re-derived: source suppression by Hardy (562–565), distant-energy term η²√d=o(ηd²), flow comparison O(η^{2/3}) and O(d²) rotation, trace bound, block update, compactness and dyadic shells |
| 1 | Local selection, spherical part (comparison fixed at time 0, η/d→0) | 187–189; proof 616–758 | **holds conditional on Lemma 4**; near-escape extension 670–704 read, **not verified line by line** | conserved integral ∫B(f,ℓ) and its Taylor remainder C_λdη² re-derived (748–756); |H|+|∂_E H|≤C_λd re-derived; exponent 2/3 and the harmonic sum checked |
| 2 | Central profiles | 212–243; proof 796–917 | **holds** given Theorem 1 | moments/marginal; O_d(t^{N+1}); (inner), (density), (functional) and the force formula with sign re-derived; all powers of d and log checked |
| 3 | Inversion at late times | 245–258; proof 919–963 | **holds** given Theorem 2 | moments of ψ; radial flux of W_{b₀}; sign of the pairing; force gap cmd^{5/2} |
| 4 | Stability lemma | 300–374 | **holds conditional on LMR Prop 3.6 (non-radial, kernel = translations)** | convexity, conserved combination, tangent inequality, Casimir orthogonality, equality chain, sup bound η^{2/3} |
| 5 | Geometry near diameters | 412–482 | **holds**; analyticity at the central coalescence read only | period monotone and precession sign confirmed numerically (D4) |
| 6 | Time trace | 485–536 | **holds** | slice count s⁴, Fourier/Plancherel step, dual density bound |
| 7 | Precession and plane selection | 984–1008; proof 1010–1133 | **holds conditional on Theorem 1** | weak identity and both error terms (ηd⁴, η²d); (Z) bounds; ∂_Jω_d>0; block rms C_λS^{-1/2}; freezing ratio C_λ|I|η/d; window d⁻¹≪|I|≪d/η |
| 8 | Visible quadrupole | 1137–1161; proof 1163–1268 | **holds conditional on Theorems 1, 7** | sizes with η=Cmd; orthogonality and symmetries; confinement drift dlog^{5/3}→0; lower bound on I₁, vanishing on I₂ (freezing dlog²→0); rigid-motion reduction |

### Critical (`critical.tex`)

| # | Result | Lines | Verdict | What I did |
|---|---|---|---|---|
| 1 | The critical limit | 199–239; proofs 249–290, 292–400, 403–508 | **holds conditional on Local Thm 1, Lemma 4, LMR** | bulk equation and its uniqueness; exact weak equation and the O(d) remainder; why only the torque term needs the radius factor (pull); product limit (weak coefficient × strongly convergent moment); Hamiltonian structure; DiPerna–Lions-type uniqueness; (line), (lineconv), measure μ_d |
| 2 | Strong convergence of moments | 346–374 | **holds** | block argument, C/A + C_A d² |
| 3 | Local force | 510–534 | **holds** given Thm 1 | |
| 4 | Stationary population / failure of plane averaging | 538–558; proof 560–714 | **holds conditional on Thm 1 and LMR (degree-two coercivity)** | g=g_i from (elliptic); Abel argument; stationarity; (direct) incl. Jacobian 1/s_E; (detect) coefficient −π with both factors −1/2; convex cost formula ∫₀^δ tG′; symmetries; scaling d^{7/2} |
| 5 | Long intervals with the invariant projection | 766–793; proof 795–899 | **holds conditional on Thm 1** | fibre rescaling; absence of nonzero eigenfrequencies; (rage) via Hilbert–Schmidt; bulk independence of the block, cost d²T_d; uniformity by extraction |
| 6 | Both at once | 901–943 | **holds** given 4, 5; analyticity of W₂, v₂ (921–940) read only | cost bound for the multiplied profile |
| 7 | Automatic support horizon | 960–1024 | **holds** (given Local Lemma 4) | dyadic kernel, ‖H‖₂≤Cη, secant velocity bound, label measure Cr³(min(1,(R/δ)³)+δ³η²), sum ≤ C log, drift |
| 8 | C¹ threshold | 1036–1082 | **holds** given Thm 1, 4 and Local Thm 1 | ∂_J H_d→0 ⇒ H_i=0; uniform-in-τ projected pairing; converse with the positive constant C₀ |

## 3. Exact gaps found (all minor) and repairs

1. **Local l.336–338, first-crossing argument.** "Take first crossings with λ→0 and η=o(λ)" presupposes a
   sequence η_n→0 and a level M_nη_n with M_n→∞, M_nη_n→0; for η bounded below the claim is trivial by the
   uniform bounds. *Repair:* one sentence stating this choice and that a crossing exists by continuity of ‖D(t)‖₂.
2. **Local l.199–200.** "We also obtain rms_I‖ρ_h‖_{L²(B_d)} ≤ Cη√d for |I|≥1" is stated for both cases, but the
   crossing estimate behind it (l.377–378) needs d ≥ η^{2/3} in three dimensions. Harmless inside limit (lim).
   *Repair:* add the proviso.
3. **Local l.670–704, radial trace up to escape.** The extension (T≍|E|^{-3/2}, |ν_E|≍|E|^{1/2}, coefficient ≤Cs/T,
   weight ω^{2/3}) is a sketch. I confirmed the exponent arithmetic and the weighted harmonic sum, not the
   uniformity of the slice bound in the region between the stellar cutoff and E=0. Affects only the spherical half
   of Theorem 1 and hence Theorems 2–3. *Repair:* a displayed lemma with its own proof.
4. **Critical l.704–713.** The interval sequence S_d→∞ comes from a diagonal choice with no rate; (gap) is therefore
   not quantitative in S_d. Stated by the authors (l.720–722); recorded so it is not over-read.
5. **Critical Theorem 5, l.776–777 and 811.** "Discard the null set v=0" is justified only because level 0 is among
   the level sets assumed null; the hypothesis should say "either v≡0, or no level set of B₀v (including zero)
   has positive measure".
6. **External statements.** LMR Prop 3.6, Bohun–Bouchut–Crippa Theorem 1.1 and Pfaffelmoser's theorem were not
   compared with their sources (no external access was used). What the papers need from LMR: for every V∈Ḣ¹, not
   necessarily radial, ∫p(V−P_E V)² ≤ ‖∇V‖²/(4π), with equality only for V=b₀·∇U_*, for f_* continuous, compactly
   supported, C¹ and strictly decreasing in E below the cutoff. The polytropes 1<k<7/2 meet those conditions.

## 4. Re-derivations requested in the brief

- **Fast limit.** h tested at radius d is replaced by its average over the circle action A_θ (radial phase with
  precession removed). The gain comes from two facts I re-derived: orbits reaching B_s have ℓ≤2s²u and spend a
  fraction ≤Cmin(1,s/√u) there, giving ‖P1_{B_s}‖₂≤Cs² against the naive s^{3/2}; and −∂_Eν≥c at diameters gives
  the time-integrated bound Cs⁴‖g‖².
- **Slow limit.** Precession about L has speed (Δ−π)/T = O(d); the perturbation's torque on labels with j≲d
  costs η²d per unit time against a test of size ηd². Hence η/d²→0 gives free precession on times S/d, and
  η≍d² is exactly critical — consistent between Local Theorem 7 and Critical Theorem 1.
- **Normalisation.** Phase measure d²·T dE (dθ/2π) dq d²J; input divided by d, scalar observable by d⁴; two
  passes with factor 1/(2T₀); Jacobian 1/s_E; J=s_E q×y. Confirmed by direct orbit integration (D5): ratio
  1.000003 at d=10⁻², 1.000000 at 10⁻³.
- **Compactness.** Three uses, all sound: field operator on a negative sublevel (Lemma 4); Newton force
  L²(B_R)→L²(B_1) with finite-rank approximation by smooth tests (Local §7, Critical Cor 3); H¹ ball in L² for the
  torque product (Critical l.377–392), where the second estimate of (pull) is what makes it legitimate.
- **Uniformity.** In starting time: every estimate uses only conserved bounds, so blocks may start anywhere. In
  the data: by extraction/contradiction in Critical Theorem 5, and by explicit constants in Local. Not uniform:
  constants depend on the star, on collars, and on λ, S before those are sent to their limits in the stated order.

## 5. Independent diagnostics (`tests/c1_diag.py` → `logs/c1_diag.log`, ALL PASS, 32 lines)

| Id | Target | Result | Failing control |
|---|---|---|---|
| D1 | circle average of Y=q₁²−q₂² is −Y(n)/2 | error 2e-16 | q₁² (not traceless) violates it by 0.50 |
| D2 | (detect): ∫_{S²}[Y(q)+Y(Ĵ)/2]dq = −πY(ŷ) | error 1.7e-5 (quadrature) | identity projection gives 0 |
| D3 | Jacobian 1/s_E and J=s_E q×y | exact to 1e-8 | — |
| D4 | dT(E,0)/dE>0 and B₀>0 on Lane–Emden stars k=1.2, 1.5, 2.5, 3.3 | all positive; min B₀·(units) 4.9e-3 at k=3.3 | harmonic core: both strict signs fail (analytic) |
| D5 | (1/d)P[ψ(x/d)] → ℒψ on an actual n=3 stellar orbit, two-bump ψ | ratio 1.000003, 1.000000, 1.000000 | one pass only: ratio 1.52; factor 1/T₀: off by 2 |
| D6 | limiting flow: Hamiltonian conserved, J⊥q kept, |J| not conserved when v₂≠0 | drift 5e-11; |J| varies by 0.90 | v₂=0: J conserved |
| D7 | pair-kernel sum in Critical Prop 7 is O(log(1/η)) | ratio 3.8–4.2 for η=1e-2…1e-8 | without the velocity restriction: 62 → 2.3e5 |
| D8 | scale bookkeeping (η=md, m=d²log; η=d²) | all limits as claimed | m=d² breaks d²=o(m) |

My own mistakes, kept in `logs/c1_diag_v1_my_errors_advance_convention_tolerance_control.log`: I subtracted 2π
instead of π for the advance at a diameter (spurious negative B₀); a tolerance below my quadrature error in D2;
a one-bump test function that made the one-pass control unable to fail.

## 6. Reproduction on the extracted copy (`logs/repro.log`)

Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, pdfTeX 1.40.29, pdftotext 26.02.0. `sh verify/reproduce.sh` in
`repro/recurrence/center_test`: **EXIT 0**; nine diagnostics byte-identical to the shipped logs; both papers build
warning-free (14 and 10 pages) with matching PDF text; package, SHA256SUMS and input pins pass before and after.
The script writes only under `recurrence/work/` inside the copy. This shows the package reproduces itself; my
verdicts rest on the TeX and on §5.

## 7. Unverified parts (complete list)

- External theorems (LMR 3.6, BBC 1.1, Pfaffelmoser) against their sources.
- Local: l.443–450 (analytic symmetric functions at the central coalescence); l.670–704 (escape); l.879–895
  (non-span argument, read, plausible); l.1254–1260 (translation distance for the stellar force, standard).
- Critical: l.404–413 (torque in L²_E H¹(S²)); l.579–583 (elliptic regularity and decay); l.921–940 (analyticity).
- No numerical evolution of the nonlinear system was attempted, by me or by the authors.
- The HANDOFF file was not used for any verdict.

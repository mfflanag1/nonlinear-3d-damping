# Independent blind review of `recurrence/fable_existence/`

*Instability is open and dense among compact spherical equilibria of the gravitational Vlasov–Poisson system*

**Review date:** 17 December 2026, UTC start stamp 2026-12-17T08:02Z.

**Reviewer:** Claude Opus 5.5, in Claude Code. This model is different from the author model, but both belong to the Claude family, so this is not a review by a different model family.

**What was reviewed:** a frozen snapshot of the package (`scratch/snapshot/`, 48/48 pins OK). At the end of the review the live package was byte-identical to the snapshot.

**Order of reading:** the paper was read in full before `HANDOFF.md`, `STATUS.md` and `verify/AUDIT.md`.

**Read-only:** nothing outside this folder was written.

---

## 1. Executive summary

**Verdict: every result of the paper holds as stated. I found no fatal gap and no repairable gap.**

- **Line-by-line check:** I re-derived every step of every proof.
- **Points flagged for attack:** this includes all eight points the authors asked a hostile reader to attack first (§3). Theorem 7 and Lemmas 13–15 in particular hold.
- **Weight of the remaining items:** the findings in §5 are minor, mostly quantitative or presentational, and none of them is load-bearing.

**Independent numerical checks (§4), built with methods different from the authors':**

| Check | Result |
|---|---|
| Lemma 13(a), (b) | Exact to 50 digits at random phase points for a non-Kepler potential and a generic law. All three controls fail. |
| Section 2 monotonicity identity, Lemma 17 identities and the Theorem 7(b) frequency identity | Exact |
| Lemma 13(c) at finite shell size | The paper's identity and the raw definition of the operator agree to a relative 1e-9 |
| Integrated form of Lemma 13(b) | Holds to 5e-11 |
| Lemma 14 | The finite-κ value converges to the stated limit −(4π/3)M²Λ²Q(Λ) with error exactly O(κ): 4.1%, 2.1%, 1.0%, 0.52% as κ halves. The measured apsidal precession converges to κϖ the same way. Factor-1, sign and wrong-p controls fail by large margins. |
| Lemma 15 | Following the paper's recipe and order of choices (δ, then η, then Λ), Q(Λ) becomes negative. The limiting light-part term scales like −c/δ. The three controls stay positive. |
| Section 4 logarithm and Theorem 7(a) lower bound | Within the stated error terms. The zero-slope control shows no logarithm. |
| Authors' `reproduce.sh` | Rerun from the snapshot copy; result in §4.6 |

**Main caveat (scope, not error).** The dipole growth constant Λ of Theorem 1 is extremely small for the paper's Lemma 15 construction. In my steep-edged example Q(Λ) < 0 required η ≤ 10⁻³ and Λ of about 10⁻⁸. The theorem is still correct as an existence statement with non-explicit constants.

**Rung 7 is not affected; it remains open.** The paper says so in its abstract, in Section 10 and in STATUS.

---

## 2. Result-by-result table

Rating scale: holds / holds (conditional on cited input) / minor slip / repairable gap / fatal gap. The theorem, lemma and corollary counter is shared: Thm 1 `dip`, Thm 2 `dense`, Thm 3 `stars`, Thm 4 `sharp`, Thm 5 `nonlinear`, Cor 6 `uniform`, Thm 7 `undamped`, Lem 8 `K`, Cor 9 `open`, Lem 10 `var`, Lem 11 `static`, Lem 12 `growth`, Lem 13 `ident`, Lem 14 `light`, Lem 15 `choice`, Lem 16 `exist`, Lem 17 `sub`, Lem 18 `transl`.

| Result | Rating | What I checked |
|---|---|---|
| §2 equivalence mode ⇔ 𝒦ψ = ψ | holds | Regularity bootstrap L² → H¹_loc → L⁶ → W^{1,6} → C⁰. Rotation invariance of 𝒳₀ and 𝒳₁. |
| Lem 8 (compactness, analyticity, decay; continuity in f) | holds | Rellich on L²(B); volume preservation gives the s-uniform bound; norm continuity in s by strong continuity on compact sets; Riemann–Lebesgue for Bochner integrals. Part (b): radial Hessians bounded by sup ρ, Gronwall, dominated convergence. |
| Cor 9 (openness) | holds (Gohberg–Sigal) | Analytic Fredholm theory plus operator Rouché in 𝒴. |
| §2 compact supports; f = f(E,L), even in v | holds | r³(U + L²/2r²)′ = r m − L² (checked symbolically); E < 0 on supports. A stationary spherical C¹ f is invariant under the flow and under rotations about ℓ, which together act transitively on each (E, ℓ) torus, so f = F(E,L). |
| Lem 10 (self-adjointness, variational criterion) | holds | Cyclic identity, symplectic invariance, and the reflection v ↦ −v with time reversal. I re-derived k_s(ψ,φ) = k_s(φ,ψ) with signs. The criterion follows from continuity of 𝔪 and compactness. |
| Lem 11 (static shell, fixed point) | holds | Lipschitz bounds through (orb). Contraction in C² with a C¹ Lipschitz constant. Smoothness bootstrap. C¹ bound uniform in w, since \|Ψ′_w\| ≤ 1. |
| (split), (psim), (Kz), (hol) | holds | Block decomposition by supp ψ′. The constant 16π³ = 4π·8π²·2π/(4π). Phase measure dx dv = 8π²LΩ⁻¹dθ dL dE, checked numerically through the identity −4π∬Tψ₀ = ⟨ψ₀,ψ₀⟩ (§4.2). Combination of the ±m terms. Hölder-½ bounds. |
| Lem 12 (radial growing mode) | holds (Gohberg–Sigal) | I(ζ) = log(1 − Δ²/ζ²) for w = 0, and the cone estimates, checked numerically (§4.4). Remainder ≤ C\|ζ\|^{1/4}, uniform in κ and w. ‖A − A₀‖ ≤ Cκ^{1/2}. The substitution t = 2κ log(Δ/(−iζ)) and the pigeonhole radius ϱ. Resolvent ≤ C/κ on the circle. arg(−iζ) = −Im t/(2κ), with \|·\| ≤ ¼. w = e^{−4/(a*κ)} ≤ \|ζ\|². |
| Remark after Lem 12 (uniformity in the mass) | holds | A₀ is norm continuous in M, by the remark after (hol). |
| Thm 2 (open and dense, also for radial modes) | holds | Openness from Cor 9, with supports in one compact set. Density from Lemmas 11 and 12. |
| Lem 13 (exact identity) | holds | Re-derived by hand. Verified exactly (§4.1), and at finite κ in integrated form (§4.2). The star drops out because ψ₀ = 0 on a neighbourhood of supp f*. |
| Lem 14 (light-shell limit) | holds (standard averaging) | One fast radial angle with frequency bounded below, and the eccentricity vector slow; the averaged dynamics ė = κϖ ℓ̂×e. The (avg) measure is r⁻²dt = dν/L. Replacing φ₀ by its time average is valid because the other factors are invariant under the Kepler flow. The orientation average gives 1/3 and kills the e₁(ℓ̂×e)₁ term. ∫Λe^{−Λτ}cos ϖτ = Λ²/(Λ²+ϖ²). Sign checked. Numerical O(κ) convergence in §4.2. |
| Lem 15 (choice with Q < 0) | holds | Geometry: a₂ ∈ ((r₁+b)/2, b) and pericentre 2a₂ − b > r₁. Chebyshev sign of ϖ. Dominated convergence as η → 0, nonuniform near L_b but dominated by 1/c_δ. C₁ and c₂ are independent of δ and η. Order δ → η → Λ → κ with no circularity. Disjoint components, since main-part orbits have a > b. Numerics in §4.3. |
| Thm 1 (dipole instability) | holds | Lemmas 13–15, then Lemma 10. C^m and mass bounds. Separation by a sphere. The rate constant Λ is non-explicit and tiny in practice (F1). |
| Lem 16 and the connectedness argument | holds | Volterra contraction with y(0) prescribed. Smoothness at the centre. Convergence in ℰ_R as ν → 0. Pericentre lifting. Points with L = 0 lie in {e < 0}. |
| Thm 3 (smooth connected equilibria near a polytrope) | holds | (a) Cor 9 for small ν, with a factor in [½, 2]. (b) Openness of the strict inequality, Lemma 8(b), then Lemma 10. C¹ bound ‖q_δ − a₀(−e)₊^k‖_{C¹} ≤ Cδ^{k−1}. |
| Thm 4 (sharpness) | holds | Mass bound from the effective potential at R; lower bound on r and speed bound on supp S. Part (i): \|ψ_m\| ≤ C/m and the harmonic log sum gives Cε(1 + log⁺1/Im z). Part (ii): interpolation to C^ϑ with m^{−7/4}, Plemelj–Privalov, and the substitution m(mΩ ∓ z)⁻¹ = (Ω ∓ z/m)⁻¹. |
| Lem 17 (subexponential flow derivatives) | holds (Sturman–Stark) | The (σ,q) system, with −∂_σY = 2πρ + u′ checked symbolically. Unique centre; linear growth along closed orbits. Radial orbits (Π(P) = ±1) and empty centres. Semi-uniform ergodic theorem for the subadditive cocycle. Induction for C^j. |
| §9 wave map, Taylor hierarchy, (res) | holds | Ẏ is bounded by \|α\|e^{γs/2}, which is integrable. u^{e^{λt}}(s) = u¹(t+s). Invertibility of 1 − 𝒦(μ) for Re μ ≥ 2γ. Regularity, and zero mass of f_jk giving ∇u = O(\|x\|⁻³). |
| Thm 5 (solution leaving the equilibrium) | holds (Pfaffelmoser, Schauder) | C₀ is independent of N and n; N is chosen after C₀. The support bootstrap compares with the static flow: e^{ς(t+n)−γn} ≤ e^{γt}. Interpolation exponents 2/5 and 1/5. Schauder regain in C^{j,½}. Compactness as n → ∞. Distance argument via injectivity of y ↦ (y·∇)∇U and Lemma 18. |
| Lem 18 (no translation mode) | holds | Re-derived: g′ has zero density, the moments in x and v give λMb_j = 0. |
| Cor 6 (no uniform rate) | holds | The class of launches and the phase set are exactly those used. h(−T) ∈ 𝒜 for large T. Triangle inequality for d. The f_ε case: connected, equimeasurable, spherical in case (a). |
| Thm 7(a) (undamped linear oscillation) | holds | Convex η with η′ ∈ [0,1]. All shell orbits have Ω ≥ ω − w, and z_b = ω − 2w, so Ω − z_b = s + 2w ≥ w > 0. The singular term is positive and ≥ κq(ω)log(Δ/3w) − Cκ (§4.4). With w = (Δ/3)e^{−2/(a*κ)}, K(z_b)[G,G] ≥ 2 − Cκ^{1/2}. Continuity of the top eigenvalue. Gauss's law gives ψ′ = 0 off (r₁, r₂), because g has no m = 0 component. |
| Thm 7(b) (near a polytrope, no resonant orbit) | holds | Frequency bound (σ̈ = Y₁ and −dY₁/dσ = 4πρ + m/r³, both checked symbolically) with Sturm comparison. m/r³ is nonincreasing for f₀, and the connecting path has Kepler frequency (M₀/a₁³)^{1/2} > ω. Min–max gives strictly increasing positive eigenvalues of 𝒦₁(z) because q_δ is nonincreasing. Counting j eigenvalues; persistence for small ν; IVT for the (j+1)st eigenvalue. |
| §10 discussion, "What is not shown" | holds as discussion | The trichotomy (1)–(3) is complete. The LMR remark is sketched; see F5. The periodic-solution paragraph is labelled as non-proof. |

---

## 3. The authors' eight attack points

1. **Lemma 13.** The identity holds with the stated signs. I derived it by hand: D e = −(p/M) x̂×ℓ, ∇_vS = S_E v − (S_L/L) x×ℓ, and (x×ℓ)·∇ψ₀ = p(x̂×ℓ)₁. It is also exact to 50 digits (§4.1). The star drops out because ψ₀ = ∂₁U_S vanishes on {|x| < r₁}, which contains supp f*, so ∇ψ₀·∇_v f* = 0 identically.
2. **Lemma 14.** The measure is right: the time average uses dt = r²dν/L, giving (Mϖ/L)e. The factor 1/3 is right: the integrand is SO(3)-invariant apart from e₁², and ∫(Ra)₁(Rb)₁dR = a·b/3. My exact finite-κ computation converges to the stated limit at rate O(κ); with the factor 1 in place of 1/3 the mismatch is 3×.
3. **Lemma 15.** The two parts can always be placed, for every M and every annulus: b ∈ (r₁, r₂), a₂ ∈ ((r₁+b)/2, b), and the pericentre 2a₂ − b > r₁. The order δ, η, Λ, κ has no circularity: C₁ and c₂ do not depend on δ or η, Λ → 0 only after η is fixed, and κ → 0 last. Two practical remarks. δ₀ must stay below L_circ(E) − L_b(E) (my first run violated this; see §4.3). And η must be very small, because a C^∞ main part is exponentially thin near b (F1).
4. **Lemma 10.** Every element of ℰ_R is a function of (E, L). For E < 0 the (r, v_r) motion at fixed L is a single closed curve. The flow together with rotations about ℓ acts transitively on each (E, ℓ) torus, and the flow invariance of a C¹ stationary solution follows from the uniqueness of characteristics. The rest points (x, 0) are handled as in the paper. Evenness in v follows.
5. **Section 4.** The remainder is uniform on the cone: every error term is bounded by C|ζ|^{1/2}, C(w+|ζ|)log(1/|ζ|), Cw/|ζ| or C|ζ|², all ≤ C|ζ|^{1/4} with constants independent of κ and w. The zero count in t is correct: 1 − tA − κℛ = (1−κℛ)^{½}(1 − tB)(1−κℛ)^{½} has the zero t₁ = 1/b₁ in the disc, and the Rouché condition ‖κE‖·C/κ < 1 holds.
6. **Section 9.** No constant depends on n. C₀ depends only on ‖∇_v f_eq‖ + 1 and K′, then N is chosen, then t₀(N). The support argument by comparison with the static flow is correct, and the derivative lost in (rep) is regained in C^{j,½} through Schauder.
7. **Theorem 7.** The logarithm below the edge has the right sign: Ω − z_b = s + 2w > 0 on the support, and η′, q ≥ 0, so the term is positive and logarithmically large (§4.4). In part (b) no orbit has Ω ≤ z:
   - shell orbits have Ω ≥ ω − w > z by construction of the law through the actual frequency;
   - star orbits have Ω ≥ ω + c, by the Sturm bound with m/r³ ≥ M₀/R₀³ > ω²;
   - connecting orbits have Ω ≥ ω + c on the closure of 𝒩.
   Hence mΩ > z for every m ≥ 1.
8. **Corollary 6.** The class 𝒜 and the phase set {|x| < R, |v| < V} are exactly those for which the conclusion is drawn, and the conclusion holds only up to the exit time from the phase set, as stated.

---

## 4. Independent checks (all scripts and logs in `scratch/`)

These were run with `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1` and `/Users/maxf/miniforge3/bin/python3`. None of the scripts uses or imports the authors' code.

### 4.1 Exact pointwise identities: `sym_identities.py` (verbatim excerpt of `sym_identities.log`)

The test uses the non-Kepler potential V = −M/r − 0.3e^{−r/2}cos r + r²/40, with M = 7/5, and the law S = e^{E/3} sin²(L+E) L³. Values are SymPy rationals evaluated to 50 digits.

```
   max diff 0.0e+00; controls (min over points): wrong sign of p 4.48e-04, no S_L term 2.28e-03, wrong sign in e 2.49e-02
Lemma 13(b) pointwise: d1 S - T - (M x1/r^3)(S_E + r^2 S_L/L)
   max |residual| 1.4e-160; control without the S_L part 3.86e-02
   r=0.8: integral +4.990542119588e+01  boundary 2pi int S(v_t=A) dv_r +4.990542119588e+01  diff 0.0e+00
Sec 2: r^3 d/dr(U + L^2/2r^2) - (r m - L^2) with U' = m/r^2: 0
Lemma 17: -dY/dsigma - (lapU/2 + u') = 0   (2 pi rho = lapU/2)
Lemma 17: q' - Y along the flow (numeric): 0.0e+00
Thm 7(b): -dY1/dsigma - (4 pi rho + m/r^3) = 0
Thm 7(b): sigma'' - Y1 along the flow (numeric): 2.8e-160
Thm 7(b) control (r U' instead of 2 r U'): 2.47e-01
```

### 4.2 Lemma 13(c) and Lemma 14 at finite shell size: `dipole_qp.py` (logs `dipole_qp_48.log` and `dipole_qp_72.log`)

**Method, independent of the authors' code:**
- **Shell:** a self-consistent shell S = κ s(E, L) around a mass M = 1, with s a C^∞ bump in (E, L) supported on noncircular orbits in 1.35 < r < 4.05. The density is computed by the smooth substitution E = V_eff + u².
- **Orbits:** integrated exactly (DOP853, rtol 10⁻¹³) over one radial period in the self-consistent potential.
- **Response integrals:** each is reduced to the orbital plane (orientation factor 1/3) and evaluated exactly with twisted Fourier series. A function along the orbit is written e^{iΔφt/P}Σ b_n e^{2πint/P}, so that ∫₀^∞e^{−λτ}B(t−τ)dτ = Σ b_n e^{ik_nt}/(λ + ik_n), with k_n = (Δφ + 2πn)/P.
- **No approximations:** there is no averaging, no truncation in time and no use of Lemma 14 in RAW or IDENT.

**Verbatim excerpt, 72×72 nodes, NT = 384, κ = 0.001 (shell mass 0.3% of M):**

```
   <psi0,psi0> = 2.6608520383e-06 (fine grid 2.6608521111e-06);  -4pi int T psi0 = 2.6608521112e-06;  rel diff 5.3e-11
   precession (dphi-2pi)/P / (kappa varpi) at three orbits: 0.98219 0.98223 0.98338
   Lam=1.7064e-01: RAW -5.07930623e-01  IDENT -5.07930616e-01  LIMIT -5.02708429e-01  (all /kappa^2)  rel(RAW-IDENT)/|IDENT| 1.3e-08  rel(IDENT-LIMIT)/|LIMIT| 1.04e-02  relative excess -1.9089e-01
      controls: LIMIT with factor 1 not 1/3 -1.5081e+00, opposite sign +5.0271e-01, IDENT with S_L sign flipped +5.0638e-01, RAW with p=m/r -1.9508e+01
   Lam=3.4129e-01: RAW -1.29274934e+00  IDENT -1.29274933e+00  LIMIT -1.29001453e+00  (all /kappa^2)  rel(RAW-IDENT)/|IDENT| 3.1e-09  rel(IDENT-LIMIT)/|LIMIT| 2.12e-03  relative excess -4.8584e-01
   Lam=6.8257e-01: RAW -2.10225362e+00  IDENT -2.10225362e+00  LIMIT -2.11630118e+00  (all /kappa^2)  rel(RAW-IDENT)/|IDENT| 7.0e-10  rel(IDENT-LIMIT)/|LIMIT| 6.64e-03  relative excess -7.9007e-01
```

**Convergence in κ, 48×48 nodes:**

| κ | shell mass/M | precession ratio | rel(IDENT−LIMIT) at Λ = 0.17 | at Λ = 0.34 | at Λ = 0.68 |
|---|---|---|---|---|---|
| 0.004 | 1.21e-2 | 0.9334 | 4.09e-2 | 7.56e-3 | 2.60e-2 |
| 0.002 | 6.01e-3 | 0.9652 | 2.07e-2 | 4.08e-3 | 1.32e-2 |
| 0.001 | 2.99e-3 | 0.9822 | 1.04e-2 | 2.12e-3 | 6.64e-3 |
| 0.0005 | 1.49e-3 | 0.9910 | 5.21e-3 | 1.08e-3 | 3.33e-3 |

**Reading:**
- **Lemma 13(c):** RAW = IDENT holds to the quadrature accuracy (1e-7 at 48 nodes, 1e-9 at 72). The integrated form of Lemma 13(b) holds to 5e-11.
- **Lemma 14:** both the limit and the precession rate κϖ are approached with error exactly O(κ).
- **Controls:** the controls are off by factors of 3 or by the wrong sign. This single bump has Q > 0 and is stable, as Tremaine's criterion predicts for a law without the Lemma 15 structure. The excess is O(1) relative to ⟨ψ₀,ψ₀⟩, so the test is not of a negligible quantity.

### 4.3 Lemma 15: `two_part_Q.py` (log `two_part_Q.log`)

**Construction:**
- **Annulus and masses:** Kepler potential, M = 1, annulus (1.0, 4.8).
- **Main part s₁:** a steep C^∞ bump in (pericentre, apocentre) around (2.0, 3.2), giving b = 1.85.
- **Light part:** exactly the paper's σ_δ, with apocentres b and a₂ = 1.531 ∈ (1.425, 1.85).
- **Order of choices:** as in the proof (δ, then η, then Λ).

Verbatim excerpt:

```
CONTROL main part alone: Q(0) = +2.291715e+00
light part: L_circ - L_b at E2 = 0.0271; delta must stay below this (noncircular support)
delta=0.01: light part mass 1.0089e-01, |varpi[sigma]| on its support 4.474e-02 .. 5.262e-02
   eta=1e-03: Q(0) = -5.315103e-01   (main +2.2917e+00, light -2.8232e+00)
   eta=1e-06: Q(0) = -1.687113e+00   (main +2.2917e+00, light -3.9788e+00)
   eta=1e-06, Lam as a multiple of min |varpi| on the light part (4.474e-08): 0.01: -1.687e+00  0.1: -1.652e+00  0.3: -1.395e+00  1: +1.783e-01  3: +1.853e+00
   CONTROL light part moved inside (apocenter b-0.05): Q(0) = +3.8920e+00 (main +2.2917e+00, light +1.6003e+00)
   CONTROL light part alone: Q(0) = +1.7980e+00
delta=0.005: ...   eta=1e-06: Q(0) = -6.485849e+00   (main +2.2917e+00, light -8.7776e+00)
delta=0.0025: ...  eta=1e-06: Q(0) = -1.491075e+01   (main +2.2917e+00, light -1.7202e+01)
```

**Reading:**
- **Scaling:** the limiting light-part term is −1.43, −3.98, −8.78 and −17.2 for δ = 0.02, 0.01, 0.005 and 0.0025, roughly doubling as δ halves, which is the proof's −c₂/δ.
- **Sign:** Q(0) < 0 once c₂/δ exceeds C₁ ≈ 2.29, and it stays negative for Λ ≲ 0.3·η·min|ϖ_σ|.
- **Controls:** all three stay positive.

**My own error in this check (disclosed).** The first run (`two_part_Q_firstrun_delta_too_large.log`) placed the light part so close to circular orbits that δ ≥ 0.011 violated the lemma's hypothesis that δ ≤ δ₀. Some quadrature nodes then had |ϖ[σ]| = 0. The script now asserts noncircularity and the annulus condition.

### 4.4 Section 4 logarithm and Theorem 7(a) below the edge: `radial_log.py` (log `radial_log.log`)

```
   w=0, zeta=i 1e-04: I = 13.815511557964+0.000000000000j, log(1-D^2/zeta^2) = 13.815511557964+0.000000000000j
   |zeta|=1e-04 arg=0.795 w=1.0e-10: |I - 2log| = 1.00e-06   (|zeta|^2/D^2 + w/|zeta| = 2.00e-06, ratio 0.50)
   w=1e-06: J = 10.400830, q(w) log(D/3w) = 10.414313, difference -0.0135; control with derivative s/D (zero slope at edge): 0.852219
   w=1e-08: J = 15.003198, q(w) log(D/3w) = 15.019483, difference -0.0163; control with derivative s/D (zero slope at edge): 0.852424
```

**Reading:**
- **Section 4:** across the cone, |I(ζ) − 2log(Δ/(−iζ))| ≤ |ζ|²/Δ² + w/|ζ| (ratio ≤ 1 in every case), as stated.
- **Theorem 7(a):** J(w) − q(ω)log(Δ/3w) stays bounded, so the logarithm below the edge is present and positive.
- **Control:** a law with zero slope at the edge gives a bounded J and no logarithm, which matches the authors' "edge with zero slope" control in `gap_mode.py`.

### 4.5 Not re-derived numerically

These items were checked analytically only:
- the radial growth law constant 2.862 in `c1_shell_kepler.log`;
- the gap-mode eigenvalue crossing in `gap_mode.py`;
- the time-domain particle runs;
- the Door 1 spectral screens (`d1_*`), which are not used in the paper;
- the heuristic `action_balance` lead in `HANDOFF.md`, which is not part of the paper.

### 4.6 Authors' `reproduce.sh`, rerun from the snapshot copy

The rerun used TMPDIR inside this folder. Its output is in `scratch/reproduce_snapshot.log`.

```
same log: d1_radial_spectrum
same log: static_flow_growth
same log: d1_harmonic_check
same log: d1_threshold
same log: d1_quadrupole_bands
same log: dipole_identity
same log: dipole_slow
same log: dipole_finite
same log: gap_mode
same log: frequency_bound
same log: c1_size
same log: c1_shell_kepler
same log: c1_shell_misaligned
same log: c1_shell_selfconsistent
same log: c1_shell_controls
same log: c1_shell_nonlinear_short
Output written on main.pdf (22 pages, 498223 bytes).
PASS fable_existence: package pins, byte-exact logs, warning-free build, matching PDF text
TMPDIR=$A/tmp sh verify/reproduce.sh  370.49s user 23.04s system 99% cpu 6:34.29 total
exit=0
```

All 16 scripts reproduce their shipped logs byte for byte. The paper rebuilds without warnings, and its PDF text equals the shipped PDF's. The snapshot's pins still read 48/48 OK afterwards, and the script's temporary folder was removed by its own trap.

This confirms that the logs are reproducible. It does not confirm what the scripts compute; that is the role of §4.1–4.5. The long nonlinear runs, `gap_mode_time` and `action_balance`, are excluded by `reproduce.sh` itself and were not rerun.

---

## 5. Findings

### 5.1 Fatal or repairable gaps

None.

### 5.2 Minor items, none load-bearing

- **F1 (quantitative scope, Theorem 1 and 3(b)).** The constant Λ in λ ≥ Λκ, and C in λ ≥ ε/C, are non-explicit and, for the Lemma 15 construction, extremely small.
  - **Why:** the light part sits at apocentre b, where any C^∞ main part is exponentially thin. So η must be small compared with |ϖ[s₁]| just inside b, and then Λ ≲ η·|ϖ[σ_δ]|.
  - **Evidence:** in my steep-edged example Λ was about 10⁻⁸. The authors' own end-to-end margins are of order 10⁻⁵.
  - **Suggestion:** a sentence after Lemma 15 saying that the constant is ineffective and very small in practice, and that a steep inner edge of the main part improves it.
- **F2 (authors' numerics, presentation).** In `dipole_finite.log` at the smallest Λ = 3.74·10⁻⁴, RAW is +1.07·10⁻⁶ while IDENT and LIMIT are +2.2·10⁻⁷.
  - **The gap:** RAW − IDENT ≈ 8.6·10⁻⁷ is about four times the signal, so RAW alone does not resolve the sign there. IDENT, LIMIT and the two-function SPAN eigenvalue do.
  - **Suggestion:** state the quadrature error next to each RAW value in `AUDIT.md`. This affects no proof.
- **F3 (notation).**
  - **Overloaded symbols:** Q (three meanings; the authors acknowledge this), K / 𝒦 / K(z), Ψ (the law factor Ψ_w and the map Ψ_t in (rep)), h (h_λ and the solution h(t)), E (energy and the remainder E(t) in (Kt)), N (the law and the integer), δ (Thm 5 tolerance, q_δ and σ_δ), η (the convex profile in §8, the rate function in Cor 6, the mass window in the remark after Lem 12, and the weight in Lem 15), and s (the law, a time variable and a real variable).
  - **Effect:** cosmetic, but a referee will ask.
- **F4 (hypothesis worth stating explicitly, Lemma 15).** Write δ₀ < min_E (L_circ(E) − L_b(E)). It is implied by "for small η₀, δ₀ the orbits in supp σ_δ are noncircular" but easy to violate in practice (§4.3).
- **F5 (Section 1, "What is not shown").** The LMR remark should name the theorem and its hypotheses (the L¹((1+|v|²)) closeness and the L^∞ or Casimir conditions) under which the launches h(−T) near f_ε qualify. Only a remark depends on it.
- **F6 (bibliography).** Not checked online. From memory the entries look right. The HRSS reference (ARMA 249 (2025), article 45) should be confirmed before circulation.

### 5.3 Scope, as stated by the authors

All of these are correctly stated in the abstract, Section 10, STATUS and HANDOFF:
- Theorems 1, 2, 3, 4 and 7 are linear statements.
- Theorem 5 gives one gap at t = 0, with no information for t → +∞ and no confinement for t > 0.
- Corollary 6 tests launches only up to the exit time from the phase set.
- Theorem 7 is linear only.
- The `HANDOFF.md` lead (the K − W balance) is heuristic, and the authors' caveats about it are accurate. The particle test is undecided because energy drift exceeds W.

---

## 6. Integrity log

| | Result |
|---|---|
| Start (`scratch/sha_start.log`, 2026-12-17T08:02:02Z) | `shasum -a 256 -c PACKAGE.sha256` in `fable_existence/`: **48/48 OK**. A full digest list of all 48 files was recorded and the snapshot copied to `scratch/snapshot/`. Key pins: `paper/main.tex` 034685b0e6a297120c69dd3fb28466abea63758a455044e5770a758c413d14e9; `paper/main.pdf` fa6ef4740e420f57236312a6ee3807fd194fd512377fd3b4686b3e3b0d452689. |
| End (`scratch/sha_end.log`) | 48/48 OK. The live package's per-file digests are **identical to the snapshot**. `find fable_existence -newer sha_start.log` is empty. |
| git | HEAD `18a647b`; untracked entries unchanged. |
| Writes | Only inside `independent_audit_fable_existence_20261217/`. No registry, handoff, git or package file was touched. |

---

## 7. Impact on Rung 7

**None. Rung 7 remains open.**

What the paper does add:
- instability is generic (open and dense) among compact spherical equilibria;
- every smooth unstable equilibrium is a C^∞ limit of launches whose force at a later time differs modulo rigid motions, so no uniform relaxation rate exists on C^m neighbourhoods up to the exit time;
- near every polytrope with 1 < k < 7/2 there are smooth, connected, uniformly confined equilibria, with growing radial or dipole modes and with undamped linear oscillations.

What it does not do: none of this gives persistent motion of one fixed launch inside one common box for all t ≥ 0, nor a relaxation theorem. The authors' contract table in STATUS is accurate.

As they say, the most useful next step is the fate of h for t → +∞: confinement plus a lasting force gap.

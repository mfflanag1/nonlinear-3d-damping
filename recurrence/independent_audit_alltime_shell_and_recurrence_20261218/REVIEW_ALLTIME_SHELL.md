# Hostile referee review (blind, cross-model): `recurrence/alltime_shell_rigidity/`

*All-time rigidity for spherical Vlasov–Poisson shells* (Conjecture 6). Analytic research draft, 18 December 2026, 18 pp.

| | |
|---|---|
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), max effort, hostile referee |
| Author under audit | Codex GPT-6.3-Astra (per brief); package `producer`: "Codex, alltime_shell_rigidity, 2026-12-18" |
| Protocol | Strictly blind: start hash pin → `paper/main.tex` only → independent derivations and SymPy/SciPy/mpmath scripts → freeze (hashes, read-only) → unblind → replay on a scratch snapshot → end hash pin |
| Timeline | `scratch/blind_timeline_shell.log` (start 15:20:45Z, blind read 15:55Z, freeze 16:37:13Z, unblind after freeze, end pin 16:38:35Z) |
| Isolation | Writes only under `independent_audit_alltime_shell_and_recurrence_20261218/`. No git, network, registry or external-model commands. All Python single-threaded. |

## 0. Hash pins (start = end)

| file | sha256 (start, 15:20:45Z) | end (16:38:35Z) |
|---|---|---|
| `PACKAGE.sha256` | `71ecfff21d002d3166d0897f360ab51858ae23044170f15bb9d154be496f39e0` | identical |
| `paper/main.tex` | `038a4be88ff61c16b05516cafc2719f3712dad1d26651cbcf94743d2fea21e65` | identical |
| `paper/main.pdf` | `f32c5b95339d394fde4a826657db0dc6266bf5aec461b1c15304e687e260ab13` | identical |

The original package is byte-identical to the pre-replay snapshot (`diff -rq`).

## 1. Verdict

**The shell theorem (Theorem 1) and the Sections 2–5 proof survive a hostile blind audit.** I found no fatal error and no substantial gap. Every identity and every power count that the brief flagged was re-derived by hand. Each was then either confirmed exactly by symbolic computation or numerically falsification-tested with controls that have teeth:

- the two anchored averages and their opposite-endpoint derivatives;
- the `u`-cancellation;
- the weighted TT* Lemma 3;
- the volume factors of (3.5)–(3.7);
- the centre input bounds (6.9)–(6.14) and the two tight `h/δ` exponents;
- Lemma 8;
- the sign in (8.2);
- the `L^p` resonance window;
- the endpoint identity (9.2);
- the cutoff pinning.

Theorem 6 (whole star) is correct as stated, conditional on its explicit hypotheses: instantaneous centre control and spectral separation from Λ. Two steps are written as sketches and need expansion (LRG). The exposition needs cleanup.

| Class | Count | IDs |
|---|---:|---|
| **F**: Fatal | **0** | none |
| **SG**: Substantial Gap | **0** | none |
| **LRG**: Locally Repairable Gap | **2** | L-1, L-2 |
| **FS**: Formula/Sign Slip | **0** | none (the package's own self-corrected ½ in (6.7) is confirmed fixed) |
| **ES**: Exposition/Scope | **7** | E-1 … E-7 |

This is a careful audit, not a formal proof certificate. My numerical scripts are falsification tests with self-chosen potentials. They cannot prove an inequality. See §6 for the limits of this audit.

## 2. Independently verified critical steps (blind phase)

The scripts are in `blind_shell/scripts/`, frozen and read-only. Their outputs are in `blind_shell/*_output.txt`.

| Item | What I did | Result |
|---|---|---|
| (2.1) flux, `Y = −∫H`, flow equations | hand derivation | ✔ |
| (2.2) `P''`, `P'''`, ball-average form | SymPy from `U' = μ/r²`, `μ' = 4πr²ρ` (s1) | ✔ exact |
| (2.4) chart identities `u²/2 = (Q−a)(b−Q)D`, `ΩQ_ψ = u`, `Ωu_ψ = 2E−P'` | SymPy plus 50-digit random points (s1) | ✔ (residual < 1e-159) |
| Phase measure `8π²(w/Ω)dψ da db`; `|∂(2E,ℓ)/∂(a,b)| = 2w` | SymPy (s1). Exact Kepler: direct velocity quadrature of J(q) vs (2.5) at 5 radii (s3) | ✔ (rel. diff ≤ 1.3e-5; `m=0` unobserved to 2e-17) |
| (2.6) `(2qY)[a,b,z] = 2(bA_b − aA_a)/d`; `∂_tℓ = 2abA_ab` | SymPy, generic Y (s1) | ✔ exact |
| (2.7)–(2.8) `∂_εQ = Q_ψΞ`, `∂_εu = u_ψΞ + uκ`, `∂_εΩ/Ω = ⟨κ⟩` | finite difference of the actual chart for `P → P + ε2qY`, 3 potentials, 18 angles (s2) | ✔ (≤ 3e-14) |
| Opposite-endpoint formulas for `∂_bA_a`, `∂_aA_b`, `∂_bA_ab`, `∂_bA_b` | SymPy with `Y' = H`, arbitrary `Q(a,b)` (s1) | ✔ exact |
| `u` cancels the angular singularity (Prop 4) | `uQ_ψ/(Q−a) = 2(b−Q)D/Ω` bounded, while the bare factor grows like 1/ψ (25 → 255) (s2) | ✔ |
| (3.2) twist; (3.3) `|Q_b| ≤ C(Q−a)/d`, `|Q_a| ≤ C(b−Q)/d` | numeric (s2): `∂_bΩ = −0.19`, `∂_aΩ = −0.29`; ratios ≤ 1.114 | ✔ |
| Lemma 3 (TT*, amplitude cost, T-weight, interpolation, rescaling) | line-by-line hand check. Symbolic rescaling `L·(x-form) ≡ (3.5)` (s4). Worst-case generalized-eigenvalue test with a nonlinear, time-dependent twisted phase over 36 (n, L, K) cases (s5) | ✔ ratio ∈ [0.35, 2.70], depends only on nL. Negative control (weight 0.9 vs `H^0.55`) grows like `window^0.35` (9.5 → 21.4), so the test discriminates |
| (3.6) scalar bounds | dense grid in (σ, α, N, p) (s4) | ✔ sup ratios exactly `2^{3/2}`, `2^{1/2}` |
| (3.7) volume factors (δ, √W, √Z, `l₀^{−σ}`) and Prop 4 band cost `δ^{5/2−σ}((L/δ)^{1−σ} + (L/δ)^{3/4})` | hand plus SymPy (s4) | ✔ exact |
| Sec. 5 closing (column → retarded, half-line via advanced formula, shear) | hand | ✔ |
| Cor 2 exponents | scaling plus SymPy (s4) | ✔ (see E-5) |
| Prop 5: `dE_Kepler/dε = a+b−Q` (Y = q), `Q_1 < 0`, `Ω_E < 0` | finite difference of the actual Kepler chart, err 1e-16 (s7). `Q_1 = −0.2232`, `Ω_E = −2.595` | ✔ |
| (6.2), (6.7) Cartesian conversion (`ℓ = abD₀` iff `P(0) = 0`; `2ab g_ℓ = v_⊥∂_{v_⊥}g/D₀`) | SymPy (s1) | ✔ |
| Centre twist `P'''(0) = (24π/5)ρ_q(0) < 0` | SymPy (s7) | ✔ |
| (6.3) loss `≤ δ^{−(1−β)/2} ≤ δ^{−1/4}` | grid (s4) | ✔ |
| (6.12) and frame claims | regular-centre potential, ξ = 1e-1…1e-4 (s6 B) | ✔ constants 0.996 / 0.495. `‖∂_ψ(v_re_r)‖_{L²}·ξ^{1/4} ∈ [0.86, 0.91]` (the law is sharp). Upper-turn `h∂_a`(frame)`/√ξ = 0.0317` |
| (6.13)–(6.14) | exact worst-case pushforward norms (s6b). Discretized operator norms (s6 A) | ✔ sup ratios 1.00 and 1.13. Averages ≤ 4.7·bound, with `A_ab` below its exact ceiling `5B_*` |
| **The two tight ξ-exponents** | substituted each case into (3.7) symbolically (ratio ≡ 1, s4) | ✔ `λ − 1/4 − 1/6 = 19/300`, and `λ − σ + 1/24 > 53/3000` for all σ < 0.504. `η = ξ^{1/12}` lies inside the admissible window (0.048, 0.115) |
| Lemma 8 (tails, HS truncation, multiplier convention) | hand | ✔ in outline (L-2) |
| (8.2) prefactor `16π³` and `Im` sign; (8.3) resonance cancellation | SymPy (s1) plus hand | ✔ |
| `L^p` endpoint resonance integrability | hand. Window `1 < p < 50/49` nonempty (s7) | ✔ (thin; E-7) |
| ω = 0 energy argument (Picone; `∫Fv_r² dv = ρ₀`; `P'' − 4πρ₀ = μ₀/r³`) | SymPy Picone (s1). Polytrope quadrature for 4 values of k (s7) | ✔ |
| (9.2) endpoint identity on the whole line | random 5-orbit / 3-output moving-frequency system, t inside and beyond B (s7) | ✔ (err 9e-12) |
| Cutoff pinning `k − 1 < β` | Hölder-quotient slope test (s7). Invariance of the singular locus, tangency gives `∇U = ∇U₀` in the star | ✔ |

## 3. Findings

### L-1 (LRG): the uniformity of ε₁ in Theorem 1 rests on an unwritten device

**Where.** Thm 1 claims "ε₁ depending only on M, r₁, r₂, V, β". §2 supports this with one sentence: "Outside it one may use a point mass for the star, even on an auxiliary annulus extending inside R₀, since S vanishes there."

**Issue.** The buffer `q_- < r₁²/2` must be independent of R₀. Otherwise ε₁ depends on `r₁ − R₀` and on the star's interior field. The device does work. Take `P̃` = point mass M + the shell's own potential. Then:

- (i) `∂_tP̃ = 2qY` with the true `Y`, since the star is static;
- (ii) on `supp S ⊂ {r ≥ r₁}` the true field equals the `P̃`-field, so `(∂_tg)(Φ̃_t) = −Ω̃_t∂_ψ(g∘Φ̃_t)` there;
- (iii) where `P̃ ≠ P`, the function g ≡ 0 for all t, so both sides of (2.8) vanish;
- (iv) (2.1)/(2.5) are chart-independent;
- (v) the compactness argument of §2.1 runs for `P̃` with Kepler limits.

None of this is in the paper.

**Repair.** Add one paragraph making (i)–(v) explicit. The theorem is unaffected.

### L-2 (LRG): Lemma 8 is a sketch

**Where.** The proof of Lemma 8, paragraphs 2–3.

**Issue.** Three claims carry the entire spectral comparison of Theorem 6, and each is asserted in a sentence or two:

- the moving-chart operator `B(t,s)` and the fixed-chart `K(t−s)` agree up to `o(1)`, uniformly for `T ≤ D₀`;
- the ε-angular truncation error is uniform over *moving* charts (not only the fixed chart);
- `𝒦(ω)` is compact, norm-continuous and decays.

The ingredients are all present: Prop 7's uniform tails, the fixed-θ Jensen bound, Hilbert–Schmidt kernels after removing the turning-point neighbourhoods, and the phase error `|Θ − TΩ₀| ≤ D₀·O(ε₀)`. I could assemble them without difficulty. A referee would still require the explicit HS kernel and the uniformity statement.

**Repair.** Write out the truncated kernel and its convergence (about one page). No new idea is needed.

### E-1 (ES): notation overloading

- `D₀` means both the delay parameter (§5, Prop 5, Lemma 8) and `P[0,a,b]` (§6).
- `B_*` means both the interval centre in Lemma 3 and `δ^{−1/2−λ}` in §6.3.
- `A`, `h`, `K`, `S`, `L` and `B` are each reused in three or four meanings, for example `A = ‖S(0)‖∞` in Cor 2, the radius scale in §6.2, the average `A_a`, and the interval endpoint in §9.

This is the main readability hazard of an otherwise tight manuscript.

### E-2 (ES): imported definitions

Conjecture 6 is not stated verbatim; it is imported from internal drafts [P4, P5]. The radial-mode convention comes from [P3]. A reader cannot check that Theorem 1 is exactly Conjecture 6 without the project files. Please state the conjecture in the paper.

### E-3 (ES): (3.4) is terse

The sentence "the angle integral from θ_q to π preserves the factor p under both derivatives" compresses the C² scaled-label estimate, which needs the label derivatives of `θ ↦ ψ` to be `O(min(θ, π−θ))`. The result is correct (I re-derived it), but it deserves three displayed lines.

### E-4 (ES): §10 is not self-contained

It refers to "the audit" for "details and limits of all five experiments". The paper should either summarize the controls or drop the pointer.

### E-5 (ES): Cor 2 proof gaps in wording

The full `C^{1,α}` norm includes `‖S‖∞ = A`, which is fixed by transport. Its smallness on a tail follows only from compact support: `A ≲ ‖∇S‖∞ ≲ N`. The proof does not say this. Backward uniqueness for classical VP is sketched in one sentence. It should also be said that `c_{α,β} → 0` as `α ↓ 1/2`, because `ε₁(α)` degenerates.

### E-6 (ES): Theorem 6 is conditional

Theorem 6 uses two hypotheses that do not follow from the `C^{1,β}` smallness:

- Instantaneous centre control `|∂_rρ_S| ≤ ε₀r`. `C^{1,β}` gives only `O(r^β)`, and without it `ρ_{S,q} ~ r^{β−1}` breaks (6.3).
- Spectral separation from Λ, which is not shown to be empty.

The paper, STATUS and HANDOFF all say this honestly. The phrase "0 < r < 1" in (i) is unit-dependent; "near the centre, r < r₀" would be cleaner.

### E-7 (ES): thin margins

All constants are finite, but the margins are small:

- The ξ-exponents are 19/300 ≈ 0.063 and ≥ 53/3000 ≈ 0.018. Their geometric constants are ≈ 23 and, through `(h/Q_*)^{1/50}`, ≈ 73.
- The admissible σ satisfies σ < λ + 1/24 ≈ 0.5217. The paper's 0.504 leaves room.
- The Lemma 9 `L^p` window is `1 < p < 50/49`.

Any future revision that loses an ε-power anywhere in §6 will break the centre argument. I suggest the authors record these margins in the paper, as the package AUDIT already does.

**No FS.** I recomputed the constants `8π²`, `16π²`, `16π³`, `24π/5`, the Jacobian `2w`, the sign of `Im`, `Q₁ < 0` and `Ω_E < 0`, and every exponent in §§3–6. All agree.

## 4. Replay on a scratch snapshot (post-unblinding)

`scratch/snapshot_alltime_shell_rigidity/` is a `cp -Rp` copy, verified identical by `diff -r` before replay. I read `verify/reproduce.sh` first. It creates a `.replay.*` work directory inside the package root, which is why it was run only on the copy. The five diagnostics only set thread environment variables; there is no file or network I/O.

| Check | Result |
|---|---|
| `shasum -a 256 -c PACKAGE.sha256` | **17/17 OK** (on the snapshot during replay, and independently on the original afterwards) |
| diagnostics response, echo, center, gradient_echo, identities | 5/5 "Matches stored diagnostic" (Python 3.10.14, NumPy 2.2.6) |
| pdfLaTeX ×3, warning/box scan, `??` scan | clean; 18 pages, letter |
| PDF | "Rebuilt PDF matches byte for byte" |
| **Independent auditor rebuild** (own 3 passes, `SOURCE_DATE_EPOCH=1797595200`, `FORCE_SOURCE_DATE=1`) | sha256 `f32c5b95…ab13` = original; `cmp` identical; 0 warnings |
| exit status | 0 |

## 5. Post-unblinding reconciliation

- The package AUDIT.md records a self-corrected extra ½ on the transverse term of (6.7). My blind SymPy check (s1) confirms the published (6.7) is correct.
- AUDIT and HANDOFF name (3.5)–(3.7), (6.9)–(6.14), the two `h/δ` exponents, Lemma 8, (8.2), the `L^p` resonance and (9.2) as their highest risks. These coincide with my blind targets, and my independent checks of each pass.
- Their stated margins (`12/25 − 1/4 − 1/6`, and `12/25 − σ + 1/24` for σ < 0.504) agree with mine.
- STATUS describes the smallness as depending on "box, mass and exponent". That is consistent with Theorem 1, and L-1 stands.
- Their `center.log` reports opposite-endpoint scaled derivatives of about 121 against anchored ones of about 3.8e5 at scale 2⁻¹³. These are absolute numbers for a fixed-geometric-angle probe. My normalized tests (s6, s6b) are the relevant scale-invariant check and show bounded ratios.
- **No blind finding changed after unblinding.** Final counts: F = 0, SG = 0, LRG = 2, FS = 0, ES = 7.

## 6. Limits of this audit

- The numerical work consists of falsification tests on auditor-chosen potentials: perturbed Kepler, an exact Kepler chart, a regular cubic centre and polytropes. None of it is a certificate. In particular s5 tests Lemma 3 on one family of nonlinear, time-dependent phases. It cannot rule out pathological phases inside the hypotheses, although the hand proof covers those.
- The ε-uniformity in Lemma 8 and the compactness of `𝒦(ω)` were checked in outline only (L-2).
- I did not re-derive (3.4)'s `C²` bound in full detail beyond the arctangent scaling (E-3).
- I did not check Conjecture 6's original wording (E-2).
- No proof assistant was used.

## 7. Artefacts

| path | sha256 |
|---|---|
| `blind_shell/BLIND_NOTES_SHELL.md` (frozen 16:37:13Z) | `a8cdd755d62ec6e41d66a084b9a88ab8f7b6c702be1a08b66dd5111beb70a021` |
| `blind_shell/scripts/s1…s7` and outputs | listed in `scratch/blind_timeline_shell.log` (STEP 3) |
| replay stdout | `scratch/replay_shell_stdout.txt` |
| independent rebuild | `scratch/rebuild_shell/main.pdf` |

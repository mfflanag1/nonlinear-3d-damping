# REVIEW — Frontier C · Shot 7 (`frontier_c_delayed_echo_closure`)

**Strict blind hostile cross-model audit.** Auditor: Claude Opus 5.5. Paper author: GPT-6.3-Astra max.
**Target:** `recurrence/frontier_c_delayed_echo_closure/` (READ-ONLY throughout).
**Audit directory:** `recurrence/independent_audit_frontier_c_shot7_20261218/` (all outputs are here and nowhere else).
**Manuscript:** `paper/main.tex`, sha256 `23cd59d7…5506c0`, 4100 lines, 52 pp., 34 numbered results, 93 labeled equations.

---

## 0. Verdict

**MAJOR REVISION REQUIRED — no fatal finding (F = 0). One error cluster: 1 LRG + 2 SG + 1 FS.**

1. **No result is shown false.** 24 of the 34 results are verified with no dependence on the defective lemma: 23 outright, plus Corollary 18 except its last clause. This includes the whole of §6 (Theorem 20, full-Casimir-leaf nonuniqueness), Theorem 23, §§7–10 and Appendix A.

2. **One error cluster (finding A).** It traces to a single false intermediate estimate: the small-speed TT\* kernel and its Schur norm in the proof of (5.4) `sampling` (L823–831).
   - **Claimed:** the kernel decays at the scale |ξ||r−r′|/d₁³, with norm C d₁^{p+5/2}|ξ|^{−1/2}.
   - **Actual scales:** |ξ||r−r′|/d₁ and d₁^{p+3/2}|ξ|^{−1/2}. This is confirmed analytically, since in the exact local turn model the operator is a convolution. It is also confirmed numerically for a real Plummer potential (c04).
   - The false norm is used in exactly three places:
     - **A1 (LRG):** proof of (5.4).
     - **A2 (SG):** the d_N = N^{−1/2} gain in Lemma 9 / (5.2) `oneband`.
     - **A3 (SG):** the D^{1/2} bound in (5.13) `units` of Lemma 11.
   - **Theorem 1's 7/13 power depends on A2 and A3.** Proposition 12 depends on both, so the power is *not established by the manuscript as written*. It reaches Theorem 1 via Prop 12 → Cor 13 → Thms 14, 16, Cor 18 (last clause), Prop 21, Thm 22.
   - **The statements are supported.** In each case the *statement* is supported by worst-case operator-norm numerics (c05). Repair routes exist (§3), so the expected outcome is a repaired proof, not a retraction.

3. **Package integrity: perfect.** The replay was clean, in an isolated snapshot with the matching toolchain:
   - 15/15 manifest hashes and 15/15 read-only inputs match;
   - 127/127 exact checks and 68/68 adversarial pairs pass;
   - the 52-page PDF rebuilds **byte-identical**, with 0 final warnings.

   One package-level FS: the exact check `identities.py:355` ("TT star kernel mass in speed") hard-codes the false exponent 5/2. Its "altered control" is the *correct* value 3/2. The diagnostic suite therefore certifies the error instead of catching it.

4. **Rung 7 scope: zero overclaiming.** Rung 7 is declared open in STATUS, milestone.json, HANDOFF and the abstract ("Neither unweighted selection nor open-set convergence is proved"). The only scope correction needed (FS-1) concerns the advertised *7/13 improvement*. Until A2 and A3 are repaired, it should be labelled conditional.

---

## 1. Finding-code rubric (fixed before reading; recorded in `blind/BLIND_NOTES.md` header)

| Code | Meaning |
|---|---|
| **F** | Fatal: a stated result is false, or its proof is irreparably broken |
| **SG** | Significant gap: a proof step is missing or incorrect, but plausibly repairable; the result is not established as written |
| **LRG** | Local repairable gap: a small missing or incorrect argument with a routine fix; the result stands |
| **FS** | Framing/scope: claims stronger than proved, or misleading wording or artifacts |
| **ES** | Editorial slip: typo, constant, cross-reference, notation |
| V / V\* | Verified / verified *conditional on repairing A2 + A3* (the result depends on Prop 12) |

---

## 2. Findings

### A1 — LRG — proof of (5.4) `sampling` (Lemma 9, L815–839)

**What the paper claims (L823–831).** For a speed piece v_λ ~ d₁ near a simple turn, at fixed j:

> |∂_E(τ(r)−τ(r′))| ≍ |r−r′|d₁^{−3} … two integrations by parts in E … bound the kernel by C d₁^{2p+2}(1+|ξ||r−r′|/d₁³)^{−2} … Schur's test gives norm C d₁^{p+5/2}|ξ|^{−1/2}.

**Why it is false.** The paper itself states two facts:
- the E-support of the piece at fixed r has length O(d₁²);
- each E-derivative of the amplitude costs C d₁^{−2} (L807–809).

Each integration by parts therefore gains only d₁^{−2}/(|ξ||r−r′|d₁^{−3}) = d₁/(|ξ||r−r′|), not d₁³/(|ξ||r−r′|). Equivalently, over the support of length d₁² the phase changes by only |ξ||r−r′|/d₁. The correct sizes are:
- kernel: C d₁^{2p+2}(1+|ξ||r−r′|/d₁)^{−2};
- Schur norm: **C d₁^{p+3/2}|ξ|^{−1/2}**, for |ξ|d₁ ≳ 1.

**Exact counterexample.** In the local model v² = 2(E−r) (a linear turn), τ(r,E) = v(r₀,E) − v(r,E). The piece operator is therefore a unimodular multiplier times a convolution, and its norm is exactly sup_ω|k̂(ω)| with k̂(ω) = ∫χ(v/d₁)v^{p+1}e^{−i(ξv+ωv²/2)}dv. Stationary phase gives ≍ d₁^{p+3/2}ξ^{−1/2}.

**Numerical confirmation (c04).**
- ‖T‖/(d₁^{p+3/2}ξ^{−1/2}) stays flat at 3–8 for p = −1, 0, 1, ξ = 200 and 800, and d₁ = 0.4 → 0.025.
- ‖T‖/(d₁^{p+5/2}ξ^{−1/2}) grows like 1/d₁, by up to 17.8× over the range.
- The T\*T kernel normalised by the paper's profile grows from 3·10³ to 6·10⁶. Normalised by the corrected profile it stays at 44–88.
- With the Plummer potential at j = 0.3 (outer turn, real SVD lower bound), σ_max/(d₁^{5/2}ξ^{−1/2}) = 28 → 163 as d₁ = 0.16 → 0.02. No constant C can work.

**Consequence for (5.4).** With the correct norms, the paper's dyadic triangle-inequality sum ("even after a derivative divided by |ξ| the dyadic norms sum", L835–836) fails for p = 0 at speeds d₁ ≲ |ξ|^{−1}. There each piece costs ~|ξ|^{−1}, and there are infinitely many pieces.

**Fix (routine).** Treat the speeds v ≲ |ξ|^{−1/2} by direct sampling. Each radius meets at most one sample there, because the E-length is ≲ ξ^{−2} while the sample spacing is ~1/ξ. This costs ≲ |ξ|^{−3/2−p}‖g‖. The corrected TT\* bound handles the rest.

The **statement** (5.4) holds. c05-B gives σ√ξ = 0.19–0.25 for ξ = 4…512, at fixed j, which is an upper bound for the j-integrated trace.

### A2 — SG — the d_N = N^{−1/2} gain (Lemma 9 last part, L853–879; used in (5.2) `oneband`)

**What is written.** The argument uses the primitive W_N, applying p = −1 "piecewise" above speed 1/|ξ|, and bounds the result by C|ξ|^{−1/2}‖W_N‖₂ Σ_{d₁≳|ξ|^{−1}} d₁^{3/2}(1+d₁^{−1}+|ξ|^{−1}d₁^{−2}).

**What goes wrong.** The factor d₁^{3/2} = d₁^{p+5/2} at p = −1 is the false norm. With the correct d₁^{1/2}, the sum is ≍ |ξ|^{1/2}. After the factor |ξ|, the written argument then gives |ξ|N^{−1}‖g‖, which is O(1) at |ξ| ~ N. **There is no gain.**

Proposition 12 *requires* this gain. Its telescoping over M < N ≤ N_* costs d_N√N e + (R + R^{3/2}/N)e² per dyadic N, and is O(e) only if d_N = N^{−1/2}. With d_N = 1 it becomes ~√R e.

**Status of the statement: supported (c05-A).** On a fixed-j Plummer slice, using the full Fourier-Gram SVD of the sampled trace of g ↦ (φ_N − φ_{N/2}) ∗ g:

| N | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| sup_{ξ≤2N} σ · √N | 0.122 | 0.135 | 0.143 | 0.149 | 0.153 |

The successive ratios 1.107, 1.059, 1.042, 1.027 are converging, which is consistent with C·N^{−1/2}. As a negative control, φ_N alone at ξ = 1.5 is flat in N (fitted exponent 0.011).

**Repair routes.**
- **(i)** Split at speed d_* = max(|ξ|/N, |ξ|^{−1}). Use p = 0 (corrected) below d_* and W_N with p = −1 above it. The cutoff-derivative term is controlled by ‖W_N‖_∞. Each part is ≲ N^{−1/2}.
- **(ii)** Use the time-limitation/strip argument described under A3.

**Classification: SG.** The proof as written is invalid at a load-bearing step, but the statement is supported and the repair is plausible.

### A3 — SG — second bound of (5.13) `units`, ‖∇_λ q_i‖ ≲ D^{1/2}e_i (Lemma 11, L1239–1250)

**What goes wrong.** The display C D^{1/2} Σ_{d₁≳D^{−1}} d₁^{3/2}(1+d₁^{−1}+D^{−1}d₁^{−2}) ≲ D^{1/2} again uses the false norm. With d₁^{1/2}, the written argument gives only **D e_i**.

This is not cosmetic. In the cross-term integration by parts (L1286–1310), ‖∇q_i‖‖q_j‖/(D|i−j|) would become D^{−1/2}e_ie_j/|i−j| instead of e_ie_j/(D|i−j|). That would destroy the D^{−1/2} in (5.12) `movingtime`, and with it the exponent bookkeeping of Prop 12, i.e. 7/13 itself.

**Status of the statement: supported.**
- **c05-C (exact Toeplitz model, fixed j):** the sampled p = −1 trace has norm² ~ log ξ/ξ, with norm·√(ξ/log ξ) = 1.20 → 1.11 for ξ = 64…1024. After the factor |m| ~ D this gives **D^{1/2}(log D)^{1/2}** at fixed j, not D. So even the crude fixed-j route loses only √log D. That would perturb the log exponents (40/13, 47/13) but not 7/13.
- **Proposed clean repair (no derivative loss).**
  1. Write the time-limited input through a reproducing cutoff φ̂.
  2. Use Σ_m|φ̂(mΩ(λ) − ξ′)| ≤ C pointwise.
  3. Use that on the strip |mΩ − ξ′| ≲ 1 the m-th operator equals T_{ξ′} times a bounded smooth factor.

  This bounds the label-integrated trace by the *continuous* norm Σ_{d₁} d₁^{1/2}D^{−1/2} ≲ D^{−1/2} (convergent for p = −1), giving D^{1/2}e_i.

**Classification: SG.** The written proof fails, the statement is plausibly true, and a repair is sketched but not carried out.

### FS-1 — FS — status of the advertised 7/13 power and of one package diagnostic

- **The 7/13 claim is stated as established.** The abstract (L76–78: "lowers the passage power from 3/5 to 7/13 up to logarithms"), STATUS.md ("Passage power … This improves 3/5"), milestone.json ("Improves the conditional passage power to 7/13 up to logarithms") and HANDOFF §2 all present the 7/13 power as established. Given A2 and A3 it should read "conditional on Lemma 9 (d_N gain) and Lemma 11 (units), whose proofs need revision". The γ = 1 crossing bound and every result marked V below are unaffected.
- **`verify/identities.py:355` encodes the error.** It reads `pair("TT star kernel mass in speed", Q(5, 2), (Q(2)+3)/2, (Q(2)+1)/2)` (log line 56: "PASS TT star kernel mass in speed | altered control rejected"). It asserts the false exponent 5/2 = (2+3)/2, and its "rejected" altered control (2+1)/2 = 3/2 is the correct exponent. It should be inverted or removed, and the AUDIT.md sentence "Every pair requires agreement and rejection of a changed calculation" qualified accordingly.
- **The package's own audit did not catch the issue.** HANDOFF §2 and AUDIT.md ("use the fixed-energy Schur estimate on small speeds before transforming") describe the A2 and A3 routes as sound.

### Informational (not findings; stated in the paper's own scope)
- All forward estimates assume a common future phase box and spherical force for all t ≥ 0 (L97–98, STATUS "Decision boundary"). This is stated explicitly and consistently.
- The modulus constant in Lemma 10 depends on the launch C¹ norm (L1092–1093). This is stated.
- The kinetic indices k ∈ (1, 3/2) ∪ (3/2, 2) are consistently excluded from Theorem 32, as in the abstract ("At kinetic indices 3/2 and 2").
- **ES:** none recorded. No typos, wrong constants or broken references were found. c00 confirms all 329 `\ref`/`\eqref` resolve, there are no duplicate labels, and 9 equation labels are unreferenced, which is harmless.

---

## 3. Result-by-result verdict table (34/34)

The blind verdicts (`blind/BLIND_VERDICTS.md`, frozen before unblinding) are unchanged by Phase B. "Line" is the `\begin` line in main.tex.

| # | Result | Label (line) | Code | Basis of verdict / independent checks |
|---|---|---|---|---|
| 1 | Theorem 1 | `weight` | **V\*** | Exponents 7/13, b > 47/13 = 40/13 + 7/13 and region I(I+j)² ≤ Cδ² re-derived (c07). Depends on Prop 12 ⇒ A2, A3 |
| 2 | Lemma 2 | `transfer` | V | Schwartz ratio (1−χ̂)/(1−K̂₀)ⁿ, weighted Young, Jensen; (old) proved in App. A |
| 3 | Lemma 3 | `regular` | V | Chart regularity re-derived |
| 4 | Proposition 4 | `compare` | V | Full chain to 1/16 re-derived |
| 5 | Theorem 5 | `flux` | V | Adjoint flux identity, ζ̂ band argument |
| 6 | Lemma 6 | `normal` | V | Sign bookkeeping, (parts) consistent |
| 7 | Proposition 7 | `remove` | V | (visible) re-derived; mass flux 8π²∫jwf |
| 8 | Proposition 8 | `block` | V\* | (5.1) `work` needs only (5.4): LRG A1. (5.2) `oneband` needs A2 |
| 9 | Lemma 9 | `tracegain` | **SG** | A1 (LRG): kernel/Schur norm false (c04). A2 (SG): d_N gain proof invalid, statement supported (c05-A). Angle-derivative bounds, W_N bounds and turn-term cancellation verified (c03) |
| 10 | Lemma 10 | `modulus` | V | Hölder-½ density modulus; turn formulas; C\|h\|log(2/\|h\|) (c06) |
| 11 | Lemma 11 | `vartrace` | **SG** | A3: second bound of (5.13) as written gives D, not D^{1/2}. Statement supported up to √log at fixed j (c05-C). First and third bounds, cross-term structure and fixed-r endpoint cancellation verified (c03) |
| 12 | Proposition 12 | `second` | V\* | All scale identities verified (c07): √S z̄ = R^{−7/6}, L^{5/2}√D z̄ = D^{−3/2}, L^{3/2}z̄^{2/3} = R^{−1/9}D^{−7/6}, total R^{7/6}D^{−1/2}; 𝔡 ≲ L^{−1}. Needs A2 (telescoping) and A3 |
| 13 | Corollary 13 | `tail` | V\* | q = 7/6, γ = 7/13, R = T^{6/13}x^{−3/5}, p = 13/10, b > 47/13; crossing T^{7/20}E^{13/20} ⇒ c(1+t−s)^{−7/13}log^{−40/13} (c07) |
| 14 | Theorem 14 | `cross` | V\* | (localwork) with R = L^{6/13}ℓ^{12/13} (c07). The γ = 1 version is independent of A |
| 15 | Proposition 15 | `thin` | V | Thin-set measure; I(I+j) ~ h₀² |
| 16 | Theorem 16 | `intervals` | V\* | γ = 7/13 part via Thm 14 |
| 17 | Theorem 17 | `layer` | V | I(I+j)² ≤ Cδ², label volume δ²log; Green kernel, Hermite–Genocchi, ∂_cQ_* ≤ −min(−q′)/3 (c06) |
| 18 | Corollary 18 | `diam` | V (last clause V\*) | δ^{11/6} two-regime layer integral, δ^{11/15} force (c07) |
| 19 | Proposition 19 | `core` | V | C₁ = 2^{3/2}8π/3, (3C₁/4)𝒜, 𝒜² = π∫, exact quadratic core 4π(G + r²H₀) = 3ω² (c08) |
| 20 | Theorem 20 | `family` | V | (6.1) `nullop` L p(W) = 6p″ + 4Wp‴ + lp⁗; zero density; σ(60As − 168s² − 24ν²); fold 504 − 336s; equal motion of both inverse branches preserves every level measure, while a single-branch shift fails (c12); (6.3) `walls` (c12); Poisson inversion at fixed labels before level restriction; signed IFT weight; energy and virial (c08, c12) |
| 21 | Proposition 21 | `active` | V\* | Logic verified; uses the Cor 13 tail |
| 22 | Theorem 22 | `arc` | V\* | ∫C₀dβ = 0, v′(0) < −1, three-part slice structure, IBP ∫Y₀C₀ = ∫ΠZ ∂ᵤb (c12); ∫Ω̇C₀dβ = −⟨Z,(1−L)Z⟩_H < 0 re-derived ((1−L)Z = U_{∂ᵤb}, gap ≥ 1/8). The arc algebra itself is fully V; only the weighted machinery is conditional |
| 23 | Theorem 23 | `sorted` | V | Bathtub rearrangement + J(P₁) − J(P₀) ≥ ‖D‖²/32; uses only (SQ), the unweighted square cost |
| 24 | Proposition 24 | `hidden` | V | L(abc) = 40c, L(a²c) = 0, L(12acE) = 240c; (7.2) = −480 sin2t ∫c²ρ, exact with Gaussian ρ (both sides −360π³sin2t) (c09) |
| 25 | Theorem 25 | `test` | V | Free harmonic density formula; (1−K_τ∗)ⁿt^{2n} = (2n)!(−μ₂τ²/2)ⁿ for n = 1…4 (an odd kernel is rejected) (c09) |
| 26 | Proposition 26 | `virial` | V | V̇ = 2ℰ + ‖U‖²/2; Z_ψ variance identity |
| 27 | Proposition 27 | `source` | V | (coeff), (volterra), symbol mΩ/(mΩ−z) |
| 28 | Theorem 28 | `reset` | V | Delayed 𝔄_R reduction, absorption; quantifier order (R, then δ) explicit |
| 29 | Lemma 29 | `sweep` | V | Jacobi fields, isolated conjugate times |
| 30 | Corollary 30 | `recentop` | V | Exceptional radii O(δ^{1/3}); boundary continuity of M |
| 31 | Proposition 31 | `modes` | V | Im⟨MD,D⟩ resonance exclusion; g_m formula |
| 32 | Theorem 32 | `hilbert` | V | Weighted Hardy on √(c−a)D_m; vacuum cutoff of p_* (k > 2, k = 2 log, k = 3/2). Lane–Emden p = 3: u̇, v̇, S = y¹⁰/(16u³v²)·B, B = 148s²/35, Sylvester resultant exact, no root in (0,3), endpoint G formulas, 319/315, I < 11/50, J < 2/25, u(1 + 31u − 12u²). Numerical star: one sign change of B and G(R²) > G(c). k = 2 coefficient C(10,5)4^{−5} (c10) |
| 33 | Theorem 33 | `cascade` | V | Period expansion (π/√b₂)(1 − 3b₃(a+c)/(4b₂)). (10.3) `echovertex` for both background signs. Focus mS/(m−1); the conjugate focus mS/(m+1) < S is causally suppressed. Chain to (p+1)T, output ≥ cT^{p−1}, C_m = sin(mθ)/(πm), sparse seed with T_{i+1} ≥ T_i^{2p+3} giving infinite delayed L²_t for every fixed R, n (c11) |
| 34 | Lemma 34 | `poly` | V | Unimodular spectrum of R^{−1}DΦ_{T_r} ⇒ (1+n)⁵ |

**Tally (34):** V = 23 · V with last clause V\* = 1 (Cor 18) · V\* = 8 (Thm 1, Prop 8, Prop 12, Cor 13, Thm 14, Thm 16, Prop 21, Thm 22) · SG = 2 (Lem 9, Lem 11) · F = 0. The LRG A1 sits inside Lemma 9.

---

## 4. Answers to the five requested focus items

- **(a) Theorem 1 and §§4–5.**
  - *Correct:* Lemmas 10–11's L¹ translation modulus O(h log(2/h)). The Prop 12 parameters M ~ R^{1/3}, S = R/D, L = R^{2/3}/D, D₀ = a_P f̃ W and the bound O(log²(2+R)(√(TE_J/R) + R^{7/6}E_J)). R ~ T^{6/13}log^{12/13}, the 7/13 exponent, b > 47/13 and the crossing cost c(1+t−s)^{−7/13}log^{−40/13}. All are correct *as bookkeeping* (c07).
  - *Turning-radius endpoint cancellation between both legs:* **correct** (c03). The full-circle form equals the two-leg form, and the W_N integration by parts has no turn terms. The fixed-r derivative of the sine coefficient matches finite differences to 2.7·10⁻⁸, while a cos negative control fails by 15%.
  - *Small-speed estimate:* **incorrect** (finding A). Statements A2 and A3 remain supported.
- **(b) §6, Theorem 20.**
  - *The zero-density oscillator fold (6.1):* verified.
  - *The equal motion of both inverse branches:* verified. It preserves every level measure exactly, while a single-branch shift fails.
  - *Poisson inversion before level restriction:* verified (the IFT on radial C² potentials at fixed labels). **V.**
- **(c) Prop 21, Theorems 22–23.**
  - *The signed Poisson-feedback identity:* ∫Ω̇C₀dβ = −⟨Z,(1−L)Z⟩_H < 0 together with ∫C₀dβ = 0 is verified (c12 plus hand derivation).
  - *Sorted joint-law stationarity under the unweighted square cost:* verified (Theorem 23 uses only (SQ)).
  - *Status:* Theorem 22 is V\* only through Prop 21's use of the weighted tail.
- **(d) Prop 31 and Theorem 32.** The Hilbert-to-L¹ bridge at k = 3/2 and 2 ≤ k < 7/2, the weighted Hardy inequality on √(c−a)D_m, and the vacuum cutoff of p_* are verified, including all the Lane–Emden index-3 algebra (c10). **V.**
- **(e) Theorems 28 and 33.**
  - *The delayed 𝔄_R reduction:* verified.
  - *The order-p ≥ 2 ordered Poisson echo:* verified, with next focus mS/(m−1) and the conjugate chain causally suppressed. The C¹ seed gives output ≥ cT^{p−1} near (p+1)T and infinite delayed L²_t norm for every finite R.
  - *Scope:* the theorem's own limitation ("one ordered term … do not assert a divergent exact solution") is accurate. **V.**

---

## 5. Independent check summary (Phase A, blind; frozen and hashed before unblinding)

Every script is single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`) and runs with `python3 -B`. There is no `/tmp`, no network and no randomness. Run with `blind/run_all.sh`, which takes about 61 s; all 13 checks PASS. Logs are in `blind/logs/`.

| Script | Target | Result | Negative control |
|---|---|---|---|
| c00_inventory | 34 results, 93 eq. labels, 137 labels, 329 refs all resolved, no duplicates | PASS | injected bogus ref detected |
| c01_radial_calculus | 2B″ = 4πρ + m/r³; ṡ² = 4(2Es−B−j²); π/√a; 8π²j dj dr dw; 16π³; \|Y(r)\| ≤ r^{−1/2}‖Y‖ | PASS | 3B″ and 4π² rejected |
| c02_variation_numeric | a_P = dI/dE = T_r/2π; Hellmann–Feynman ∂E = ΠD; ∂I = a_P(D − ΠD) (Plummer) | PASS (≤ 1e−9) | ΠD → D(x) rejected |
| c03_leg_endpoint_cancellation | two-leg = full circle; W_N IBP without turn terms; fixed-r derivative of the sine coefficient | PASS (2.7e−8) | cos version fails by 15% |
| **c04_kernel_counterexample** | **the (5.4) kernel/Schur norm: exact convolution model + Plummer SVD** | **PASS: paper's d₁^{p+5/2} FALSE, d₁^{p+3/2} confirmed** | bulk d₁ scale agrees |
| **c05_sampled_trace_norms** | **d_N gain (A2), (5.4) ξ^{−1/2}, p = −1 sampled trace (A3)** | **PASS: statements supported** | φ_N alone does not decay |
| c06_turn_algebra | chord identities, Q factorisation, Q_c, turn Jacobian, Hermite–Genocchi, Green kernel, mass-one measure, (I_P)_j → −½ | PASS | factor-2 and +Q/H rejected |
| c07_exponents | all rational exponents of Prop 12, Cor 13, Thm 14, Cor 18, (conc) | PASS (0 BAD) | q = 6/5 changes the threshold |
| c08_nullop_core | (6.1) on Wⁿ, zero density, invariance, σ-correction, fold, Prop 19 constants | PASS | 5p″ and 60A = q₀ + 500 rejected |
| c09_hidden_filter | Prop 24 exact, Thm 25 filter identity and free density | PASS | 48c and odd kernel rejected |
| c10_lane_emden | Thm 32 p = 3 algebra, resultant, endpoint comparison, numerical star | PASS | 39 → 38 and 320/315 rejected |
| c11_cascade_algebra | Thm 33 period expansion, echo vertex (both signs), foci, T^{p−1}, sparse seed | PASS | focus mS/(m−2) rejected |
| c12_branch_shift_arc | equal-branch invariance, (6.3), Thm 22 slice structure and IBP | PASS | single-branch shift rejected |

Two errors in my own blind scripts were fixed during Phase A. Both are disclosed in `BLIND_NOTES.md`; neither was a paper issue:
- c10 initially used a wrong series coefficient for A(r) in *my* ODE initial data, which produced a spurious B sign change near r = 0.
- My first hand guess for the conjugate echo-vertex coefficient flipped the wrong term. The symbolic result agrees with the paper.

---

## 6. Phase B — unblinded replay and scope alignment

**Isolation.**
- The package (15 artifacts + `PACKAGE.sha256`) and the 15 read-only inputs were copied into `replay/tree/` with mirrored relative paths. This lets `guard.py inputs` resolve `../…` inside the audit directory.
- `verify/reproduce.sh --with-inputs` was run from `replay/tree/frontier_c_delayed_echo_closure/`, with `PYTHON=/opt/homebrew/bin/python3.15`.
- The script confines HOME/TMPDIR/XDG/TEXMF to its private `.replay.XXXXXXXX` directory, which it removed on exit.
- The snapshot re-hashed identically afterwards (`replay/SNAPSHOT_SHA256.txt`).

**Toolchain.** It is identical to `verify/build.log`: Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026) and pdfinfo 26.02.0.

| Required item | Result |
|---|---|
| 15 PACKAGE.sha256 hashes | **15/15 match**: by `guard.py package` in the snapshot, *and* independently against my pinned start hashes of the originals |
| 15 read-only inputs (INPUTS.sha256) | **15/15 match**: by `guard.py inputs` before and after the build, *and* independently by hashing the original sibling files |
| 127 exact checks | **127/127 PASS**; replayed log byte-identical (`cmp`); 127 unique `PASS` lines + 1 summary |
| 68 adversarial pairs | **68/68 PASS**; replayed log byte-identical; 68 unique `PASS` lines + 1 summary |
| PDF rebuild | **52 pages, byte-identical**, sha256 `d7adc174…c84ec5`. Confirmed by `guard.py build` and by my own separate `build.sh` run plus `cmp` |
| Warnings | **0**: final pass; 0 warning and 0 over/underfull lines in my independent `main.log` scan. The first pass has the usual unresolved-reference warnings only |
| 34 results / 93 equation labels | confirmed by guard.py (aux and text) and independently by c00 |
| Replay output | "Serial replay passed. Diagnostics supply no proof inputs.", exit 0, 3.05 s |

**Scope alignment (Rung 7): ZERO overclaiming on Rung 7.**
- STATUS: "**Rung 7 remains open.**"
- milestone.json summary: "Rung 7 remains open."; `unfiled: true`, `review.status: pending`.
- Abstract: "Neither unweighted selection nor open-set convergence is proved."
- STATUS "Decision boundary": the stationary arc and the ordered echo terms are explicitly *not* a negative witness.
- Theorem 33 and HANDOFF §3: the ordered lower bound "does not answer" cancellation in the full response.
- Every forward result is stated under the common-future-box hypothesis.

The single correction is **FS-1**: the "7/13" headline must be made conditional until A2 and A3 are repaired.

**What the package's own audit says about the defect.** AUDIT.md and HANDOFF §2 describe exactly the A2 and A3 routes as sound: "The spatial primitive permits the p = −1 version on speeds above 1/|ξ| … This gives N^{−1/2}", and "the angular band D has bounds D^{−1/2}, D^{1/2}, 1". The falsify checks on the moving-turn derivative and the inverse-cube flight gradient are correct, and agree with my c03. Those checks do not test operator norms, however, and `identities.py:355` hard-codes the false 5/2 (FS-1).

**Blind vs unblinded.** Phase B changed no verdict. It added only the package-level part of FS-1, the diagnostic that encodes the false exponent.

---

## 7. UTC timeline

| UTC | Event |
|---|---|
| 2026-12-19T00:53:51Z | Audit dir created; START SHA-256 and stat (size, mtime) of all 16 target files pinned (`hashes/START_*.txt`) |
| 00:54 → 01:20Z | **Phase A (blind)**: main.tex read in 15 chunks of ~250–300 lines (L1–4100); notes appended per chunk (`blind/BLIND_NOTES.md`). Only `paper/main.tex` was opened |
| 01:20 → 01:42Z | Blind scripts c00–c12 written and run, single-threaded; c04 and c05 settle finding A; `BLIND_VERDICTS.md` (34/34) written |
| **2026-12-19T01:42:23Z** | **BLIND FREEZE**: 29 files in `blind/` hashed (`hashes/BLIND_FREEZE_SHA256.txt`, file sha256 `90559290…ffea84b`) and made write-protected |
| **2026-12-19T01:42:29Z** | **UNBLIND**: first read of reproduce.sh, build.sh, PACKAGE.sha256, INPUTS.sha256 and milestone.json; then STATUS, HANDOFF, AUDIT, build.log, guard/identities/falsify |
| 01:43:35Z → 01:43:38Z | Snapshot replay `reproduce.sh --with-inputs` (exit 0) |
| ~01:44Z | Independent rebuild into a private `.work` (removed afterwards); `cmp` byte-identical; label map from aux |
| 2026-12-19T01:44:37Z | END SHA-256 and stat of the target taken (`hashes/END_*.txt`); identical to START |
| after report | Final re-verification of the target, the 15 sibling inputs and the blind freeze, appended in §9 |

---

## 8. Start/end hash table: zero mutation of the target

The end hashes were taken at 2026-12-19T01:44:37Z and re-verified after this report was written (§9). Size and mtime (`stat -f '%N %z %m'`) are also identical (`hashes/START_STAT.txt` = `hashes/END_STAT.txt`).

| File | START sha256 (00:53:51Z) | END sha256 | = |
|---|---|---|---|
| HANDOFF.md | 0dec0544223c81e899d397a0f89909181f0359238311096789a0471ab25506c0 | 0dec0544223c81e899d397a0f89909181f0359238311096789a0471ab25506c0 | ✓ |
| milestone.json | e23893a36d97cbd71575d4c8572126e63dd57a771520003f4f50ed6e58ce4336 | e23893a36d97cbd71575d4c8572126e63dd57a771520003f4f50ed6e58ce4336 | ✓ |
| PACKAGE.sha256 | 31abbadb125be644ff5376670528713e965f8c1abe34e2626771d0c09d6abc11 | 31abbadb125be644ff5376670528713e965f8c1abe34e2626771d0c09d6abc11 | ✓ |
| paper/main.pdf | d7adc1742ae4310ce2e3fa360fcf1748360c8343aa5a671a778949bfcb17d894 | d7adc1742ae4310ce2e3fa360fcf1748360c8343aa5a671a778949bfcb17d894 | ✓ |
| paper/main.tex | 23cd59d74d5385007911f45f8da75ef656e490053e856e14d58a008f0f9baa5c | 23cd59d74d5385007911f45f8da75ef656e490053e856e14d58a008f0f9baa5c | ✓ |
| STATUS.md | 679b38cb4870920af3010525506bea7159cc74bcf315da5456ddc8c5f6b84ec5 | 679b38cb4870920af3010525506bea7159cc74bcf315da5456ddc8c5f6b84ec5 | ✓ |
| verify/AUDIT.md | 7cb300ac9b974482b94875e198f1baa482d05fa262c0db8deac2325fe7f4b95c | 7cb300ac9b974482b94875e198f1baa482d05fa262c0db8deac2325fe7f4b95c | ✓ |
| verify/build.log | 589c027238da0cb7087d5ab9a9daa8f432ee2a018bbf03fdccb842367ae692ca | 589c027238da0cb7087d5ab9a9daa8f432ee2a018bbf03fdccb842367ae692ca | ✓ |
| verify/build.sh | 7b1d88810efecd0bf6e273c56d146f7b0548039a298fb8f58b8ed05c02dc0ef3 | 7b1d88810efecd0bf6e273c56d146f7b0548039a298fb8f58b8ed05c02dc0ef3 | ✓ |
| verify/falsify.log | 001128dd6e2945162c9ce9c0412c599c043d99f2638e7ad16191340d58beca6a | 001128dd6e2945162c9ce9c0412c599c043d99f2638e7ad16191340d58beca6a | ✓ |
| verify/falsify.py | cdeaf837ede62d8f11225ad01c6f6592a6b52defa07fb5ef0a57b5b452ebc3ba | cdeaf837ede62d8f11225ad01c6f6592a6b52defa07fb5ef0a57b5b452ebc3ba | ✓ |
| verify/guard.py | c59fb889fc378d4cdbb1ca47774ee5003f21b5cd55f2ebdfa30758ca38067b5e | c59fb889fc378d4cdbb1ca47774ee5003f21b5cd55f2ebdfa30758ca38067b5e | ✓ |
| verify/identities.log | 8007029cc735d37895096c4bcbe7b198d939a6f9d13251bf8d58ef0fa25c61ea | 8007029cc735d37895096c4bcbe7b198d939a6f9d13251bf8d58ef0fa25c61ea | ✓ |
| verify/identities.py | f351754c18138ad817529d21918173bfe27439b20ef127ba0304c7aeadb1900f | f351754c18138ad817529d21918173bfe27439b20ef127ba0304c7aeadb1900f | ✓ |
| verify/INPUTS.sha256 | 97dc690cfadef7afaaf4b34f31158e3b12cdb15ac046f41960fd33c78142c2c7 | 97dc690cfadef7afaaf4b34f31158e3b12cdb15ac046f41960fd33c78142c2c7 | ✓ |
| verify/reproduce.sh | b64da092c49b4468babf682579454a66be39327567731cb40856d571549567d9 | b64da092c49b4468babf682579454a66be39327567731cb40856d571549567d9 | ✓ |

**Hygiene statement.**
- No file outside `independent_audit_frontier_c_shot7_20261218/` was created, edited or touched. Originals were only read (by `shasum`, `cp` and Read).
- No `/tmp` files were created.
- **No git command of any kind** was run.
- **The research-handoff registry and all shared files were not updated.** This follows the user's explicit override of the CLAUDE.md handoff instruction.
- All computation was serial with thread limits of 1.
- No `.replay.*` or `.work` directory remains in either the snapshot or the original package.

---

## 9. Final re-verification (appended after writing this report)

See the block below, generated by `shasum`/`diff` after this file was written.

```
Final re-verification at 2026-12-19T01:47:03Z (UTC)
target SHA-256 (16 files) vs START : IDENTICAL
target size+mtime (16 files) vs START: IDENTICAL
sibling read-only inputs vs INPUTS.sha256: 15 checked, 0 mismatches
blind/ (29 files) vs BLIND_FREEZE_SHA256: IDENTICAL
stray .replay.*/.work in original package: 0
git commands run: 0; registry/shared-file updates: 0; /tmp files: 0
```

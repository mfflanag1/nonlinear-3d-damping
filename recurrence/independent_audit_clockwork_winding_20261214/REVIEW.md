# Independent hostile audit: `clockwork/rate`, `winding/paper`, `clockwork/paper` (Tier 2)

Audit date 2026-12-14 (logs in UTC, 2026-12-15T03:27Z–03:45Z). Auditor: Claude (Opus 5.5 / Fable 5.2 session). Scope and rules follow `audit_prompt_clockwork_winding_20261214.md`.

Verdict vocabulary: `holds` | `holds conditional on named unrefereed input` | `repairable gap` | `major gap` | `false` | `unchecked`.
"Line-by-line" means I re-derived every inference. "Structure" means I checked the logical skeleton, the quantifiers and all exponent and constant bookkeeping, but not every analytic sub-estimate.

## 0. Integrity and isolation

* Both pinned manifest digests matched at start (`integrity_start.log`) and at close (`integrity_end.log`). Every internal `SHA256SUMS` entry and every `inputs.sha256` entry verified OK. Apart from timestamps, the start and end logs have identical content.
* The unpinned `PACKAGE.sha256` and `RECEIPT.sha256` also verified. The TeX sources audited are covered by `PACKAGE.sha256`:
  * `rate/main.tex` e653c010…
  * `clockwork/paper/main.tex` acfddf54…
  * `winding/paper/main.tex` c1bf27e9…
* Nothing under `BASE` was modified. `git status` is identical to the session start. All artifacts (logs, tests, `tmp/`, `copy/`) are inside W, and W contains zero symlinks.
* Blind order was respected. I read all three TeX sources in full before opening `DEPENDENCIES.md`. Author `STATUS.md` and `AUDIT.md` were skimmed only after my own tests had run. I never opened any author `verify/*.py`.

## 1. `clockwork/rate/main.tex`: "Delayed relaxation of a compact star"

### 1.1 Verdict table

| Item | Lines | Verdict | Depth |
|---|---|---|---|
| Theorem 1 (`delayed`), overall | 93–118 | **holds conditional on named unrefereed input** (levels §§2–3, Lemmas 5–7; traces Lemmas 7–8, Prop. 9, §13) | line-by-line on §§4–6 and the final proof; structure on Lemmas 2 and 4 |
| (1) data converge to f\* in C¹; exact mass, Hamiltonian; zero center, momentum, spin; connected positive set | 97–99, 616–618, 911–912 | holds (conditional on Lemma 4) | line-by-line |
| (1) one common phase box for **all** t ≥ 0 | 100, 591, 649–663, 912–915 | holds (conditional) | line-by-line |
| (1) sup over [0,T_i+H] of the C¹ error → 0; sup over t ≥ 0 of the L^∞ error plus the force C¹ error → 0 | 102–105, 898–911 | holds (conditional) | line-by-line |
| (2) individual stretched-exponential force decay | 107–109, 946–947 | holds (conditional on traces Lemma 8 specialization) | structure. Translation is checked via subadditivity: (t−T)^γ ≥ t^γ − T^γ |
| (3) T_i² · inf_D (L² window distance) → ∞, also for the sup in time | 110–116, 917–945 | holds | line-by-line |
| §2 packet, Gevrey decay, multiplier (4) | 152–231 | holds conditional on levels §§2–3 | structure |
| Lemma 2 (`reg`), integrable density | 236–423 | holds conditional on levels §3 turn estimates | structure (fractional-difference / Young / Plancherel chain checked; row majorant (12) not re-derived in full) |
| Lemma 3 (`extension`) | 424–504 | holds conditional on traces Lemma 7 | structure; D_z h ≤ C(1+\|t\|) checked |
| Lemma 4 (`prepare`) | 513–645 | holds conditional on traces Lemma 8 / Prop. 9 | structure; Schur weights and 6(1−γ) < 1/20 checked; Hamiltonian identity checked (T2c) |
| §5 modulated energy, (16)–(19), (21) | 646–807 | holds | line-by-line |
| Lemma 5 (`der`) | 813–896 | holds (uses traces §2 apsidal identity) | line-by-line; recursion checked numerically (T1c) |
| "Removing all phase axes" | 950–966 | holds; minor exposition gap (O-R2) | line-by-line |

### 1.2 Attacks requested by the prompt

**(a) The C¹-smallness / filamentation trap.** The trap does not spring. At launch the argument of Γ is (E + p_ε)∘Ψ_{−T,0} (line 899). Two terms enter its C¹ error:

* **D(p_ε∘Ψ):** this is at most ‖p_ε‖_{C¹} ‖DΨ‖ ≤ Cε · C_L(1+T) = O(L√ε) → 0 at fixed L. The O(ε) C¹ size of p_ε at line 525 is what cancels the linear filamentation growth T = L/√ε. This uses Lemma 5's first bound, ‖DΨ‖ ≤ C_L(1+T), with the leading coefficient exactly 1 in (25) (two radial periods remove the singular π rotation at j=0).
* **D(E∘Ψ − E):** this is at most C Σ δ_i Z_i ≤ C·o_L(εT)·C_L(1+T) = o_L(εT²) = o_L(L²) → 0 at fixed L. The key identity is **εT² = L²**. It also makes the Gronwall coefficient ∫ε(1+\|t\|) dt = O(L²) finite in (19)–(21), which gives the exp(CL²) constant the authors admit at line 970.

The "o" in ∫‖B‖_{C¹} = o_L(εT) (line 803) is essential, and it is genuinely proved:

* ‖b‖_{C¹} → 0 as t → −∞ by (8) and (14).
* The b_1 part is o_L(ε) pointwise by (21) and the optimization at lines 786–790.

Test T1c/NC3 (v2) confirms that forcing of size exactly ε would leave an O(L²) energy-derivative error that never vanishes, so the proof cannot skip this step. Only after these limits at fixed L does the diagonal L = i, ε_i ↓ 0 (lines 941–945) produce T_i² · c′ε_i = c′i² → ∞. The order of limits is correct.

**(b) The permanent common box.** The box is assembled from three pieces:

* [−T,0]: levels Lemma 6, plus ‖B‖_∞ ≤ Cε^{2/3}, which gives reference-energy drift ≤ Cε^{2/3}T = CLε^{1/6} → 0 (lines 657–663).
* [0,∞): Lemma 4. ‖B‖_{C¹} ≤ Cε e^{−ct^γ} is integrable, and w·B is integrated along paths (line 591).

Both boxes are chosen independently of L (lines 912–915). After translation, t ≥ 0 covers [−T,∞). The L^∞ and force C¹ convergence for all t ≥ 0 follows from (20), (21) and (13). **Holds, conditional on the inputs.**

**(c) An arbitrary target D, and fresh rigid motions at every s.** Two facts close this.

* **The orbit distance is a pseudometric.** The group acts isometrically, so the triangle inequality holds (checked in T2b).
* **For centered radial fields, d ≥ ½ the centered distance.** After translation by z, the squared distance is ∫(a_1² + a_2² − 2a_1a_2 sinc(k\|z\|)) dk, and min sinc = −0.2172 ≥ −½. I re-derived this (T2a: worst ratio 0.431 ≥ 0.25 over 300 random pairs). The negative control with non-centered fields fails, as it should.

Hence d(F(s_1),D) + d(F(s_2),D) ≥ ½‖B(s_1)−B(s_2)‖ ≥ cε for every D and every independent alignment. Non-radial or shifted targets cannot defeat (3).

There is one assumption to state explicitly. Equation (3) needs b to be non-constant on [0,H]. Compact temporal spectrum makes b entire in t, and b ≠ 0 with b → 0 at +∞, so b is non-constant on every interval (lines 917–922). Correct.

**(d) Upstream dependencies.** I checked that every cited label exists with matching content in `inputs/`:

* **levels** (shared theorem counter): Lemma 5 = `antonov`, Lemma 6 = `uniform` (arbitrary time origins), Lemma 7 = `res`, §3 = linear scattering, with ∂_ℓΩ bounded at line 833 there.
* **traces:** Lemma 7 = `flowlemma`, giving ‖DΦ_t‖ ≤ C(1+\|t\|). It is stated for the family of selected equilibria U_p, and p = 0 is the star.
* **traces:** Lemma 8 = `pair`, whose block bound has the factor u(1+m)^{−1/20}(1+m−n)^4. Prop. 9 = `terminal`. §13 contains the "without an axis of symmetry" paragraph.

Self-contained in `rate`:

* §§4–6 in full: the modulated energy, the gap (17) by weak-limit duality, the height estimate, the two-period derivative recursion, and the final proof.
* The rigid-motion lower bound.

Conditional on unrefereed companions: the radial strict inequality q_0 < 1 and the self-adjoint energy metric (levels Lemmas 5 and 7), global stability (levels Lemma 6), the high-frequency smallness of M(z), the stellar flow bounds (traces Lemma 7), and the bilinear packet estimate (traces Lemma 8). The last of these is **specialized, not re-proved**: lines 557–562 only assert that it "needs only a smooth mean-free angular packet". See O-R1.

### 1.3 Objections (none break the theorem)

* **O-R1** (rate:552–562, severity: conditional input). The application of traces Lemma 8 to the new packet εPq is asserted with a one-sentence justification. In traces the lemma is proved for packets Q_p attached to a selected equilibrium. A referee should require that the specialization be written out. **Repair:** restate traces Lemma 8 for an arbitrary smooth zero-orbit-mean Gevrey packet on a patch with ∂_ℓΩ\|_{r,w} ≠ 0, and check that its proof uses only those properties. Downstream impact if this fails: Lemma 4, hence the "after" half of the construction and items (1)–(2) for t ≥ T_i.
* **O-R2** (rate:955–956, severity: exposition, repairable). "Reversing v proves that the density and kinetic energy are unchanged." The law at time t is not even in v (the outgoing packet has w-odd parts), so plain v ↦ −v does not preserve f. The correct symmetry is the rotation by π about x̂ (v_⊥ ↦ −v_⊥, w fixed). It preserves spherical f and flips J, so ∫ f J_1J_2J_3 dv = 0. Equivalently, the average of an odd cubic over the circle is 0. The conclusion stands.
* **O-R3** (rate:746–748, severity: exposition). The inequality \|Z_1′\| ≤ Cε(1+\|t\|)Z_1 + Cε²{…} needs B split as εb + b_1 inside the first term of (19), with ‖f − f^a‖_1 ≤ C√D_a and ∫\|b_1\|\|f − f^a\| ≤ C‖b_1‖_X‖f − f^a‖_2. None of this is written out. I re-derived it and it is correct.
* **O-R4** (rate:594–595, severity: nit). The exponent (1+s)^6 for the C¹ norm of the pulled-back vector field is not derived. Any polynomial works against e^{−ct^γ}.
* **O-R5** (scope, not an error). Abstract line 51 ("fails even with permanent confinement") is accurate only in C¹. In C², ‖D²(p_ε∘Ψ)‖ can grow like εT² = L². The paper itself says stronger initial norms remain undecided (line 131).

## 2. `winding/paper/main.tex`: "Force relaxation and linear growth of phase variation"

### 2.1 Verdict table

| Item | Lines | Verdict | Depth |
|---|---|---|---|
| (2) V ≤ ‖∂_w g‖_1 ≤ ‖∇_v f‖_1 | 112–132 | holds | line-by-line (coarea for the r-projection) |
| Lemma 1 (`stability`), (8) | 223–316 | holds (input: LMR Prop. 3.6, **refereed**, Invent. Math. 2012) | line-by-line on the contradiction; LMR not re-verified |
| (10) d ≥ ½‖·‖ for centered fields | 344–362 | holds | line-by-line + T2a |
| §4 twist sign, H_E > 0, (11) | 394–503 | holds | structure (Milne-variable ODE bounds spot-checked, not fully re-derived) |
| Theorem 1, part 1: summable force error ⇒ liminf V/t > 0, **no future support bound** | 134–150, 1420–1596 | **holds** (the only external input is refereed LMR; the internal Lemmas 7–8 and §7 sign restoration are structure-level) | line-by-line on the tightness argument (1470–1596); structure on §§5, 7 |
| Theorem 1, equivalence (summable ⇔ dyadic sum), (4) suffices for p > 1 | 145–148, 1421–1435 | holds | line-by-line |
| Theorem 1, family box: (5) p > 4/3, A_e = o(b^{1−3p/4}); (6) p > 3/2, A_e = o(b^{1−2p/3}) | 152–166, 1453–1468 | holds | line-by-line + T4 |
| Shear coefficients: o(\|ε\|^{−1/2}) at p = 2, o(\|ε\|^{−7/8}) at p = 5/2 (both via pointwise (5)) | 1467–1468 | holds (b ≍ \|ε\|, since e = ε²∫r²ρ\*/2) | line-by-line |
| Theorem 2 (`window`), (7) | 169–185, 506–1041 | holds | structure |
| Corollary 3, (9): quadratic lower bound on mean squared error in the visit fraction | 187–201, 1043–1058 | holds | line-by-line |
| Lemma 6 (`wind`), relative winding | 719–840 | holds | line-by-line + T3 (v2) |
| (13) quadratic Δ ≤ CA², sign restoration at circular edge | 937–1023 | holds | structure |
| Lemma 8 (`work`): 3/4, (17)–(18) | 1082–1211 | holds | line-by-line (balance exponents, the high-term IBP, the RMS variant) |
| Lemma 9 (`better`): 5/6 | 1212–1270 | holds | structure; balance exponents and the central d ≳ m^{7/2} bound checked |
| Theorem 10 (`sharp`): 3/4, 5/6 attained | 1273–1417 | holds | line-by-line on the scalings + T5 |

(Counter check: theorem 1 = `fast`, 2 = `window`, Cor. 3 = `count`, Lemma 4 = `stability`, Lemmas 5–9 = `far`, `separated`, `wind`, `work`, `better`, Theorem 10 = `sharp`. The prompt's "Lemmas 8–9 & Theorem 10" are `work`, `better`, `sharp`. In the PDF, Lemma `stability` is numbered 4. The table above uses the prompt's numbering only for Theorems 1, 2, 10 and Corollary 3.)

### 2.2 Attack: escape to infinity in Theorem 1 with no support bound

This was the main hostile target. **No loophole found.** The argument (1470–1584) handles escaping mass in three steps.

1. **Energy bookkeeping does not need confinement.** For particles on a slice j ≥ j_0, the accumulated energy change in U_∞ is controlled by ∫∫\|w\|\|F − F_∞\| dr dw dt. Area preservation, the uniform speed bound of Lemma 1 (which holds without any support bound), and r ≥ c_j together give a bound C_j∫‖F − F_∞‖_2 dt = o(1). Escaping particles are included.
2. **The two-band winding argument allows the outer probe p′ to be unbound.** Energy increases strictly along every outward ray from the effective minimum. This includes rays heading toward r = 0, where W → ∞ for j > 0. So:
   * p′ − q never points opposite to p′ − c;
   * W(p′,q) = Θ(p′) + O(1), whatever p′ does;
   * only the q's must stay bounded, and they do, with energies in K_i.

   The winding bound uses net increments plus the line-count coarea (T3b v2). One of the two frequency bands is always cT_n-separated from −Θ(p′)/T_n. This forces u(j) ∈ {0,1}. Continuity on (0,j_\*) and the mass below a from (8) then give u ≡ 1.
3. **Mass at E ≥ e_0/4 therefore vanishes.** Since U_∞ ≥ −M/r, the mass is confined to r ≤ 4M/\|e_0\| for late weak limits, so tightness is **derived**. The only two uses of the endpoint moment in §5 (tightness, and the moment of the limiting density in Lemma 7) are then available with a fixed D. The positive energy floor is the orbit's own excess. Kinetic energies converge by tightness plus bounded speeds, and potential energies by L² force convergence.

The quantifier structure (lines 1028–1037) is also correct. A counterexample family at arbitrarily small δ yields limits h, each with its own positive floor. As δ → 0 the exceptional action A → 0, then A = 0 and h = f\*, contradicting that limit's own floor. No common floor is needed.

Remaining caveats, none of them gaps:

* Theorem 1 assumes the force is spherical for all time. That is automatic for the spherical shear, but it is a standing hypothesis in general.
* Theorem 1 assumes (3); it does not prove relaxation. The authors say so (lines 205–208).

### 2.3 Thresholds and work powers

* **(5)/(6):** the total particle work satisfies Σ_n min(b, An^{−p})^{3/4} ≍ b^{3/4}(1 + (A/b)^{1/p}), which is finite iff p > 4/3. Similarly Σ_T T·min(b, AT^{−p})^{2/3} is finite iff p > 3/2. Both are o(1) iff A = o(b^{1−3p/4}), resp. o(b^{1−2p/3}). T4 confirms, with divergence at p = 4/3 and p = 3/2 and failure at fixed κ (NC1–NC3). The Jensen step for (6) is right: Σ_k q_k^{2/3} ≤ T·(mean q_k²)^{1/3}.
* **Lemma 8 (3/4):** the low term is d(lh)^{−1/2} and the high term is l²hσ + l²h²/σ, so σ = √h. Balancing at h = d^{1/2}l^{−5/4} gives cost d^{3/4}l^{1/8}, summable over dyadic l. Inner pieces cost d^{4/5}. Re-derived.
* **Lemma 9 (5/6):** the extra factor λ gives cost l³h^{5/2}, balanced at h = d^{1/3}l^{−7/6}. The central pieces use d ≳ m^{7/2}, giving d^{6/7} ≤ d^{5/6}. Consistent.
* **Theorem 10:** the fold has contact order 2. Pairs inside the test radius have s-length √h, giving enclosed mass ≍ ah^{3/2}. Outside, the s-length is h/√u, giving ‖F_p‖_2 ≍ ah²√log(1/h).
  * T5a measures m_0 ∝ h^{1.500} and work-vs-d exponent 0.772, slowly approaching 3/4 because of the √log.
  * T5b (a = h, bounded phase gradient) gives 0.849, approaching 5/6.
  * **Adversarial sweep T5c:** contact orders α ∈ [1,6] with the bounded-height constraint wgt ≤ \|s\|^{α−2}. The minimum exponent is at α = 2, and no configuration beats 3/4.
  * The NC1 control drops the height bound. α = 4 then gives 0.716 < 3/4. This shows that bounded phase height is exactly what Lemma 8 needs, and that the lemma uses it correctly (the bounded source density in (z,w′,j′)).

### 2.4 Objections

* **O-W1** (winding:157 vs. 169–175, severity: nit). The letter b denotes both √e and an interval endpoint, and d denotes both the distance and τ_−. This is a notation clash only.
* **O-W2** (winding:583–715, 980–1023, severity: unchecked depth). I checked Lemmas 5 and 6 (`far`, `separated`) and the circular-edge sign restoration at structure level only. Each is a contradiction or compactness argument whose exponents I verified:
  * relative error CΔλ/I^{3/2} ≲ √A using Δ ≤ CA² and I > A/2;
  * the log moment giving μ{b ≥ λ/2} ≤ CD/log²λ.

  A line-by-line referee pass on the variational-equation convergence (lines 687–714) is still owed.
* **O-W3** (winding:1043–1058, scope). Corollary 3's "quadratic" refers to mean **squared** error ≥ c_B²(fraction)². The comparison with current_rigidity's p^{11} compares different hypotheses: that paper had a common box and a different gradient test. No inconsistency, but it is not a like-for-like improvement claim.

## 3. `clockwork/paper/main.tex` (Tier 2): "Orbital clocks and confinement"

### 3.1 Verdict table

| Item | Lines | Verdict | Depth |
|---|---|---|---|
| **Theorem 3** (`workth`): ε^{−6/5}/log²(2/ε) confinement | 258–273, 1413–1878 | **holds conditional on named unrefereed input** (levels Lemma 6 = (39); levels Lemmas 7–8 response M(z), Σ compact countable, \|Re z\|^{−1/4}; levels Lemma 11 Cartesian derivative; levels Lemma 12 regular bands; levels §3 turn estimates) | line-by-line on Lemma 14, the crossing argument (59), the Prop. 12 error budget and the completion; structure on (56) and Lemma 13 (`sample`) |
| Prop. 12 (`frozen`), (48) | 1475–1735 | holds (conditional) | Fejér / (D_n) / nonlinear budgets line-by-line; (56), (57)–(59) structure |
| Lemma 14 (`actual`), (61) | 1752–1838 | holds | line-by-line |
| Theorem 1 (`clockth`) | 202–218, 593–667 | holds conditional on levels Lemmas 5, 6, 8 and wave maps | structure (Lemma 5 Gronwall form, Lemma 6 duality, the λq fold-endpoint trick checked) |
| Theorem 2 (`focus`) | 230–244, 669–689 | holds (conditional) | structure |
| Corollary 7 (`forecast`) | 742–799 | holds (conditional) | structure |
| Theorem 8 (`extra`) | 822–972 | **unchecked** (statement read; conditional on levels Theorem 1 by line 820) | statement only |
| Theorem 9 (`cost`) | 1005–1253 | **unchecked** | statement only |
| Theorem 11 (`penalty`) | 1254–1412 | **unchecked** | statement only |

### 3.2 Theorem 3: is there a hidden cumulative loss in the 6/5?

No. Every constraint in §§7–8 reduces to the single condition **εH^{5/2} ≤ 1** (T6a–c, symbolic):

* the exterior D_n term: (εH)^{1/3} ≤ H^{−1/2};
* the nonlinear term: εH²Λ² ≤ H^{−1/2}Λ²;
* the Young step in Lemma 14: εH³Λ² ≤ √HΛ².

At the maximal block length H\* = ε^{−2/5}:

* the per-block change is ε√(H\*)Λ² = ε^{4/5}Λ²;
* D/H\* blocks summed in absolute value give ε^{6/5}DΛ², which is (59);
* the crossing time is therefore ε^{−6/5}Λ^{−2} (T6d–f).

Summing absolute block changes discards cross-block cancellation but loses nothing relative to the stated exponent. The fixed point of Lemma 14's implicit inequality stays at Y/(√H Λ²) ≈ 2.62 uniformly when H = ε^{−2/5}. At H = ε^{−1/2} it grows like ε^{−1/4} (T6g / NC1). So 6/5 is the limit of this method, and it is not overclaimed.

I also checked several individual steps:

* the Parseval/Bessel bound Σ_n‖x_n‖² ≤ mean ‖x‖²;
* the weight m_ε = min(r^{−1}, ε^{−2/3}) giving \|B_f\| ≤ Cε√m_ε;
* the collar O(H^{−1/2}) and exterior O(εH) estimates;
* the phase-error bootstrap (62).

All are consistent.

**O-C1** (clockwork:1716, severity: nit). The citation "[levels, Lemma 11]" for the linear growth of \|∂_w r_t\| is correct: levels line 1431 lies inside Lemma `fold` = 11. The lemma is titled "Period average", though, so a reader will not find it by title.

**O-C2** (clockwork:1440–1460, severity: conditional input). The response operator's properties (compact countable Σ disjoint from 0, decay \|Re z\|^{−1/4}) and the band selection (levels Lemma 12) are pure imports. Theorem 3 is exactly as strong as levels §§3 and 7.

## 4. Independent tests (all in `tests/`, logs in `logs/`)

Every test was run with `nice -n 10`, `python3 -B`, single-threaded BLAS and TMPDIR inside W.

| Test | Target | Result | Negative control (must fail) |
|---|---|---|---|
| T1a | rate: linear filamentation ‖DΦ_T‖ ∝ T | PASS, slope 1.030 | NC2 isochronous oscillator: no growth (slope ≈ 0) → FAIL as expected |
| T1b | rate: ε‖DΦ_{L/√ε}‖ → 0 like √ε | PASS (0.135 → 0.027, slope 0.58) | NC1 delay L/ε: stays O(1) (1.52, 1.24) → FAIL as expected |
| T1c (v2) | rate Lemma 5 recursion with o(ε) forcing | PASS, Z/M ≈ 1.04–1.12 bounded; energy-derivative error 0.38 → 0.11 → 0 | NC3 forcing exactly ε: error stuck at 2.79 → FAIL as expected |
| T1 (v1) | — | **misdesigned, kept** (`t1_filamentation_MISDESIGNED_v1.log`): started with A_0 = 0, which hides filamentation, so NC3 wrongly "passed" | — |
| T2a | rate & winding (10): translation min ≥ ¼ centered² | PASS, worst 0.431; min sinc −0.217 | NC1 non-centered fields → FAIL as expected |
| T2b | orbit-distance triangle inequality | PASS (0/200 violations) | — |
| T2c | rate: ΔH = −‖F_δ‖_X²/2 when ∫Eδ = 0 | PASS (rel. err. 3e−16) | NC2 constant −‖F‖_X² → FAIL as expected |
| T3a | winding: P(C(t)) ∝ t under twist | PASS, slope 1.031 | NC1 rigid rotation: P ≡ 2 → FAIL as expected |
| T3b (v2) | winding Lemma 6: \|net Δarg\| ≤ 2π(1+N(u(q))) | PASS (0/400) | NC2 without crossing count: 40/400 violations → FAIL as expected |
| T3 (v1) | — | **misdesigned, kept** (`t3_winding_twist_MISDESIGNED_v1.log`): tested total variation of arg instead of the net increment that the paper uses → 114 spurious "violations" | — |
| T4a/b/c/d | winding (5)/(6) thresholds and coefficient laws; shear exponents −1/2, −7/8 | PASS | NC1 p = 4/3 diverges; NC2 p = 3/2 RMS diverges; NC3 κ fixed not o(1) → all FAIL as expected |
| T5a | winding Thm 10: m_0 ∝ h^{3/2}, exponent → 3/4 | PASS (1.500; 0.772) | NC2 transverse crossing gives 1.005, not 3/4 → FAIL as expected |
| T5b | 5/6 with a = h | PASS (0.849) | — |
| T5c | adversarial contact order α ∈ [1,6], height-constrained | PASS: min at α = 2; {1: 1.005, 1.5: .837, 2: .772, 2.5: .81, 3: .839, 4: .879, 6: .923} | NC1 α = 4 without the height bound gives 0.716 < 3/4 → FAIL as expected (the height hypothesis is load-bearing) |
| T6a–f | clockwork Thm 3: exponent algebra (sympy) | PASS | NC2: the 5/4 analogue violates εH^{5/2} ≤ 1 → FAIL as expected |
| T6g | Lemma 14 fixed point bounded at H = ε^{−2/5} | PASS (2.618) | NC1 H = ε^{−1/2}: ratio 12 → 318 → FAIL as expected |

These tests are kinematic or model checks of scalings and inequalities. They do not simulate Vlasov–Poisson, and they prove nothing. They could have falsified the claims, and none did.

## 5. Tier 3: disposable reproduction

* `copy/clockwork` and `copy/winding` were copied physically with `cp -R`. Zero symlinks or hard links in W; all copied hashes verified (0 failures); `u+w` was granted on `copy/` only.
* The two `inputs.sha256` files name no external predecessor directory. `winding/DEPENDENCIES.md` lists `../current_rigidity` files as historical hashes, which neither the proofs nor the reproduction script need. Nothing else was copied.
* Grep of `reproduce.sh` and `verify/*.py`: the scratch root is `$base/../work/<name>`, i.e. `W/copy/work/`, which is inside W. No Python file references `..`, `/Users` or absolute paths. TMPDIR was set to `W/tmp`.
* Environment: Python 3.10.14, numpy 2.2.6, scipy 1.15.3, pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), pdftotext 26.02.0.
* `sh clockwork/verify/reproduce.sh`: **PASS**, rc = 0. Pins, 20 byte-exact logs, 4 warning-free builds and matching PDF text.
* `sh winding/verify/reproduce.sh`: **PASS**, rc = 0, 14.4 s. Pins, 12 byte-exact logs, warning-free build (16 pp.) and matching PDF text.
* No diffs. Full output is in `logs/reproduce.log`.

## 6. Bottom line

* **Did I break any theorem?** No. I found no false statement and no major or repairable *mathematical* gap in the audited parts. There are two exposition defects (O-R2 "reversing v", O-R3 the compressed Gronwall inequality) and some nits. Every result rests on unrefereed companion inputs, which are named above.
* **Does `clockwork/rate` Theorem 1 settle the uniform t^{−2} / t^{−5/2} question in a C¹ neighborhood with a common all-future phase box?**
  * **Yes, as a counterexample to a *uniform* rate, conditional** on levels §§2–3 (Lemmas 5–7) and traces Lemmas 7–8, Prop. 9, plus the unwritten specialization O-R1.
  * The C¹ trap is avoided by ‖p_ε‖_{C¹} = O(ε) against filamentation O(T): εT = L√ε → 0. The nonlinear energy-derivative error is o(εT²) = o_L(L²) at fixed L, before the diagonal.
  * The all-future box and the arbitrary-target / fresh-motion lower bound are proved.
  * Scope: the result is C¹ only. Every individual solution still relaxes (stretched-exponential), and it says nothing about stronger norms or about a single solution.
* **Does `winding` Theorem 1 force liminf ‖∇_v f‖_1/t > 0 without a future support assumption?**
  * **Yes, under its hypotheses:** small equimeasurable data, a spherical force for all time, and *summable* force error modulo rigid motion, which is assumed and not derived. Tightness is derived from sublinear variation via the two-band winding argument, which tolerates escaping probes. No escape-to-infinity loophole was found.
  * The only external input is the refereed LMR coercivity. Lemmas 5–6 and the circular-edge sign restoration were checked at structure level only (O-W2).
* **Does `clockwork/paper` Theorem 3 reach ε^{−6/5}/log²(2/ε) confinement?**
  * **Yes, conditional** on levels Lemmas 6, 7–8, 11, 12 and the §3 turn estimates. The exponent bookkeeping is exact and has no hidden cumulative loss.
  * 6/5 is the limit of this block method (εH^{5/2} ≤ 1). The paper correctly says this is not permanent confinement.
* **Integrity:** pinned digests and all manifests match at start and close, and nothing outside W was modified.
* **Reproduction:** both author runners PASS on physical copies.
* **Coverage boundary (unchecked):**
  * clockwork Theorems 8, 9, 11 and Lemma 10 (lines 806–1412): statements only;
  * clockwork Theorems 1–2 and Corollary 7: structure only;
  * rate Lemma 2's row majorant (12) and Lemma 4's Schur/bootstrap: not re-derived in full;
  * winding §4's Milne inequalities (16), Lemmas 5–6 and the sign restoration (lines 980–1023): structure only;
  * the companion manuscripts `levels` and `traces` were not audited beyond confirming that the cited lemmas exist and state what is used;
  * LMR Prop. 3.6 was taken as published.

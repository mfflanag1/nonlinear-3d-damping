# REVIEW_SUB_BETA2 — strict blind hostile cross-model audit

| | |
|---|---|
| Target | `recurrence/alltime_rigidity_sub_beta2/` (17 files; `paper/main.tex` 1201 lines, `paper/main.pdf` 29 pp.) |
| Producer (per brief) | GPT-6.3-Astra max (`milestone.json` producer field: "Codex, alltime_rigidity_sub_beta2") |
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code CLI, single session |
| Claim audited | Theorem 1: a small exterior shell confined for all time with `sup_t ‖S‖_{C^{1,β̄}} ≤ ε` is stationary for β̄ > β₃ = (√187−13)/6 ≈ 0.1124657, and at β̄ = β₃ under the velocity modulus (1.2) with `log(e/h)^{-10000}`. Corollary 14 gives an amplitude-dependent floor on `limsup ‖S‖_{C^{1,β}}`. |
| Protocol | Two-phase blind: Phase A used `paper/main.tex` only, then the work was frozen and hashed. Phase B unblinded the package and replayed it on a snapshot. |
| Output location | Everything is inside `recurrence/independent_audit_sub_beta2_20261218/`. |

## 1. Verdict

**ACCEPT. There are no F, SG, LRG or FS findings.**

Every element of the claimed mechanism is present and correct as stated:
- angular L² oscillation measured on each orbit;
- a modulation width optimised separately on each unit band;
- the velocity error multiplied by the filtered field in physical time;
- the half-derivative f_Ω = √d from Lemma 3, which keeps integrable diameter weights;
- one label shift that separates a whole dyadic block at the same two times.

Every exponent, log power and cutoff in the paper was rebuilt independently: 112 ledger checks at the exact β₃, all passing. β₃ is forced only through β = 3η and δ = 5η. That means the T-balances of the (4.3) second inequality, (5.15) and (6.16), plus the identity (5.18). Below β₃, 12 checks fail: 11 inequalities and the identity (5.18). Every failing inequality inherits its T-loss from these balances. The §8.2 limiting inequalities are exact: the linear program's threshold equals β₃.

The adversarial negative controls fail where they should:
- for any β below β₃;
- without the Lemma 8 modulation gain;
- without the Lemma 3 half-derivative;
- with a wrong H_* or α_*;
- with a shallower iteration;
- with a block wider than dyadic.

Phase B replay passed:
- PDF byte-identical, 29 pp., 0 warnings after the first pass;
- PACKAGE.sha256 16/16;
- 19/19 package controls rejected;
- INPUTS 3/3.

The audit changed nothing in the target (§9). There are 8 ES remarks (§7): 6 on the manuscript and 2 on the package tooling. None affects any claim.

**Limits of this verdict.** This is a referee-grade AI cross-model audit, not a formal proof certificate. I checked each argument and machine-checked every exponent. Two kinds of input were checked only as used here, not re-proved from their sources:
- standard tools: Schauder fixed point, Privalov, Hermite–Genocchi, Schur/TT*, Gronwall;
- material adapted from [SD], [DC] and [EP].

β₂ ∈ (0.1843, 0.1844) is cited from [SD]. I confirmed the citation against the [SD] source but did not re-derive β₂. Human expert review remains advisable before filing.

## 2. Finding-code rubric

| Code | Meaning |
|---|---|
| **F** | **Fatal.** An error that invalidates the main theorem or a numbered result as stated, with no known local repair. |
| **SG** | **Significant gap.** An unjustified step whose repair needs a new idea, or would change a stated exponent, threshold or scope. |
| **LRG** | **Local repairable gap.** A missing or under-justified step that a referee can fill locally, without changing any stated exponent, threshold or scope. |
| **FS** | **Fixable slip.** A wrong constant, sign, index, exponent display or cross-reference that does not propagate: the conclusion stands as stated once corrected. |
| **ES** | **Editorial or scope remark.** Wording, presentation, an over-strong sufficient condition, an unflagged tight margin, a citation relied on without re-proof, or a tooling hygiene remark. |

Findings in this audit: F 0, SG 0, LRG 0, FS 0, ES 8.

## 3. UTC timeline

The local clock is UTC−5. All times below are UTC on 2026-12-19, taken from audit-file mtimes and the `hashes/T*` stamps.

| Time (UTC) | Event |
|---|---|
| 01:43:45 | **T0.** Created the audit dir. Pinned the START SHA-256 of all 17 target files and the `stat` (size, mtime, mode) of all 20 entries (`hashes/START_*`). |
| 01:47–02:08 | **Phase A, blind.** Read `paper/main.tex` in five chunks: 1–250, 251–500, 501–750, 750–979 and 979–1201. Wrote `NOTES_A1…A5` after each chunk (01:47, 01:51, 01:55, 01:59, 02:08). `check_A1_identities` ran at 01:48. |
| 02:11–02:22 | **Phase A scripts.** β-perturbation controls 02:11; `negative_controls` 02:14; `lemma_numerics` 02:20; ledger switch controls 02:20; final `exponent_ledger` (112 checks) 02:22. A targeted re-read of the 34 labelled displays not named in the notes (main.tex only) also happened before the freeze. |
| 02:24:36 | **T1, blind freeze.** Wrote `NOTES_A6_blind_verdict.md`, hashed all 16 blind files into `hashes/BLIND_FREEZE_sha256.txt` (whose own SHA-256 is `678a2ed9…88c87b`), and set them `chmod a-w`. Nothing in `blind/` changed afterwards (rechecked in §9). |
| 02:24:43 | **T2, unblind.** First opening of STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/*.py, verify/*.log and milestone.json. |
| 02:25:19 | Built the snapshot `unblind/replay/` with `cp -Rp`. Snapshot SHA equals START (17/17). |
| 02:25:27–02:25:32 | Ran `sh verify/reproduce.sh` (plain) and `sh verify/reproduce.sh --with-inputs` on the snapshot. Both exited 0. |
| 02:26–02:29 | Independent rebuild, byte-identical; PACKAGE.sha256 16/16; independent re-runs of the three diagnostics, byte-identical; scope alignment and page-1 text check. |
| T3 (§10) | END re-hash and stat of the target, appended mechanically below. |

## 4. Result-by-result verdicts

Equation numbers are the compiled ones, taken from my independent build's `.aux`. In the blind ledger and notes some tags use provisional numbers:

| Blind tag | Compiled equation |
|---|---|
| (4.16) | (4.18) `mod` |
| (5.12) resgain | (5.15) |
| (5.14) V | (5.17) |
| (5.15) reserve | (5.18) |
| (5.16) recenter | (5.19) |
| (6.8) Dsup | (6.9) |
| (6.11) costj | (6.16) |
| (3.6) fold | (3.5) |

In the table, "balanced" means the T-exponent difference is exactly 0 and the log margin is negative. Log margins are in powers of L.

| Result | Content | Verdict | Code | Independent evidence |
|---|---|---|---|---|
| **Thm 1** (1.1) | β₃ = (√187−13)/6 is the unique positive root of 6β²+26β−3; 1124/10⁴ < β₃ < 1125/10⁴ "by squaring" | Correct | — | `check_A1`: exact sympy root 0.112465721862890526…; squaring bracket 186.98921536 < 187 < 187.005625 |
| **Thm 1** (1.2) | Endpoint log modulus, velocity only; β̄ > β₃ reduces to (1.2) with C₀ = C(β̄)ε | Correct | — | The modulus is used only in Lemma 6, in radial velocity. Log budget needs about 6005 powers against 10000 available. The constant (3/2)^{10000} from log(e/h) ≥ (2/3)L is absorbed. |
| §2 (2.1), (2.2) | Divided-difference chart; Jacobian 2w = dD(a)D(b); phase measure 8π²(w/Ω); −C ≤ Ω_a, Ω_b ≤ −c | Correct | — | `check_A1` symbolic identities for a generic degree-6 P. N2: the chart quadrature reproduces the Kepler Ω = (−2E)^{3/2} to 2.7·10⁻⁵¹. Ω_a, Ω_b < 0. |
| **Lemma 2** | Period T(R,z) is C^{1,β} and even in R through circular orbits; comparison bound O(εΔ) | Correct. Uses the **joint C^{2,β} route for φ and ι**, not the v1 C^{1,β}→C^{1,β} shortcut. | — | `check_A1`: R² identity, 2G+xG_x = ∫P'' and xG_z = ∫P''−P''(z), φ² identity, and the period formula against the true Kepler period (relative error 1.8·10⁻¹²). Negative control ∂_vι = 1+\|v\|^{0.3}: the period increment has slopes of exactly 0.3, so the period is not C¹. This reproduces the paper's own counterexample to the shortcut. |
| **Lemma 3** | W_s ∈ C^{2,1/2} through the Abel √-kernel, giving Ω_a − Ω_b = O(√d) | Correct | — | `check_A1`: ∂_qE = (P'−2E)/(2q); the kernel L¹ difference has slopes 0.4924, 0.4976, 0.4993. **N2 decisive check:** with P'' carrying a C^{1,κ} kink, the kink part of Ω_a−Ω_b has local slopes 0.5000 for κ = 1/2 (d from 2·10⁻³ to 2·10⁻⁸), against 0.1125 for κ = β₃. The smooth Kepler control has slope 1.0000. |
| (2.3)–(2.6), (3.1), (3.2) | FE bound; witness (sup over orbits of the per-orbit ℓ²); transport; primitive; mass weights; projected mass | Correct | — | Checked by hand (notes A1). e_m and 16π³ = 8π²·2π checked in `check_A1`. |
| **Lemma 4** (3.3), (3.4) | Resolvent for both signs; Privalov modulus in z; log(2+⟨ω⟩/r)/⟨ω⟩ | Correct | — | Checked by hand (notes A2). The exponent ν₀ < min(β/2, 1/8) is consistent. |
| **Lemma 5** (3.5)–(3.7) | Nested-orbit TT* gives (log m/m)^{1/2}; s < 5/2 for (3.6), s < 3/2 for (3.7) | Correct (ES-3) | ES | N1 on a Kepler level: ‖T_m‖ falls from 0.2925 to 0.0745 for m = 4…128, slope −0.396 against −0.356 for the reference profile; the norm divided by (log(2+m)/m)^{1/2} stays in [0.38, 0.44]. With no shear, the operator norm stays at 0.3631 for every m. |
| §4.1 (4.1)–(4.3) | Parameters, scales and the two key inequalities | Correct. The first inequality of (4.3) is balanced identically (δ = 2η+β); the second is balanced **iff (1.1)**. | — | Ledger, exact in ℚ(√187): T-exponent (3δ−5β)/2 = 0; log margins −46.6 and −13.25. |
| (4.4)–(4.15) | Bootstrap; snapshot; all-harmonics bound; fold bound; phys; primitive; convolution; sampling | Correct | — | Notes A2 and the ledger. N6: sampling ratio bounded (1.46, 0.88, 0.57); without √T a constant signal grows like √T. |
| **Lemma 6** | Secants on fixed sample orbits: E_i = E + ihl_*, diameters ≍ d₊, errors h^β L^{−10000} on S and h^β on F | Correct | — | N4: energies exact in sympy; Kepler 𝒟/d² ∈ [0.064, 0.216]; sample diameter/(d+h) ∈ [0.89, 9.37]. |
| **Lemma 7** (4.16), (4.17) | Sources q_j and e_j; the velocity error times the filtered field in physical time | Correct (ES-4) | ES | Ledger: o(A) needs 2β(p−η)/3 > η, and the actual margin is 2.15η against η. Also γ ≥ (1+β)/2 and T^{pη}H₀^{−1/2} = o(1). |
| **Lemma 8** (4.18) | A per-band clipped width gives √(a_j e_j), which reproduces the (\|I\|/T)^{1/4} shape of D_I | Correct. A^{β/2}T^{1/4} = T^δL^{15pβ} exactly; log margin −1897. | ES-4 | Ledger. NC2: without the gain (D_raw), (4.3) fails by T^δ = T^{0.187}. NC8: the clipping inequality holds on 20000 random triples (maximum ratio 0.98); a fixed l = 1 fails. |
| §5.1 (5.1)–(5.4) | K_a = −a/(dD(a)), K_b = b/(dD(b)); K_Ω = O(√d/d); odd coefficient (5.2); ℓ² and gradient bounds | Correct | — | N8: K_a and K_b in sympy for a generic P. N7: (5.2) on a Kepler orbit with e = 0.3, exact to 1.9·10⁻¹⁷. |
| **Lemma 9** (5.5)–(5.19) | Block transfer J₀U = J₀X + div(J₀Y), with the (5.7) and (5.8) bounds | Correct. (5.15) is balanced **iff β = 3η**; (5.18) is the identity −2β+δ+η = 0; (5.11) is balanced identically. | — | Ledger: resgain log margin −6.63; tailpair, endpoints, linear, Y, X, ∂_τZ, double denominators and recenter all pass. |
| **Lemma 10** | Mean on each orbit: d^γ\|g₀\| ≤ A/2, with d_c = T^{−4/7} and extrapolation below it | Correct (ES-1) | ES | Ledger: the tightest strict margin is 2η < 1/12 (T-margin −0.0084). The bump error d^γh^p = c^pT^{−p} uses γ = pα_* exactly. NC3: the α_* window is (0.7249, 0.7868), which contains 3/4. |
| §6.1–6.5 (6.1)–(6.9) | Mean test; resid; three derivatives; small circles; firsttwo; double; Dop; Dsup | Correct (ES-2, ES-5) | ES | Ledger: (6.5) needs 2δ < (2−γ)/3, T-margin −0.0137. |
| **Lemma 11** (6.10)–(6.16) | Depth-⌊L⌋ chain. Per step, AT^{1+3η} = L^{30p}, balanced **iff β = 3η**. Multiplicity 2l+1 ≤ 3L. Stopping terms. | Correct | — | Ledger: costj log margin −5.63. NC1: without Lemma 3 each step gains T^{(1/2−β)/3} = T^{0.129} and the chain diverges. NC7: L^{−350⌊L⌋}T^{2η} → 0, but a fixed depth of 5 fails. The package's `chain.py` count (2l+1)!! at depth 7 agrees. A per-step C·L^{−355.6} ≤ L^{−350} cannot compound into a T-power. |
| §6.6 (6.17), (6.18) | Widths, H_* = T^{39/50}, closure | Correct (ES-5) | ES | Ledger: firsttwo T-margin −0.0336; 2δ < 39/100 margin −0.0151. NC4: the H_* window is (0.7498, 0.8136), which contains 0.78. |
| §7 (7.1), (7.2) | Endpoint alignment; interpolation of the gradient | Correct | — | N8: the (7.2) exponent algebra checks in sympy. The block-norm error is O(AL⁻⁸), split at K = L³⁰. |
| **Lemma 12** (7.3)–(7.5) | Variation; circle bound (d/K)^{1+β}; label-shift balance g/p = 3/4 | Correct | — | N3 on extremal Weierstrass-type data: fitted exponent 1.137 against 1+β₃ = 1.1125 (ratio in [0.17, 0.29]); C^{1,β/2} data gives 1.079. Ledger: K = 1 log margin −2.91; label shift −0.899. |
| **Lemma 13** | W = Td^{3/4}/(C_dK) for each block; one second label with Δ(ΩW) = π/(2K); \|e^{imπ/(2K)}−1\| ∈ [√2, 2) on all of K ≤ \|m\| < 2K | Correct | — | NC6: the minimum over the block is exactly √2, for K up to 2²⁰. A block [K, 4K) fails (minimum 1.6·10⁻³). Δb ≲ 1/(Td^{3/4}) ≪ d whenever d > 2p_K, so circles do not leak. Ledger: branch 1 log margin −2838.6. |
| §7.3 (7.6) | Resolvent jump, Cauchy projection, then d^γ‖v⁰‖_{ℓ²(m)} ≲ AL⁻¹ < A/2 | Correct. Norm order is right: per-orbit ℓ² over m, O(L) dyadic blocks on the same orbit, sup over orbits only at the end. | — | N5: the projection identity holds to 8·10⁻¹⁵; a pole in the wrong half-plane gives error 2.33. Ledger: √L·AL^{−3/2} = AL^{−1}. |
| **Cor 14** | Lower bound limsup ‖S‖_{C^{1,β}} ≳ A₀^{−(β−μ)/(1+μ)}; backward uniqueness | Correct. Makes no claim of unbounded growth. | — | N8: A₀ cancels exactly in the interpolation, and the bound is sharp on the scaling family A₀φ(x/λ). |
| **§8.2** | 3β ≥ 2z+5h ≥ 9z/2, with equality iff (1.1) | Correct and exact | — | NC5: HiGHS LP threshold 0.11246571 against β₃ = 0.11246572; exact elimination 3β − 9z/2 = (3/8)(6β²+26β−3); (h, v, w) = (η, 3η, 4η) makes all four constraints tight. |

**Display coverage.** All 76 `\label{eq:…}` displays were read and checked, and none is wrong. The breakdown by section:

| Section | Displays |
|---|---|
| §1 | (1.1), (1.2) |
| §2 | (2.1)–(2.6) |
| §3 | (3.1)–(3.7) |
| §4 | (4.1)–(4.18) |
| §5 | (5.1)–(5.19) |
| §6 | (6.1)–(6.18) |
| §7 | (7.1)–(7.6) |

Notes A1–A5 cover 42 labels explicitly. The other 34 were re-read in context before the freeze.

## 5. The brief's checklist items

**(a) Lemma 2 period regularity.** I confirmed the joint C^{2,β} route:
- φ = x√G, with ∇(x√G) = (2G+xG_x, xG_z)/(2√G).
- Both components are integrals of P'' ∈ C^{1,β}, so φ and its inverse ι are jointly C^{2,β}.
- Hence T(R,z) = √2∫₀^π ∂_vι(R cos t, z) dt is C^{1,β} and even.
- The composition with R = \|(u/√2, φ)\| uses T_R(0,z) = 0.

It does **not** use the buggy v1 C^{1,β}→C^{1,β} shortcut. The paper itself states why that shortcut fails, and my control reproduces the failure.

**(b) The new mechanism.**
1. **Angular L² on each orbit.** The witness (2.4) is the sup over orbits of the per-orbit ℓ² norm over m ≠ 0, and it is used consistently.
2. **Separate modulation width per unit band** (Lemma 8). This gives the exact T-balance A^{β/2}T^{1/4} = T^δL^{15pβ}, and the √(a_j e_j) term reproduces the (\|I\|/T)^{1/4} shape of the budget D_I.
3. **Velocity error times the filtered field in physical time** (Lemma 7, the moving error M). It is controlled through time L² by Plancherel and (4.11), and gives ‖e‖ ≲ A^{1+β}L^{7+80β−10000}.
4. **Half-derivative continuity** (Lemma 3 with §5.1). f_Ω = √d cancels the d^{−1/2} on every continuation in (6.15). Every differentiated denominator keeps an integrable diameter weight; (6.4) and (6.5) guard the circle cutoff.
5. **One label shift for a whole dyadic block** (Lemma 13). The phases 2\|sin(mπ/(4K))\| lie in [√2, 2) for every m in the block, at the same two times 0 and W.

The exact root (√187−13)/6 was verified. The §8.2 inequalities were verified exactly, both by linear program and by symbolic elimination. Every T-balanced item has a negative log margin; the smallest is −0.899, at the Lemma 12 label shift.

**(c) Logarithmic endpoint and Corollary 14.**
- The modulus (1.2) is used only as a velocity modulus, in the Lemma 6 secants.
- Exactly 10000 log powers are consumed in Lemma 7, through h^β L^{−10000}. Downstream the margins stay large; for example, Lemma 8 has L^{−4899} against L^{−3000}.
- C₀ enters the constants only.
- The reduction from β̄ > β₃ is valid.
- Corollary 14: the sup norm is conserved because the shell support is disjoint from the star. A₀ cancels exactly in the interpolation. Backward uniqueness follows by Gronwall.

**(d) Circularity, log factors, norm order and circular-orbit leaks.**
- No circularity. Lemmas 8 and 10 improve the bootstrap (4.5)–(4.6) strictly, so a continuity argument in t_* closes it. A is a sup over all times, all fixed points W_s and all orbits.
- No missing log factor. The log ledger was rebuilt independently, and `balance.py`'s 12 log margins agree with it.
- Norm order is correct: per orbit, ℓ² over harmonics and bands; sup over orbits only in the bootstrap and at the final contradiction. HANDOFF item 2 makes the same point.
- No leak near circles as d → 0. Each regime is handled:
  - d < 2T^{−1/3}: raw bound (6.5);
  - d < d_c: Lemma 10 extrapolation, with d_c^{p+γ} = T^{−p};
  - d ≤ 2p_K: Lemma 12;
  - Lemma 13: Δb ≪ d;
  - Lemma 6: sample diameters ≍ max(d, h₀).

## 6. Independent check summary

All blind scripts are in `blind/` and frozen; hashes are in `hashes/BLIND_FREEZE_sha256.txt`. They run single-threaded with `python3 -I`.

| Script | Positive checks | Adversarial or negative controls | Result |
|---|---|---|---|
| `check_A1_identities.py` | β₃ root and bracket; chart identity and Jacobian; Lemma 2 identities; period formula against Kepler; Ω_a, Ω_b < 0; Lemma 3 ∂_qE and √h kernel; e_m; 16π³ | \|v\|^{0.3} counterexample: the period is not C¹ | ALL_PASS |
| `exponent_ledger.py` | 112 monomial inequalities and identities in (T, L), exact in ℚ(√187) | Switches `--beta`, `--rawD`, `--Hstar`, `--alpha` | **112/112 PASS at β₃** |
| Ledger controls (`negctl_*.log`) | — | β₃ − 10⁻³ and β = 0.1124: 12 FAIL each, all T-exponent losses at the root-dependent balances. β = 0.1125 and β₃ + 10⁻³: only the β₃-specific identity (5.18) fails, and every inequality passes. `--rawD`: 20 FAIL, all by T^δ. `--Hstar 0.82` and `--Hstar 0.74`: 2 FAIL each. `--alpha 0.70`: 2 FAIL. `--alpha 0.80`: 3 FAIL. | Every control fails as intended |
| `negative_controls.py` | NC1–NC8 (detailed in §4) | Lemma 3 removed; modulation removed; α_* and H_* windows; LP threshold; block width; depth; fixed width | ALL_PASS |
| `lemma_numerics.py` | N1–N9 (detailed in §4) | Shear-free operator; Kepler and C^{3,β₃} slope controls; C^{1,β/2} data; wrong-half-plane pole; no √T | ALL_PASS. One benign scipy IntegrationWarning in N9, from the integrable inverse-√ fold singularity; the value stays bounded at 0.765. |

**Development record.** I report these for honesty; all were fixed before the freeze, and none bears on the paper.
- Four of my own controls were mis-specified at first and corrected:
  - NC5: tolerance matched to the LP solver.
  - NC6: the [K, 3K) "control" was wrong, because one shift separates even [K, 3K) by ≥ √2. It is now recorded as an observation.
  - N1: compared against the reference slope.
  - N3: replaced with extremal Weierstrass data.
- N2 at first used naive divided differences, which lost all precision below d ≈ 2·10⁻⁵. It was rewritten without cancellation and then gave clean slopes.
- Ledger switch runs initially failed to split arguments under zsh. A float-noise tolerance was added for numeric-β mode.

## 7. Findings

There are no F, SG, LRG or FS findings. All eight remarks are ES.

| # | Location | Remark | Suggested edit |
|---|---|---|---|
| ES-1 | Lemma 10, last paragraph | Extrapolating linearly below d_c needs the weighted values at d_c and 2d_c to be o(A), not merely ≤ A/2, because the extrapolant can triple them. The proof does show o(A) for every d ≥ d_c term, but the text cites only the "unweighted error O(d_c^p)". | Add: "all bounds for d ≥ d_c are o(A), so the weighted extrapolant is o(A)." |
| ES-2 | Before (6.9) (Dsup) | "4η+1/3 < 1" is stronger than needed. | Optional. |
| ES-3 | After (3.6), "(3.4) holds with D_* for s < 3/2" | For (3.4) alone, s < 2 suffices; s < 3/2 is what (3.7) needs. | Optional rewording. |
| ES-4 | Lemma 8 display L^{−4899}; (4.17) L^{−9800} | Both are valid but conservative. Lemma 7's proof gives ‖e‖ ≲ A^{1+β}L^{7+80β−10000}, which yields L^{−4996+40β}. | None needed. If edited, keep the inequality direction. |
| ES-5 | Lemma 10, (6.5), §6.6 | Four strict T-margins are tight at β₃ but not flagged in §8.2: 2η < 1/12 (0.0084), 2δ < (2−γ)/3 (0.0137), 2δ < 39/100 (0.0151), 39/50 + (s_*−1)/3 < p−δ (0.0336). Along δ = 5β/3, (6.5) reads 43β < 5. With δ(β) = (1/2−pβ)/2 these are lower bounds on β, e.g. β > (√129−9)/24 ≈ 0.098. The proof runs only at β₃, so nothing is affected. | List them next to the forcing equalities in §8.2, with the admissible windows α_* ∈ (0.7249, 0.7868) and H_*-exponent ∈ (0.7498, 0.8136), for future re-entry work. |
| ES-6 | §1, references | β₂ ∈ (0.1843, 0.1844) and [SD] Prop. 12 are cited, not re-proved. The [SD] source does state β₂ as the unique root in (0.1843, 0.1844), "near 0.18436". | None. This is a scope note. |
| ES-7 | `verify/replay.py`, `byte_check` | The "one-byte mutation rejected" controls are tautological for a SHA-256 comparison and add no evidence beyond the byte match itself. The five warning-detector controls are meaningful. | Describe them as sanity checks, not controls. |
| ES-8 | `verify/replay.py` and `reproduce.sh` | An in-place replay is not strictly read-only. It creates and deletes `.replay.XXXXXXXX` inside the package root and sets HOME there, which changes the root directory's mtime. It leaves no residue. | Recommend replaying a snapshot, as done here, or a `--workdir` option. |

## 8. Phase B: package replay, rebuild and scope alignment

**Replay and rebuild**

| Check | Result |
|---|---|
| Snapshot `cp -Rp` into `unblind/replay/`, plus the 3 INPUT neighbours | SHA identical to START (17/17). Unchanged after all runs (20/20 files). No leftover `.replay.*`. |
| `sh verify/reproduce.sh` (plain) | EXIT 0. Inventory and receipt agree (16). balance, modulation and chain logs byte-match. 8+5+6 = **19 controls rejected**. PDF byte match, 29 pp., "Final TeX log clean". |
| `sh verify/reproduce.sh --with-inputs` | EXIT 0, as above, plus "Read-only context agrees (3 files)". |
| PACKAGE.sha256 on the original (read-only `shasum -c`) | **16/16 OK.** The package has 17 files: the 16 listed plus PACKAGE.sha256 itself. None is unlisted. |
| INPUTS.sha256 against the real neighbours (read-only) | 3/3 OK: `alltime_rigidity_dini_closure`, `alltime_rigidity_signed_double_denom_v2`, `frontier_c_poisson_feedback` |
| Independent rebuild in my own dir, with pdfTeX 1.40.29 (TeX Live 2026) and the package's SOURCE_DATE_EPOCH | **Byte-identical** (`3f8773ed…7c6f3c`). 29 pages. 14 theorem-counter results (Th 1 … Cor 14). 76 equation labels. |
| Warnings in the independent rebuild | Pass 1: only the expected first-pass undefined-reference warnings. Passes 2 and 3: **0**. Final log: **0**; the one "warning" substring is the `infwarerr` package banner. No overfull or underfull boxes, missing characters or errors. |
| Independent re-runs of `balance.py`, `modulation.py`, `chain.py` | Byte-identical to the shipped logs. |
| `balance.py` against my ledger | Its 13 identities, 21 strict margins and 12 log margins all coincide with items I derived independently, e.g. moving error 1899 − 15pβ, diameter 1/12 − 2η, small circles, first derivatives. |
| HANDOFF cross-references | (2.4), (4.18), (5.17), (5.8), (6.11), (6.16) and (7.1) all point to the displays described. |

**Scope alignment**

| Claim and where it is made | Paper | Verdict |
|---|---|---|
| β > β₃ = (√187−13)/6 ∈ (0.1124, 0.1125) (STATUS, milestone, abstract, brief ≈ 0.11247) | Thm 1, (1.1) | Aligned |
| At equality, the extra velocity modulus with log^{−10000} (STATUS, milestone) | Thm 1, second part | Aligned |
| Strictly below β₂ ∈ (0.1843, 0.1844); the brief gives 0.18436 | §1 and the [SD] source | Aligned (β₂ not re-derived) |
| Spherical attractive 3D VP; stationary star with M > 0; compact exterior box; half-line or line; uniformly small zero-extended C^{1,β} (STATUS, milestone) | Thm 1 hypotheses; "All norms include the zero extension" | Aligned. The threshold depends only on mass, box and exponent, which is consistent with the shell theorem. |
| No recurrence, period, spectral or sign assumption; qualitative threshold (STATUS) | Text after Thm 1 | Aligned |
| Cor 14: amplitude-dependent floor on limsup ‖S‖_{C^{1,β}} (STATUS) | Cor 14 and its remark, which disclaims unbounded growth | Aligned |
| Open: plain endpoint, smaller β, Dini or C⁰ gradients; no sharpness claim; no damping claim (STATUS, milestone) | §8 | Aligned |
| AUDIT counts: 29 pp., 14 results, 76 labels, 19 controls, 0 warnings | Independent rebuild and replay | Confirmed |
| Receipt marked "unfiled", review "pending" | `milestone.json` | Confirmed |
| "Pages 1, 12, 22, 29 rendered and inspected" (AUDIT) | — | A process claim; not re-verified. I checked the page-1 text only, and title, abstract and Thm 1 agree. |
| "No shared registry was modified" (STATUS) | — | Not checked: the registry was out of scope and not opened. |

## 9. Isolation, hygiene and zero mutation

- **Where writes went.** Every write is inside `recurrence/independent_audit_sub_beta2_20261218/`, in `blind/`, `hashes/`, `unblind/` and this file. The target and all sibling directories were only read, by `cat`, `sed`, `grep`, `shasum`, `stat`, and `cp` on the source side.
- **No git commands** of any kind.
- **No registry, shared-file or memory update.** The brief overrides the CLAUDE.md research-handoff rule.
- **No temp files in /tmp from audit actions.**
  - Python ran with `-I` and `PYTHONDONTWRITEBYTECODE=1`, so there is no `__pycache__`.
  - The TeX build pointed HOME, TMPDIR, TEXMFVAR, TEXMFCACHE, TEXMFCONFIG and VARTEXFONTS into `unblind/indep_build/`.
  - The replay's tempdir was created and removed inside the snapshot.
  - The CLI harness's own internal bookkeeping is outside the scope of this statement.
- **Low CPU.** All runs were serial with OMP, OPENBLAS, VECLIB and MKL_NUM_THREADS = 1 (the replay adds its own limits) and `nice -n 10`.
- **Blind freeze held.** The `blind/` files are read-only and their hashes are rechecked in §10.

## 10. Start and end hash tables (generated mechanically at T3 = 2026-12-19T02:32:53Z)

Generated by a shell pipeline from `hashes/START_target_sha256.txt` (taken at T0 = 2026-12-19T01:43:45Z) and `hashes/END_target_sha256.txt` (taken at T3).

| File (under `recurrence/`) | START SHA-256 (T0) | END SHA-256 (T3) | Same |
|---|---|---|---|
| `alltime_rigidity_sub_beta2/HANDOFF.md` | `9bed53c1a79db45f6fe6900c94f487d597343da2255caae14a235732ef308d81` | `9bed53c1a79db45f6fe6900c94f487d597343da2255caae14a235732ef308d81` | yes |
| `alltime_rigidity_sub_beta2/PACKAGE.sha256` | `8579da1e72dc56a40b7b81bf412bc27b3abb33c1ea95f676c78e1b5020234341` | `8579da1e72dc56a40b7b81bf412bc27b3abb33c1ea95f676c78e1b5020234341` | yes |
| `alltime_rigidity_sub_beta2/STATUS.md` | `a564a00e9441342e8c3f285a77960a8be46438c7357f33179083d1418f0c155e` | `a564a00e9441342e8c3f285a77960a8be46438c7357f33179083d1418f0c155e` | yes |
| `alltime_rigidity_sub_beta2/milestone.json` | `e9ccbb00633b02477dcb01eb8399831d13a8c6d12d335179ef615a0fb21dea01` | `e9ccbb00633b02477dcb01eb8399831d13a8c6d12d335179ef615a0fb21dea01` | yes |
| `alltime_rigidity_sub_beta2/paper/main.pdf` | `3f8773eda7c657a2ac4205b76b99c456eb8a3dbd742ba4e1d739af71d13bb27b` | `3f8773eda7c657a2ac4205b76b99c456eb8a3dbd742ba4e1d739af71d13bb27b` | yes |
| `alltime_rigidity_sub_beta2/paper/main.tex` | `860a4e2fa63c0b838f1b049769e610e06849ab04d9928c5f356724a1c97c6f3c` | `860a4e2fa63c0b838f1b049769e610e06849ab04d9928c5f356724a1c97c6f3c` | yes |
| `alltime_rigidity_sub_beta2/verify/AUDIT.md` | `ce6564284234b03418d4e49a259b5a39296bab9bc53e34f31d1acad608977efc` | `ce6564284234b03418d4e49a259b5a39296bab9bc53e34f31d1acad608977efc` | yes |
| `alltime_rigidity_sub_beta2/verify/INPUTS.sha256` | `c8632e3b416f1248b8b2a96b08cb0a25c32930ef983a156d1253384ab110d3bf` | `c8632e3b416f1248b8b2a96b08cb0a25c32930ef983a156d1253384ab110d3bf` | yes |
| `alltime_rigidity_sub_beta2/verify/balance.log` | `7a4043b84c7a3cc1c1fb454b0fcf92aa5d3165e69c81532f7baffa5002693af3` | `7a4043b84c7a3cc1c1fb454b0fcf92aa5d3165e69c81532f7baffa5002693af3` | yes |
| `alltime_rigidity_sub_beta2/verify/balance.py` | `395d4b19f212d275e82bcefd2b2070503f4d8e1deb14360549326939acf6c13a` | `395d4b19f212d275e82bcefd2b2070503f4d8e1deb14360549326939acf6c13a` | yes |
| `alltime_rigidity_sub_beta2/verify/build.sh` | `81732db9355bd86409b27ebd3da11da4223898bf70e73ec726024af6c8a38652` | `81732db9355bd86409b27ebd3da11da4223898bf70e73ec726024af6c8a38652` | yes |
| `alltime_rigidity_sub_beta2/verify/chain.log` | `a17a2eafba2ee5b077238d34f3d979be16036565824283c3b10c2b16eb718c72` | `a17a2eafba2ee5b077238d34f3d979be16036565824283c3b10c2b16eb718c72` | yes |
| `alltime_rigidity_sub_beta2/verify/chain.py` | `18880baf70d8b369774209364d4673d1351fb56e52ffa296d784c9cdeb7d4989` | `18880baf70d8b369774209364d4673d1351fb56e52ffa296d784c9cdeb7d4989` | yes |
| `alltime_rigidity_sub_beta2/verify/modulation.log` | `983fc1181c50542d48b58e8e279c7fe00370c7991505b86327de4b87d87fd327` | `983fc1181c50542d48b58e8e279c7fe00370c7991505b86327de4b87d87fd327` | yes |
| `alltime_rigidity_sub_beta2/verify/modulation.py` | `2dde324a676675ba9934be1be5652ffcd3a20f3de9b8ce6a91397d6ee4ef8516` | `2dde324a676675ba9934be1be5652ffcd3a20f3de9b8ce6a91397d6ee4ef8516` | yes |
| `alltime_rigidity_sub_beta2/verify/replay.py` | `90ccf22b0eaefff2be2356a00f842b3ae21b23c9c4e49e1514d038be9721b0e6` | `90ccf22b0eaefff2be2356a00f842b3ae21b23c9c4e49e1514d038be9721b0e6` | yes |
| `alltime_rigidity_sub_beta2/verify/reproduce.sh` | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | yes |

| Whole-target check | Result |
|---|---|
| SHA-256 of all 17 files, START vs END | **IDENTICAL** |
| `stat` (size, mtime, mode) of all 20 entries, files and directories (directory mtimes would change if anything had been created or deleted), START vs END | **IDENTICAL** |
| Blind freeze: `BLIND_FREEZE_sha256.txt` (T1) vs a recheck at T3 | **IDENTICAL** (16 files) |

Target mutation by this audit: **NONE**.

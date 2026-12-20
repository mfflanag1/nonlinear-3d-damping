# Independent Blind Hostile Cross-Model Audit Report — C4-U Obligation 2

- **Target Package**: `recurrence/frontier_c_ultra_obligation2_recurrence/` (*Stationary competitors for screened stellar launches*, Flagship C4-U Obligation 2)
- **Producer**: Codex Ultra (`Codex, Frontier C4-U, 2026-12-20`)
- **Independent Auditor (3rd Model Family)**: Gemini 3 Pro / High-Reasoning Hostile Cross-Model Audit (`2026-12-20`)
- **Audit Directory**: `recurrence/independent_audit_frontier_c_c4u_obl2_gemini_20261220/`
- **Overall Final Verdict**: **PASS — MATHEMATICALLY SOUND & REPRODUCIBLE (0 Fatal, 0 Serious Gaps; 2 Local Repairable Gaps, 9 Formal Slips, 8 active Expository/Scope notes; 0 Rung 7 overclaiming; 100% byte-identical PDF & replay)**.

---

## 1. Executive Summary & Explicit Severity Counts (Blind vs Final)

### Severity Taxonomy
- **F (Fatal)**: Mathematical falsehood, counterexample, or structural failure invalidating a main theorem or claim.
- **SG (Serious Gap)**: Substantive missing proof step or unproven claim whose repair is non-obvious or threatens the stated strength/hypotheses.
- **LRG (Local Repairable Gap)**: Localized omitted step, edge-case check, or limit-passing margin repairable in 1–2 sentences without changing proof architecture.
- **FS (Formal Slip)**: Minor quantifier/scope slip, notation collision, or omitted hypothesis already satisfied in context.
- **ES (Expository / Scope)**: Clarity, compressed justification, external-citation interface note, or scope/overclaim check.

### Explicit Blind vs Final Counts

| Severity | Blind Count (Frozen `18:54:08Z`) | Final Count (Unblinded) | Delta | Notes |
|---|---:|---:|---:|---|
| **F** (Fatal) | **0** | **0** | `0` | No mathematical errors or counterexamples found. |
| **SG** (Serious Gap) | **0** | **0** | `0` | All proof architectures (Theorems A–D, §10) are complete and rigorous. |
| **LRG** (Local Repairable Gap) | **2** | **2** | `0` | LRG-1 (`axial.tex` L97–101 uniform margin $A_{U_n,j}(-\sigma) \ge aV+1$ for limit) and LRG-2 (`axial.tex` L38–48 vertical polarization closure starting from $f_1$ & continuity-based evenness). Both are 1–2 sentence local repairs. |
| **FS** (Formal Slip) | **9** | **9** | `0` | FS-1..FS-9 (minor scope/quantifier/notation slips; none affect validity). |
| **ES** (Expository / Scope) | **9** | **8** *(1 closed)* | `-1` | Blind ES-6 (external interface with `\cite{screen}`) verified and **closed** upon unblinded inspection of `../frontier_c_ultra_closure_attempt/paper/main.tex` (L329–377, L1170–1310). |

---

## 2. Targeted Hostile Attack Vectors (a)–(e)

All five high-risk mathematical mechanisms targeted by the audit protocol survived hostile line-by-line analysis and fresh blind Python verification:

- **(a) Enclosed-mass $3/4$ dilation contraction at $\lambda=0$ and $E + \lambda|x\times v|^2$ sorting (§§2–4)**: **SURVIVED.**
  - Comparison metric $d(m,n) = \inf\{\log c : m(r) \le c n(cr),\ n(r) \le c m(cr)\}$ satisfies exact and sharp equivalence $d \le \|\log(m/n)\|_\infty \le 4d$ (numerically verified ratio $= 4.0000$) and completeness on the admissible class.
  - Monotonicity $m \ge n \implies Tm \ge Tn$ holds across differing total masses via single sign change of $\Delta B(r)$ and zero full integral.
  - Exact scaling identity `(2)` $T_{p,\lambda}(n_c)(r) = T_{p,\lambda/c^2}(n)(cr)$ verified analytically and numerically to $1.83\times 10^{-5}$; cubic growth yields $3/4$ contraction at $\lambda=0$ (empirical ratios $0.565$–$0.624$) and $\gamma = (3+\eta)/4 < 1$ contraction for $0 \le \lambda \le \lambda_0$ with $\eta = 4\lambda_0 R_0^2 < 1$.
  - Classical $C^1$ regularity at $(x,v)=(0,0)$ holds even if $p'(0^+) \ne 0$ because $F \in C^1(\mathbb R^3)$, $U_m \in C^2(\mathbb R^3)$, and $A'(U_m(0)) = 0$.
- **(b) Exact height-Casimir preservation + exact energy matching at $\lambda \asymp \sqrt\delta$ + strict classical smoothing/dilation (§§5–6, §8)**: **SURVIVED.**
  - Quadratic energy bounds `(10)` $c\lambda^2 \le H(Q_{p,\lambda}) - H(Q_{p,0}) \le C\lambda^2$ hold via reversed `(4)` + `(7)` (upper) and equal-volume-ball replacement with exact algebraic identity `(11)` $\frac{BD}{10}(1+2/b-3b^{-2/3}) = \frac{BD}{10}(1-b^{-1/3})^2(1+2b^{-1/3})$ verified to $10^{-13}$ (lower).
  - Continuity/bisection yields exact crossing $H(Q_{p,\lambda_e}) = H(f)$ with $\lambda_e \asymp \sqrt G$ without assuming monotonicity or differentiability in $\lambda$.
  - Dilation `(8)` $C(x,v) = a^{-3/2} B(x/a, \sqrt a\,v)$ matches energy exactly and gives strict decrease `(9)` $D_y(C) = D_{a^{3/2}y}(q) \le D_{a^{3/2}y}(p) < D_y(f)$ for all $0 < y < \max f$, implying strict decrease of every nonaffine finite continuous convex Casimir vanishing at $0$ (including singular-slope $-\sqrt{u}$ and $u\log u$).
  - Section 8 smoothing at $\epsilon = \delta^{5/8}$ sits strictly inside the exact open exponent window $3/5 < \theta < 2/3$, bypassing $\|q - p_*\|_\infty = O(\delta^{5/24}) \gg \sqrt\delta$ via the $s^{-1/2}$-weighted $L^1$ bound `(15)` ($O(\delta^{2/3}+\delta^{25/48}) = o(\sqrt\delta)$) and symmetrized energy bound $O(\delta^{25/24}+\delta^{29/24}) = o(\delta)$, and yielding phase $C^1$ convergence $C_\delta \to f_*$ (confirmed end-to-end in Blind Check 3).
- **(c) $\sqrt\delta$ fitted force distance against independent band rotations and translations (§7)**: **SURVIVED.**
  - Global velocity polarization across the perpendicular bisector of ANY two congruent velocity balls with pointwise kinetic energy gap (even with $v_2 \ne 0$) satisfies $|Rv|^2 - |v|^2 = -4((v-m)\cdot n)(m\cdot n) > 0$ on the origin's side (verified in 1,000 random 3D trials), preserving continuity, heights, and $\rho(x)$ while saving $\ge c'\delta$ kinetic energy, yielding $G_\delta \asymp \delta$.
  - Trial mass response `(12)` $T_{p_*,\lambda} m_*(r) - m_*(r) \ge c_0 \lambda$ on $[r_0, 2r_0]$ + split-potential contradiction proof yields $\|F_{Q_{p,\lambda}} - F_*\|_2 \asymp \lambda \asymp \sqrt\delta$ (verified numerically in Blind Checks 1 & 3).
  - Centered rigid fit $b = 0$ maximizes $\langle F_Q, F_*(\cdot - b)\rangle = 4\pi \int \rho_Q(x)(-U_*(x-b))\,dx$ by ball-intersection monotonicity (verified numerically); $O(\delta)$ comparison bound yields $\operatorname{dist}_2(F_{W_\delta}, \mathcal L_\delta) \asymp \sqrt\delta$ and window integral $\asymp S/\sqrt\delta$ with no $\delta \leftrightarrow t$ swap.
- **(d) Theorem D signed-$L_3$ conditional rearrangement & $c\delta$ dipole separation (§9)**: **SURVIVED (with 2 localized 1-line repairs LRG-1, LRG-2).**
  - Cylindrical Jacobian $d\nu\,dj = 2\pi\,dR\,dz\,du\,dw\,dj$, $4\pi^2$ fiber volume (verified within $0.46\%$ by 4D Monte Carlo), all Lieb–Thirring/Hölder/energy exponents ($5/3, 1/5, 1/6, 7/6, 7/3, 2/3$), lower bound `(A)`, outer sublevel box at $\sigma/2$, Arzelà–Ascoli compactness, $L^1$ limit $h_U$, weak steady transport in $C^1$ potential $U$ (requiring no Lipschitz $F$), and inversion-isometry $c\delta$ dipole separation are all mathematically sound once LRG-1 and LRG-2 are stated explicitly.
- **(e) Section 10 weak closure & Lie-group symmetry reduction (§10.1–10.5)**: **SURVIVED.**
  - $L^2$ force precompactness, connected cluster set in $\mathrm{SO}(3)/H$, Haar-averaging lift to $\mathfrak{so}(3)^{V_4} = \{0\}$ and $\mathfrak{so}(3)^{\mathrm{SO}(2)} = \mathfrak{so}(2) \subset \mathfrak{h}$ (verified via explicit $3\times 3$ matrices), and $G$-equivariant exponential map prove finite fixed-point set $\implies$ strong inertial convergence $F(t) \to F_\infty$.
  - Time-averaged label Young measure $\nu_z$, stationary label kernel `(L)` with exact phase Jacobian cancellation $a^{3/2} \cdot a^{-3/2} = 1$ and exact first-integral scaling $E_B = a E_C,\ |x'\times v'|^2 = a^{-1}|x\times v|^2$, dyadic measurable sampler, and $N\theta/(2\pi)$ angular sampling ($N \ge 2$) yielding weak-$*$ closure at exact energy, force, joint distribution, momentum, and spin are completely airtight (verified in Blind Check 2).

---

## 3. Full Result-by-Result Audit Table

| # | Result / Component | File & Lines | Blind Verdict | Final Verdict | Findings / Notes |
|---|---|---|---|---|---|
| 1 | Setup: $H(f)$, virial identity, $p = f^\downarrow$ continuity | `paper/main.tex` L83–113 | PASS | **PASS** | ES-1 |
| 2 | **Theorem A** (weak cone & classical strict equilibrium) | `paper/main.tex` L114–122; `construction.tex` §§2, 3, 5 | PASS | **PASS** | FS-1, FS-2, FS-4, ES-1, ES-2, ES-3 |
| 3 | **§2** Radial contraction, metric $d$, scaling `(2)`, $3/4$ factor, $C^1$ | `paper/construction.tex` L1–89 | PASS | **PASS** | ES-2; verified in Blind Check 1 |
| 4 | **§3** Polarization, `(3)`–`(4)`, nonspherical strictness, $\varepsilon$-truncation | `paper/construction.tex` L90–150 | PASS | **PASS** | FS-2, ES-3; verified in Blind Check 2 |
| 5 | **§4** Positive $\lambda$ contraction ($\gamma=(3+\eta)/4$) & stability `(5)`–`(7)` | `paper/construction.tex` L151–221 | PASS | **PASS** | FS-3 |
| 6 | **§5** Even smoothing, dilation `(8)`, strict decrease `(9)`, Casimirs | `paper/construction.tex` L222–258 | PASS | **PASS** | FS-1, FS-4; verified in Blind Check 2 |
| 7 | **Theorem B** & **§6** Quadratic energy `(10)`–`(11)`, root $\lambda_e \asymp \sqrt G$, common box | `paper/main.tex` L130–139; `construction.tex` L259–328 | PASS | **PASS** | FS-4, ES-1, ES-3; verified in Blind Checks 1–3 |
| 8 | **Theorem C** & **§7** Screened inputs, $G_\delta \asymp \delta$, field `(12)`, rigid fits `(13)` | `paper/main.tex` L148–172; `construction.tex` L329–451 | PASS | **PASS** | ES-1, ES-4, ES-5; blind ES-6 **closed** on unblinding; verified in Blind Checks 1–3 |
| 9 | **§8** Phase $C^1$ regularity at $\epsilon=\delta^{5/8}$, `(14)`–`(15)`, smoothing energy | `paper/construction.tex` L453–539 | PASS | **PASS** | FS-5, ES-5; verified in Blind Checks 1 & 3 |
| 10 | **Theorem D** & **§9** Signed-$L_3$ conditional equilibrium & $c\delta$ dipole gap | `paper/axial.tex` L1–186 | PASS w/ 2 LRG | **PASS w/ 2 LRG** | LRG-1, LRG-2, FS-6, FS-7, FS-8, ES-7, ES-9; blind ES-6 **closed**; verified in Blind Check 2 |
| 11 | **§10.1** Force $L^2$ compactness & $V_4 / \mathrm{SO}(2)$ orbit reduction | `paper/limits.tex` L3–43 | PASS | **PASS** | ES-8; verified in Blind Check 2 |
| 12 | **§10.2–10.3** Averaged advected labels & stationary kernel `(L)` | `paper/limits.tex` L45–121 | PASS | **PASS** | Clean |
| 13 | **§10.4** Weak-$*$ closure at exact force, energy, moments, spin | `paper/limits.tex` L123–153 | PASS | **PASS** | FS-9; verified in Blind Check 2 |
| 14 | **§10.5** Virial/torque, return inequality, scope honesty | `paper/limits.tex` L155–178 | PASS | **PASS** | ES-9; **0 Rung 7 overclaiming** |
| 15 | Package manifests, metadata, & isolated replay (`reproduce.py`, PDF) | `PACKAGE.sha256`, `verify/*`, `STATUS.md`, `milestone.json` | *(blind)* | **PASS** | 14/14 manifest OK, 4/4 inputs OK, 14/14 milestone evidence OK, byte-identical replay stdout & PDF (`cmp` exit 0), 0 TeX warnings |

---

## 4. Complete Findings Catalog

### Local Repairable Gaps (LRG: 2)
1. **LRG-1 (`paper/axial.tex` L97–101, L123–131)**: Line 97–98 takes $-\sigma < 0$ with $A_{U_n,j}(-\sigma) > aV$. Passing $n \to \infty$ from bare strict inequality yields only $A_{U,j}(-\sigma) \ge aV$, whereas strict $A_{U,j}(-\sigma) > aV$ ensures the $-\sigma$ cutoff does not touch occupied ranks of $h_U$. *Repair (1 line)*: use the proved linear-in-$D$ lower bound to choose $A_{U_n,j}(-\sigma) \ge aV + 1$ uniformly in $n$ and $|j| \le L$.
2. **LRG-2 (`paper/axial.tex` L38–48)**: Vertical symmetrization omits two local sentences: (i) when $\rho$ is not even, start the uniform polarization closure from the $z=0$ polarized state $f_1$ so the minimizer $g^*$ inherits $H(g^*) \le H(f_1) < H(f)$; (ii) since $z \mapsto -z$ preserves $z^2$, minimizing $\int z^2 g$ enforces $g(z_1) \ge g(z_2)$ on strictly unequal $|z_1| < |z_2|$, and evenness $g(z) = g(-z)$ then follows by continuity of $g$ (preserved by horizontal polarizations).

### Formal Slips (FS: 9)
1. **FS-1 (`paper/construction.tex` L224–226, L234)**: Qualify *"starting at $Q_{p,\lambda}$ whenever $H(Q_{p,\lambda}) < H(f) < 0$"* to $(p,\lambda)$ in Section 4's small-$\lambda$ contraction regime where `(7)` holds (always satisfied in Theorems A–C).
2. **FS-2 (`paper/construction.tex` L92)**: Add *"nonzero"* ($M > 0$) to the statement of `(3)`.
3. **FS-3 (`paper/construction.tex` L204–219)**: Explicitly carry the uniform neighborhood bounds from L177 into `(6)`–`(7)` (bounded $\max p$, small $\lambda + \|p-p_0\|_\infty$ for $T_{p,\lambda} m_0 \ge \frac12 m_0$ in $\log$ on L209, both pairs in the self-mapping regime).
4. **FS-4 (`paper/construction.tex` L234, L322)**: Note $\epsilon \le V - |\{p > 0\}|$ so smoothed $q$ stays within rank bound $V$.
5. **FS-5 (`paper/construction.tex` L493–496)**: After proving $\|F_{Q_{q,\lambda_s}} - F_{Q_{p_*,\lambda_s}}\|_2 = o(\sqrt\delta)$ at $\epsilon = \delta^{5/8}$, state that combining with $\|F_{Q_{p_*,\lambda_s}} - F_*\|_2 \asymp \lambda_s$ gives the **two-sided** estimate $\|F_{Q_{q,\lambda_s}} - F_*\|_2 \asymp \sqrt\delta$ (not only the lower bound).
6. **FS-6 (`paper/axial.tex` L138–140)**: State spherical means of $-U_n$ *"lie in $[0, M/l]$"* (from $-U_n \ge 0$) rather than *"is at most $M/l$"*, explicitly killing both signs of the constant $c$ in $U = U_{h_U} + c$.
7. **FS-7 (`paper/axial.tex` L152 vs L11)**: Harmonize *"For each $j$"* (L152) with Theorem D's *"for a.e. signed $j$"* (L11) (or note pointwise truth for the explicit representative $h_U$ given LRG-1).
8. **FS-8 (`paper/axial.tex` L167)**: Mention rigid rotation $O \in \mathrm{SO}(3)$ alongside translation $b$ in the dipole contradiction (absorbed into independent band orientations $\ell$ while leaving spherical $F_*, P_b, \rho_\psi$ invariant).
9. **FS-9 (`paper/limits.tex` L132 vs L98, `construction.tex` L236, `axial.tex` L28)**: Rename the measurable sampler $B(\text{other coordinates}, u_0)$ to avoid overloading $B$ (height bound in §9; pre-dilation classical state in §5 & §10.3).

### Expository / Scope Notes (ES: 9 blind $\to$ 8 active final, 1 closed)
- **ES-1** (`main.tex` L99–160): Clarify §1 terminology (weak/classical equilibrium, weak nonstationarity, "moments", box containing $\operatorname{supp}(f_*)$, repeating "continuous, nonnegative" in Theorem C inputs).
- **ES-2** (`construction.tex` L85–88): Clarify *"positive power $3/2$ in $A$"* refers to $(e-U_m)_+^{3/2}$ in the integrand (with $A \sim (e-U_m(0))^3$, $A'(U_m(0))=0$, $F\in C^1$, $U_m\in C^2$).
- **ES-3** (`construction.tex` L114–138, L300–328): Make explicit 1-line bridges in §3 (heights under uniform convergence; reflections generating $O(3)$; lifting $\Delta\rho$ signs to phase) and §6 ($\sqrt{2G/c} \le \lambda_0$; connected positivity of dilated $C$ and $G=0$ case).
- **ES-4** (`main.tex` L153–156, `construction.tex` L368–373): Clarify pointwise kinetic gap and note $|Rv|^2-|v|^2 = -4((v-m)\cdot n)(m\cdot n) > 0$ for arbitrary $|v_1| > |v_2|$.
- **ES-5** (`construction.tex` L477–481, L420–422, L514–515): Note §8 relies only on abstract Theorem C hypotheses and retains §7 dilation/rigid-fit bounds.
- **ES-6** *(BLIND ONLY — **CLOSED ON UNBLINDING**)*: Blind audit flagged the external launch-formula interface with `\cite{screen}`. Upon unblinding, direct read-only inspection of `../frontier_c_ultra_closure_attempt/paper/main.tex` (L329–377, L1170–1310) verified every cited launch property ($u=1/4<1/2$, $\delta\xi^{-5/4}\to 0$, $L^1\cap L^2$ cloud convergence, $C^\infty_c$ cubic bands with $x_1 x_2 x_3$ tensor, and exterior regular-ellipse support for the extra spherical bumps $P_j(a,d)$).
- **ES-7** (`axial.tex` L123–131): Note uniform Lipschitzness of $e \mapsto A_{U_n,j}(e)$ on $(-\infty, -\sigma]$ when passing $A_{U_n,j}(E_n) \to A_{U,j}(E)$.
- **ES-8** (`limits.tex` L5, L13, L20): Note $L^2$-continuity of $t \mapsto F(t)$ (connectedness of tail closures) and inherited zero-center/zero-momentum hypotheses in §10.1.
- **ES-9** (`axial.tex` L184–186, `limits.tex` L155–178, `STATUS.md`, `milestone.json`, `verify/AUDIT.md`, `work_c4u_obligation2/VERDICT.md`): **ZERO Rung 7 overclaiming.** Every document cleanly distinguishes static obstruction from dynamical reachability, keeps late fitted diameter and confinement of the screened orbit explicitly OPEN, and disclaims any $\sqrt\delta$ bound in the axial signed-$j$ class.

---

## 5. Blind-vs-Unblinded Diff

| Dimension | Blind Phase A (`blind/BLIND_VERDICTS.md`) | Unblinded Phase B | Diff |
|---|---|---|---|
| F / SG / LRG / FS | `0 / 0 / 2 / 9` | `0 / 0 / 2 / 9` | **Exact match (0 changes)** |
| ES | `9` (incl. open `\cite{screen}` interface ES-6) | `8` active (ES-6 verified & **closed**) | `-1` (external interface verified against sibling TeX) |
| Author self-audit alignment | Blindly identified every load-bearing step in §§1–10 | `verify/AUDIT.md` lists the exact same 7 load-bearing steps & exponents ($\delta^{25/24}, \delta^{29/24}, \delta^{25/48}, \delta^{1/24}$) and explicitly notes *"Author-side checks only. Independent mathematical review pending."* | Full alignment; our blind audit additionally surfaced 2 localized §9 compressions (LRG-1, LRG-2) and 9 FS items. |
| Numerics comparison | 3 fresh blind scripts on actual 3D Lane–Emden ($k=1.2, n=2.7$) + symbolic/MC checks: ALL PASS | `verify/identities.py` (13 rational checks + 13 failing controls) + `verify/radial_check.py` (36 waterbags, 480 & 960 shells): ALL PASS | Complementary & mutually consistent; neither claims numerical proof. |
| Rung 7 overclaiming | 0 in `paper/*.tex` | 0 across `STATUS.md`, `milestone.json` (`unfiled: true`, `review.status: pending`), `verify/AUDIT.md`, `verify/REPLAY.txt`, `work_c4u_obligation2/VERDICT.md` | **0 overclaiming** |

---

## 6. Isolated Package & Replay Verification Summary

All replay commands were executed in isolated `replay/frontier_c_ultra_obligation2_recurrence/` (and standalone build in `replay/standalone_build/`) with `TMPDIR` inside the audit directory, single-threaded BLAS/OMP, `python3 -I -B`, using project Python `/Users/maxf/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3` (Python 3.12.16). Target directory was NEVER written to.

1. **`shasum -a 256 -c PACKAGE.sha256`**: **14/14 OK** (closed manifest covering all 14 non-manifest files in the 15-file target directory).
2. **`shasum -a 256 -c verify/INPUTS.sha256`** (read-only): **4/4 OK** (`../angle_time/notes/CONTRACT.md`, `../frontier_c_ultra_closure_attempt/paper/main.tex`, `../frontier_c_17c_moving_axis_confinement/paper/shape.tex`, `../frontier_c_17c_moving_axis_confinement/paper/competitor.tex`).
3. **`milestone.json` evidence check**: **14/14 SHA-256 digests verified** (including `../work_c4u_obligation2/VERDICT.md` = `e2662f13bf0c674d98e2df83946d631a91a62947cf812365695eb75eed8f436f`).
4. **Isolated `python3 -I -B verify/reproduce.py`**:
   - Exit code: **`0`**.
   - `diff -u verify/REPLAY.txt logs/reproduce_replay.log`: **exit code `0` (100% byte-identical stdout!)**.
   - 13 rational checks and 13 altered controls: **PASS**.
   - Two-grid radial quadrature (480 shells virial residual `6.09e-05` $\to$ 960 shells `1.48e-05`; `dH/lambda^2 = 3.238244`, `dF/lambda = 2.308758` at $\lambda = 10^{-4}$): **PASS**.
   - Two fresh 3-pass TeX builds match each other and stored PDF (`15 pages`, SHA-256 `cefb5d818247353429428e06a8fcc4252c40eddc9bd529922cee01746df7f11e`).
5. **Independent standalone 3-pass `pdflatex` build + `cmp`**:
   - Passes 1, 2, 3 exit codes: `0, 0, 0`.
   - `cmp -l replay/standalone_build/main.pdf <target>/paper/main.pdf`: **exit code `0` (100% BYTE-IDENTICAL PDF)**.
   - `grep -Ec "Warning|Overfull|Underfull|Missing character|^!" main.log`: **`0` lines**.

---

## 7. UTC Audit Timeline

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T17:46:32Z` | **START PIN**: Pinned SHA-256 and `lstat` (`type, size, mtime_ns, mode`) of all 15 files in `recurrence/frontier_c_ultra_obligation2_recurrence/` into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`. Listed ONLY `paper/*.tex` (4 files, 1,145 lines). |
| `2026-12-20T17:46Z–18:45Z` | **PHASE A (STRICTLY BLIND)**: Line-by-line adversarial TeX audit of all 1,145 lines by main auditor + 3 parallel blind hostile subagents (Sec 1–6 completed `18:29:06Z`, Sec 7–8 completed `18:37:05Z`, Sec 9–10 completed `18:45:01Z`). |
| `2026-12-20T18:45Z–18:52:38Z` | **BLIND NUMERICAL & SYMBOLIC VERIFICATION**: Authored and ran 3 independent single-threaded blind Python scripts (`blind_check_1_radial_contraction.py`, `blind_check_2_symbolic_algebra_axial_limits.py`, `blind_check_3_end_to_end_screened_and_c1.py`); all 3 passed (`logs/blind_check_{1,2,3}.log`). |
| `2026-12-20T18:54:08Z` | **BLIND FREEZE**: Wrote `blind/BLIND_VERDICTS.md` and froze SHA-256 digests of blind verdicts, scripts, and logs into `hashes/BLIND_FREEZE_SHA256.txt` (`BLIND_VERDICTS.md` = `bfd0141eb934aa50f57eb6ae700039af5daa17bf1cd0b11bb7325077170e684f`). |
| `2026-12-20T18:54:19Z` | **UNBLIND START (PHASE B)**: Unblinded `PACKAGE.sha256`, `STATUS.md`, `milestone.json`, `verify/*`, and read-only sibling references (`work_c4u_obligation2/VERDICT.md`, `frontier_c_ultra_closure_attempt/paper/main.tex`, `angle_time/notes/CONTRACT.md`). |
| `2026-12-20T18:54Z–18:55:20Z` | **ISOLATED REPLAY & PDF VERIFICATION**: Verified `PACKAGE.sha256` (14/14 OK), `verify/INPUTS.sha256` (4/4 OK), isolated `verify/reproduce.py` (byte-identical to `verify/REPLAY.txt`), standalone 3-pass `pdflatex` (0 warnings, byte-identical PDF via `cmp`). |
| `2026-12-20T18:55:46Z` | **END PIN & INVARIANCE PROOF**: Pinned `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; confirmed 0-byte diff vs START on SHA-256 and on `(type, size, mtime_ns, mode)` across all 15 files, and verified `BLIND_FREEZE_SHA256.txt` (7/7 OK). |

---

## 8. Hash & Stat Invariance Proof + Isolation Attestation

- **Target file count**: `15` (START) vs `15` (END).
- **`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt`**: **exit code `0` (empty diff — 100% identical SHA-256 across all 15 target files)**.
- **`diff -u` of `START_STAT.txt` vs `END_STAT.txt`** (excluding `# UTC_TIMESTAMP` header): **exit code `0` (empty diff — 100% identical `type`, `size`, `mtime_ns`, and `mode` across all 15 target files)**.
- **Blind freeze integrity (`hashes/BLIND_FREEZE_SHA256.txt`)**: **7/7 OK** (`blind/BLIND_VERDICTS.md` unchanged since `2026-12-20T18:54:08Z`).
- **Strict isolation compliance**:
  - **ZERO** `git` commands executed.
  - **ZERO** `/tmp` files written (`TMPDIR` set inside audit directory; no shell here-docs used; all scripts written via `write_file`).
  - **ZERO** modifications to `recurrence/frontier_c_ultra_obligation2_recurrence/`, any sibling directory, any shared registry, or any handoff file.

### Pinned Target File Table (START = END Identical)

| File | Size (B) | Mode | `mtime_ns` | SHA-256 (START = END) |
|---|---:|---:|---:|---|
| `PACKAGE.sha256` | 1172 | `0o644` | `1797787152425619994` | `73c5baf6197c6d2245d263bee94f13bb614d92e3a02f647ccf827601c2c2921b` |
| `STATUS.md` | 3825 | `0o644` | `1797787076414778018` | `f22c401f32c955c2edb96a33e87eb98afa66cc8a9363595513cafab253a0ab4d` |
| `milestone.json` | 5226 | `0o644` | `1797787152424921106` | `4d12ba1017aab4880c371701c928dc15b2be85be19a2f040306cd72fe8134dda` |
| `paper/axial.tex` | 9987 | `0o644` | `1797786881641705017` | `3e2c18c0b046fc0455bada8fe017f1aaecb994465bfdd1110784adf1e0e44e8f` |
| `paper/construction.tex` | 27179 | `0o644` | `1797786970883773519` | `d28b161d53c04a92891e135706ef26c5dc5bd4c98f2984640735b92238e99b3d` |
| `paper/limits.tex` | 9679 | `0o644` | `1797786970907790147` | `4f0be55d0de923df76cadaf3a4ef7cf50db278526477735bf0ed612cbda076ec` |
| `paper/main.pdf` | 402197 | `0o644` | `1797786992552446730` | `cefb5d818247353429428e06a8fcc4252c40eddc9bd529922cee01746df7f11e` |
| `paper/main.tex` | 11481 | `0o644` | `1797786970833743138` | `d47b3c4c99da8b7e539006b4112b9bf591f5f03dc5dc4e1744c3fd22959acf13` |
| `verify/AUDIT.md` | 5619 | `0o644` | `1797787112996482210` | `271e24f5a0cbddc9782106c3e5369e3ad1d4aa58d2f04fd00af783a1b331b33b` |
| `verify/INPUTS.sha256` | 468 | `0o644` | `1797787020252456512` | `57b5c4050210ef2aeb73a1f5b55df9d49fe9dde1a791412b8e22ab5a94b34610` |
| `verify/REPLAY.txt` | 1276 | `0o644` | `1797787001160477009` | `9ee5885b8beff3907ab5c5f0067dfeccb91ff5df0e2336883e5d247e1d1b7955` |
| `verify/diagram.py` | 1739 | `0o644` | `1797786970859919776` | `c1d96e1e5486ea2d8d17e7991dbd871b2f99278e8c70b5f0c8ed596c25ae786d` |
| `verify/identities.py` | 2582 | `0o644` | `1797786271543468796` | `08f33f7b1cfeaf25e6ba339ec793e9c59d7b9d2bb3a0a4b29d7f4f360a62128d` |
| `verify/radial_check.py` | 2916 | `0o644` | `1797786271543803089` | `ed9907e1d5d9ad41955e5607da2dc935e01f2056fe15ea6a050cd885ffa071b5` |
| `verify/reproduce.py` | 2787 | `0o644` | `1797786990464410181` | `2d095adbe9ccda073aebab7eddf6941fec6f8fd73f3126ed3e2244a06e3f4b6f` |

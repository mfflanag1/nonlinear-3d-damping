# REVIEW — `recurrence/frontier_c_spherical_cutoff_damping_v2/` (Stream B v2)

**Strict blind, hostile, cross-model closure audit (3rd independent model family).**
- **Auditor:** Gemini Neon (extra-high effort), independent of both the producing model (Codex) and the v1 auditor (Claude Opus 5.5).
- **Window (UTC):** `2026-12-20T06:08:37Z` – `2026-12-20T06:36:43Z`.
- **Audit directory:** `recurrence/independent_audit_spherical_cutoff_v2_gemini_20261220/`
- **Target (read-only throughout):** `recurrence/frontier_c_spherical_cutoff_damping_v2/` — *Finite-time nonlinear damping at a moving stellar boundary: Two launch classes for a self-gravitating polytrope of index two* (Draft V2, 19 December 2026; 28 pp., 16 numbered results, 60 labeled equations, 83 labels, 7 citations, 2,209 expanded TeX lines across 7 `.tex` files).

---

## 0. Verdict at a Glance

### Explicit Severity Counts (Blind & Final)

| Phase | Fatal Flaws (**F**) | Serious Gaps (**SG**) | Local Repairable Gaps (**LRG**) | Formal/Structural Slips (**FS**) | Editorial Slips (**ES**) |
|---|---:|---:|---:|---:|---:|
| **Phase A — Blind** (frozen `06:34:35Z`) | **0** | **0** | **0** | **1** *(harmless)* | **5** |
| **Phase B — Final** (post-unblinding) | **0** | **0** | **0** | **1** *(harmless)* | **5** |

- **Mathematical soundness:** **16/16 numbered results PASS** as conditional theorems given the explicitly declared external premises (`(R)`, causal inverse `(1.3)`, static gap of `[launch]`, and `[smooth, Thm. A]` via the unrefereed $k=2$ transfer in Section 2.2). **Zero fatal flaws, zero serious gaps, zero locally repairable gaps.**
- **v1 closure & zero regressions:** **100% of v1's active findings (FS-1 + ES-1, ES-2, ES-3, ES-4, ES-6; ES-5 was withdrawn in v1) are cleanly closed** in v2, with **zero regressions** verified by a complete read-only line-by-line v1-vs-v2 diff across all 7 `.tex` files.
- **Independent blind catch (new harmless FS-1):** Our blind audit identified 1 minor, mathematically harmless statement-vs-proof quantifier slip carried over untouched from v1 in Corollary 14 (`tube.tex:460–461` vs `532–533`): the statement imports $A$ as fixed from Section 3.1 (where only $3aA \ge 11$ is demanded), whereas the proof writes *"$\mathbf 1_{t>L} U_Q$ now costs $Ce^{-12N}$ by increasing $A$"*. Mathematically harmless because $3aA \ge 11$ already yields $\delta e^{-11N} \le e^{-11N} \ll \delta^{-1/2} e^{-4N}$ and $11 > 61/24$, so Corollary 14 holds verbatim without increasing $A$.
- **Replay & cryptographic integrity:** Isolated `sh verify/reproduce.sh --with-inputs` passed cleanly on **both** Python 3.10.14 and Python 3.15.0 (reference toolchain), verifying **20/20** `PACKAGE.sha256` files (+ manifest), **19/19** `milestone.json` evidence hashes, **13/13** `verify/INPUTS.sha256` pins, **2,613** exact comparisons (**424** rejected controls) + **97** numerical comparisons (**79** rejected controls) = **503 rejected controls** (byte-identical logs), **0** final TeX warnings/bad boxes/missing characters, **28** rendered pages, **83/83** referenced labels, and a **byte-identical PDF** (`cmp` exit 0, SHA-256 `e303ccf2…7ff5c45`) in both package replay and standalone 3-pass `pdflatex` rebuild.
- **Rung 7 / global-damping overclaiming:** **ZERO instances.** Every package document and the PDF explicitly state that Global C-POS-HIGH and Rung 7 remain **OPEN**, all results are conditional and finite-time, and Proposition 16's block bounds `(4.1)–(4.2)` remain open.
- **Target invariance:** **21/21 target files** are **100% identical START → END** in SHA-256, byte size, `mtime`, and permissions (`cmp` exit 0 on both `START_SHA256.txt`/`END_SHA256.txt` and `START_STAT.txt`/`END_STAT.txt`), and **13/13** sibling inputs verify intact in place.

---

## 1. Protocol & Strict Isolation Compliance

1. **START pin (`06:08:37Z`):** Pinned SHA-256 (`hashes/START_SHA256.txt`) and `stat -f "%Lp %z %m %N"` (`hashes/START_STAT.txt`) for all 21 target files without reading any non-TeX contents.
2. **Phase A — Strictly Blind (`06:08:37Z` – `06:34:35Z`):**
   - Opened **ONLY** v2 `paper/{main,lag,result,current,tube,precision,closure}.tex` (all 2,209 expanded lines read in full).
   - Dispatched 3 parallel strictly blind `research` subagents (read-only sandbox, restricted strictly to v2 `paper/*.tex`) covering (`lag.tex` + `current.tex`), (`result.tex`), and (`tube.tex` + `precision.tex` + `closure.tex` + `main.tex`), and independently adjudicated every candidate finding directly against the TeX.
   - Executed 5 fresh single-threaded blind Python verification scripts (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit `tmp/`) against an independently integrated $k=2$ ($n=7/2$) Lane–Emden polytrope.
   - Froze `blind/BLIND_VERDICTS.md` (`SHA-256: 7c4135678943ec6dce181d5c58a9bab25dad62c4470d01ad23edf584177a465c`) and all blind scripts/logs into `hashes/BLIND_FREEZE_SHA256.txt` at `06:34:35Z` **before opening any non-TeX file**.
3. **Phase B — Unblinded (`06:34:35Z` – `06:36:43Z`):**
   - Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/{reproduce.sh,check.py,exact.py,exact.log,numerical.py,numerical.log,build.log}`, and v1's audit report `independent_audit_spherical_cutoff_damping_20261219/REVIEW_SPHERICAL_CUTOFF_DAMPING.md`.
   - Performed a read-only Python `difflib` diff of v1 vs v2 `paper/*.tex`.
   - Built a clean mirrored copy of the 21 package files and 13 input files inside `replay/` and ran `sh verify/reproduce.sh --with-inputs` on both Python 3.10.14 and Python 3.15.0, plus a standalone 3-pass `pdflatex` rebuild and `cmp` directly against target `paper/main.pdf`, plus a full overclaiming scan across all package docs and PDF text.
4. **END pin (`06:36:43Z`):** Re-pinned SHA-256 and `stat` for all 21 target files, verified `cmp` exit 0 against START, re-verified `BLIND_FREEZE_SHA256.txt` (11/11 OK) and all 13 `verify/INPUTS.sha256` files in place (13/13 OK), and confirmed `audit/tmp/` has `0` files.
5. **Isolation guarantees:** **Zero** git commands; **zero** `/tmp` files written; **zero** shell here-docs used; **zero** modifications to target, sibling directories, shared registries, or handoffs.

---

## 2. Full Result-by-Result Verification Table (All 16 Numbered Results)

*Imports key:* `(R)` = occupied radial mode exclusion (`[radial, Thm. 1.1]`); `(1.3)` = causal inverse (`[launch]/[echo]`); `SG₀` = static gap (`[launch]`); `ThA` = `[smooth, Thm. A]` at $k=2$ via Section 2.2 transfer.

| # | Result | Label & Location | PDF Page | Imports | Blind Verdict | Final Verdict | Findings | Key Independently Verified Mechanics |
|---:|---|---|---:|---|---|---|---|---|
| 1 | Lemma 1 | `lem:tools` (`lag.tex:32`) | p02 | `(1.3), (R)` for `(1.3)` only | **PASS** | **PASS** | ES-5 *(implicit $I$ in `(1.1)`)* | Exact $2P'' = 4\pi\rho_* + m_*/r^3$; $P'' \in C^{3,1/2}$, $P''>0, P'''<0$ on $[0, R_b^2]$; both $-\Omega_a, -\Omega_c \asymp 1$ proved via $F_a, F_c$ and verified to $10^{-11}$; Hardy/IBP `(1.2)` and weighted `(1.3)` exact. |
| 2 | Lemma 2 | `lem:lag` (`lag.tex:104`) | p02 | — | **PASS** | **PASS** | — | Constant measure $4\pi^2 dr\,dw\,d\ell$; `(1.5)` verified on 20-period $k=2$ ODE orbit ($|dr_\tau/dw|$ grows $9\times$, $|L_\tau| = 10.78 \pm 0.004$); $a_E, c_E$ verified to $10^{-9}$; $\Omega_E$ bounded at $a=c$; secular $t-s = \int_s^t dh$ factorization exact. |
| 3 | Lemma 3 | `lem:kerdecay` (`lag.tex:161`) | p03 | — | **PASS** | **PASS** | — | Laplace symbol $2(m\Omega)^2/((m\Omega)^2-z^2)$ exact; $V_m$ clamping and $\|V_m\|_2 \le a^{-1/4}$ verified numerically; rank-one $\min(c-a,c'-a)$ cancellation at $c\downarrow a$; $\Re z = 0$ pole separation; Cauchy $C\log(2+m)$ and $H^{1/2}$ Plancherel limit exact. |
| 4 | Theorem 4 | `th:generic` (`result.tex:32`) | p04 | `(R), (1.3), SG₀, ThA` | **PASS** *(cond.)* | **PASS** *(cond.)* | ES-1 (`result.tex:169`) | $H^{13}(\mathbb R^3)\hookrightarrow C^{11}_b$, $11-3=8$ matches `[smooth, Thm. A]`; exact $\rho_* = 4\pi a_* 2^{3/2}(8/105)(e_c-U_*)_+^{7/2}$; H-Per ($T_\ell < 0$ confirmed numerically across $E$) & H-BS transfer coherent (disclosed unrefereed); weak shear separation, static splitting $B_0$, work/$\mathcal W$ transport, zero-height edge confinement, bootstrap closure, and all exponents ($5/2, 31/25, 5/3, 50/93, 2/3$) exact. |
| 5 | Lemma 5 | `lem:linearcut` (`result.tex:183`) | p06 | `ThA` | **PASS** | **PASS** | ES-3 *(minor compressions)* | `(2.9)` sign exact; sup interpolation $(2/3)(5/2)=5/3>1$; $a_y, c_y$ verified to $10^{-9}$; both $-\Omega_a, -\Omega_c$ from Lemma 1 give $-\Omega_y \gtrsim 1$; $s=t^{3/5}$ split gives $t^{-2/5}$; radial force interpolation gives $(3/5)(2/5)+(2/5)(5/2)=31/25$. |
| 6 | Lemma 6 | `lem:halfcurrent` (`current.tex:3`) | p07 | — | **PASS** | **PASS** | ES-5 *(fattened cutoff)* | `(2.14)` twist verified to $6.7\times 10^{-12}$; comparable-radii $u=O(\sqrt{D_0})\cap O(\sqrt\eta)$, $D_0$- and $R$-cancellations exact; separated-radii $G\gtrsim 1/r$, $G'\ge -CG/((r')^2-r^2)$, $\mathrm{TV}(1/G)\lesssim r$, $|K^*|\le C/(|m|r')$, dyadic Schur exact; quadratically graded $\|T_m\|$ ($m=1..512$) and zoom-in operator $\tilde T^{(M)}$ ($M=4..128$) confirm $|m|^{1/2}\|T_m\|$ converges to finite constant ($\approx 3.8\text{--}4.0$); time-norm $d/\Lambda^2 \asymp d/c$ cancellation exact. |
| 7 | Lemma 7 | `lem:residence` (`current.tex:177`) | p10 | — | **PASS** | **PASS** | — | $\sqrt{|v|^2+r^2}\asymp \Lambda$ by Gr\"onwall; $\dot q \gtrsim \Lambda^2$, $r\gtrsim |q|/\Lambda$, bounded visits, and $C_N\log(1/\delta)/\Lambda$ exact. |
| 8 | Lemma 8 | `lem:unitforce` (`current.tex:204`) | p10 | — | **PASS** | **PASS** | — | Gauss's law exact; short-interval dispersion $|X(s)-\tilde X(s)| \ge \frac{1}{2}|t-s||v-\tilde v|$ gives $R_t R_s\min(R_t^{-3}, R_s^{-3}, |t-s|^{-3})$; Schur row/col integrals $\le 4C$; measurable rational exhaustion and Duhamel/Minkowski exact. |
| 9 | Lemma 9 | `lem:pathforce` (`result.tex:314`) | p11 | — | **PASS** | **PASS** | — | Kernel $\min(r(t),r(s))^3/(r(t)^2 r(s)^2)$, residence measure $\le Ch/\Lambda_i$, dyadic Schur sums, Duhamel extension, and $\Lambda_i^{-1}$ absorption into $\mathfrak n_I(d)$ exact. |
| 10 | Lemma 10 | `lem:dualcut` (`result.tex:518`) | p13 | Lemmas 2, 3, 6 | **PASS** | **PASS** | — | Dyadic lag partition, $l/16$ rectangles strictly inside $0<t-s<4l$ (no periodic aliasing of 8-periodic Fourier expansion), $C\delta l X$ ($L^2$) and $C\delta T X$ ($H^1$) bounds, geometric sum $\sum \sqrt{lT} \lesssim T$, endpoint stripping and frequency-$T$ split exact. |
| 11 | Lemma 11 | `lem:freeZcut` (`result.tex:661`) | p15 | Lemma 6, 9, 10 | **PASS** | **PASS** | — | $Y_b$, short-part bound, integration by parts in $K_b$ (all signs and boundary terms exact), factorization of $Z(t)$ via `(2.10)`, zero trace across $E=e_c$ via $p$, and $\sqrt\Lambda$ cancellation exact. |
| 12 | Theorem 12 | `th:tube` (`tube.tex:49`) | p18 | `(R), (1.3)` | **PASS** *(cond.)* | **PASS** *(cond.)* | ES-2, ES-5 | Gevrey packet ($a_\ell, c_\ell$ verified to $10^{-9}$; Cauchy optimization); moving-cutoff bound `(3.5)` verified numerically for both radial and velocity-dependent $W$ across $r=R_*$ at $j=0,1,2$; backward preparation, Cayley--Hamilton free-flow variations, regularity induction, linear mixing, forward 4-term estimate, zero-height edge confinement, and all exponents ($7/2, 1/16, 23/8, 15/8, 61/24, 37/24, 3/2$) exact. |
| 13 | Proposition 13 | `pr:material` (`tube.tex:101`) | p19 | — | **PASS** | **PASS** | — | Transport PDE exact; radial force gain $\|\nabla U\|_{W^{j+1,\infty}} \le C_j\|\rho\|_{W^{j,\infty}}$ via Taylor subtraction at $r=0$ exact; $C^1 \to W^{2,\infty} \to W^{3,\infty}$ bootstrap self-contained without `(3.5)` ($\varphi\in C^{1,1} \implies \nabla f = \varphi'(\mathcal E)\nabla\mathcal E$ Lipschitz); $C^1$ continuous dependence exact. |
| 14 | Corollary 14 | `cor:precision` (`tube.tex:459`) | p23 | `(R), (1.3)` | **PASS** *(1 harmless FS)* | **PASS** *(1 harmless FS)* | **FS-1** *(harmless quantifier on $A$)* | Uniform-in-$L$ backward bootstrap via concavity $\lambda_0 = a\gamma(1+L)^{\gamma-1}$, true-orbit $(\psi-\psi_{\rm fr})$ identity, $D_j(s)$ absorption, forward bounds ($23N/8, 15N/8, 61N/24, N/24$), and polynomial horizon $N=\delta^{1-m}$ ($\gamma > 1-1/m$) all exact. |
| 15 | Theorem 15 | `th:exp` (`precision.tex:7`) | p25 | `(R), (1.3)` | **PASS** *(cond.)* | **PASS** *(cond.)* | — | $\sum_{j=1}^N j^{-1} < 2\log(e+N)$ verified for $N=1..10^4$; variance $O(D_N^{-2})$; total-variation derivative bound $(D_N/\kappa)^j j!$; formal majorant $M_N(u)$ exact Taylor coefficients verified $\le 8C(D_N/c_2)^j$ (max ratio $0.125$ for $N=10,40$); geometric mean $e^{-16N}e^{-2a(1+t)^\gamma}$, $\omega_N$, $\delta D_N \le c_1$, $L/T=(A/c)\delta D_N$, and both exponential choices exact. |
| 16 | Proposition 16 | `pr:blocks` (`closure.tex:50`) | p27 | `SG₀` | **PASS** *(implication)* | **PASS** *(implication)* | ES-4 *(omitted standing class)* | $\mathcal P b \in \mathcal B$ bootstrap exact; $j=t/2$ splitting verified numerically for $\beta \in \{1.1, 1.5, 2.5\}$; frozen-well work and endpoint-jump telescoping prevent contact; Ces\`aro weak-* limit and weak stationarity exact. (`(4.1)–(4.2)` explicitly marked OPEN.) |

**Blind → Final drift:** **None** (0 verdict changes across all 16 results; 0 count changes).

---

## 3. v1-Closure & Zero-Regression Table

Cross-checked against `independent_audit_spherical_cutoff_damping_20261219/REVIEW_SPHERICAL_CUTOFF_DAMPING.md` and our full read-only `difflib` diff (`logs/phase_b_v1_v2_diff.log`):

| v1 Finding | v1 Issue Summary | v2 Surgical Change (Verified in Diff) | Closure Status | Regressions |
|---|---|---|---|---|
| **v1 FS-1** | Forward reference for $-\Omega_a \gtrsim 1$ (Lemma 1 only stated $-\Omega_c \gtrsim 1$; Lemma 5 used both before Lemma 6). | `lag.tex:32–71` now states and proves **both** $-\Omega_a, -\Omega_c \asymp 1$ via $F_a = P[a,a,c,s] + \cos^2(\phi/2)P[a,c,s,s]$ and $F_c = P[a,c,c,s] + \sin^2(\phi/2)P[a,c,s,s]$; `result.tex:218` invokes both from Lemma 1; `current.tex:35` cites Lemma 1; `verify/numerical.py` B6 adds a 10-case finite-difference + frozen-node negative-control suite. | **CLOSED** | **0** |
| **v1 ES-1** | Conditionality on unrefereed project manuscripts and unrefereed $k=2$ transfer to `[smooth, Thm. A]` (certified only at $k=3/2$). | `main.tex` (abstract & Guide), `result.tex:33–35, 121–125` (Theorem 4 & Section 2.2), `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` all explicitly distinguish the $k=3/2$ certificate in `[smooth]` from the manuscript's own unrefereed $k=2$ transfer. | **CLOSED** | **0** |
| **v1 ES-2** | $\alpha = 2/3, 3/2$ presented as "decay" exponents rather than finite-window envelopes absorbing constant floors $\delta^{5/3}, \delta^{61/24}, e^{-61N/24}$. | `main.tex` abstract & Guide table (column renamed to **Error floor**; explicit envelope note), `result.tex:52–53, 64–67` ($1+t=\delta^{-50/93}$ crossover), `tube.tex:434–437, 544–547` (explicit $37/24$ & $N/24$ margins), `STATUS.md`, `HANDOFF.md`, and `verify/exact.py` B6 all display the time-independent floors separately from finite-window envelopes. | **CLOSED** | **0** |
| **v1 ES-3** | External Chaturvedi–Luk Kepler horizon framing. | `result.tex:69–74`, `tube.tex:443–444`, `STATUS.md`, and `HANDOFF.md` explicitly limit the comparison to time scales only across different equations, data classes, and observables. | **CLOSED** | **0** |
| **v1 ES-4** | Thin, horizon-dependent prepared classes (shrinking radii, moving centers). | `main.tex` abstract & Guide, `tube.tex:6–9`, `STATUS.md`, and `HANDOFF.md` display centers, radii, and time costs together and state openness is relative to each fixed-scale mass surface (no generic open set, no infinite-time uniformity). | **CLOSED** | **0** |
| **v1 ES-5** | *(Withdrawn in v1 review after checking `[radial, Thm. 1.1]` covers gap modes.)* | N/A (unchanged, verified intact). | **N/A (withdrawn in v1)** | **0** |
| **v1 ES-6** | Notation collision of $a$ (Lemmas 2 & 3), unclear "smaller turn length" (Lemma 3), 7 unused labels, sketch-dense Lemmas 6, 10 and Theorem 15. | `lag.tex`: Lemma 2 uses $b(s)$ & $c_*, h$; Lemma 3 uses $y_\pm$ and explicit $\min(c-a, c'-a)$ in rank-one difference. `current.tex`: Lemma 6 displays $(2E)', \ell'$, Schur width $R/(|m|\sqrt\eta)$, $\sum 2^{-j/4}$, and explicit dyadic Schur sum. `result.tex`: Lemma 10 displays explicit 8-periodic Fourier multipliers on $I_i, J_j$ and overlap sum. `precision.tex`: Theorem 15 displays explicit positive majorant $M_N(u)$ and $u_0 = c_2/D_N$ bound. All **83/83** labels are now referenced (`0` unused, enforced in `verify/check.py`). | **CLOSED** | **0** |

**Diff footprint summary (`logs/phase_b_v1_v2_diff.log`):** `closure.tex` (`+0/-0`), `current.tex` (`+28/-11`), `lag.tex` (`+47/-29`), `main.tex` (`+40/-35`), `precision.tex` (`+22/-12`), `result.tex` (`+58/-28`), `tube.tex` (`+15/-7`). Every edit is surgical, faithful, and introduces zero mathematical or structural regressions.

---

## 4. Detailed Findings Register (v2 — Blind & Final Identical)

### Formal/Structural Slips (`FS`: 1 harmless)
- **FS-1 (`tube.tex:460–461` vs `532–533`, Corollary 14 `cor:precision`, harmless statement-vs-proof quantifier mismatch on $A$):**
  - *Observation:* Section 3.1 (`tube.tex:21–24`) defines $L = (A\log(1/\delta))^{1/\gamma}$ choosing $A$ sufficiently large that $\|U_{Q(t)}\|_{\mathcal F} \le C\delta^{12} e^{-a(1+t)^\gamma}$ for $t \ge L$, which only requires $3aA \ge 11$. Corollary 14's statement (`tube.tex:460–461`) writes *"Keep the hypotheses and the fixed packet of Theorem~\ref{th:tube}. Let $N \ge \log(1/\delta)$, set $L = (AN)^{1/\gamma}$..."* (without declaring $A$ sufficiently large again), while the proof (`tube.tex:532–533`) writes *"For the forward estimate $\mathbf 1_{t>L} U_Q$ now costs $Ce^{-12N}$ by increasing $A$."*
  - *Why mathematically harmless:* Even without increasing $A$, $3aA \ge 11$ yields $\|\mathbf 1_{t>L} U_Q\|_{\mathcal F} \le C\delta e^{-11N} e^{-a(1+t)^\gamma} \le C e^{-11N} e^{-a(1+t)^\gamma}$, and $11 \gg 4$ and $11 > 61/24$, so every estimate in Corollary 14 holds verbatim with $e^{-11N}$ in place of $e^{-12N}$. (Trivial 1-phrase fix: either state *"for a sufficiently large fixed $A$"* in Corollary 14 or keep $C\delta e^{-11N}$.)

*(Non-issue note on `result.tex:109`: Our programmatic ref scan found only 3 body forward references in all 2,209 lines: `result.tex:35` and `result.tex:54` inside Theorem 4's statement pointing to its own proof subsections `sec:linearcut` and `eq:splitgeneric`, and `result.tex:109` in the expository `\paragraph{Regularity.}` remark after Theorem 4 pointing to `Proposition~\ref{pr:material} below`, explicitly tagged "below" and accompanied by "The proof of that proposition is independent of both damping estimates." Verified non-circular and unused in Theorem 4's proof — classified as **0 FS**.)*

### Editorial Slips (`ES`: 5 minor)
- **ES-1 (`result.tex:169`):** *"The kernel exclusion in Lemma~\ref{lem:tools} therefore applies."* The *statement* of Lemma 1 (`lag.tex:32–54`) does not state boundary kernel exclusion; that lives in Spectral premise `(R)` (`lag.tex:22–30`) and the *proof* of Lemma 1 (`lag.tex:95–99`).
- **ES-2 (`tube.tex:310–315`):** In tangent convergence ($\bar A/\delta \to B$), comparing $\bar A/\delta$ against the finite-time truncated linear solution $B^{(L)}$ (already constructed and proved convergent to $B$ in lines 291–296) gives zero truncation tail cleanly; explicitly naming $B^{(L)}$ would make this immediate.
- **ES-3 (`result.tex:188–245`, Lemma 5):** Minor routine compressions: a priori finiteness of $M = \sup_{[0,T_0]}\|h_j\|_\infty$ (immediate from `(2.9)` and $H^2_{\rm loc} \hookrightarrow L^\infty$), why circular orbits on $\{E \le e_c\}$ stay strictly inside $r < R_*$ while $P_{\rm rad} \in C^{5,1/2}$ bounds $\Omega_{yy}$ up to $c=R_*^2$, and noting $P_{j+1}(s) \in C^1(\overline{B_{R_*}})$ at $j=2$ via the current identity.
- **ES-4 (`closure.tex:50–58`, Proposition 16):** Statement omits the standing assumptions (nonnegative, bounded, spherical classical solution of mass $\int f_*$) inherited from earlier sections.
- **ES-5 (minor local notation reuse & tiny compressions):** Local reuse in `tube.tex` of $a, c$ (turning points at line 89 vs global decay/time constants), $B$ (linear tangent potential at line 289 vs $A_f - J$ at line 342), and $L$ (arbitrary truncation time at line 303 vs preparation horizon); implicit interval $I$ in `(1.1)` (`lag.tex:40`); implicit fattened smooth cutoff on $g_i$ in `current.tex:153–160`; implicit $\delta_0 \le c$ in `result.tex:277` (satisfied by constant selection at `result.tex:803–805`).

---

## 5. Independent Blind Mathematical & Numerical Verification (Phase A)

All blind Python scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`) on an independently integrated $k=2$ ($n=7/2$) Lane–Emden polytrope ($R_* = 9.535805344244$, $M_* = 1.890557093445$, $e_c = -0.198258775761$, $U_*(0) = -1.198258775761$):

1. **TeX structural & cross-reference audit (`scripts/blind_verify_tex_structure.py`):** 2,209 expanded lines across 7 `.tex` files, 16 numbered results, **0** undefined refs, **0** unused labels, **0** missing/unused bibitems.
2. **Polytrope, divided differences, frequency & turn derivatives (`scripts/blind_verify_math_k2.py`, `scripts/blind_diag_T_m_and_Tell.py`):**
   - Velocity integral factor $= 8/105$ exact (`diff = 0.00e+00`).
   - $P'' \in [7.17\times 10^{-4}, 6.67\times 10^{-1}] > 0$ (FD err $1.62\times 10^{-11}$), $P''' \in [-0.35, -8.94\times 10^{-6}] < 0$ (FD err $7.20\times 10^{-12}$) on $[0, R_b^2]$.
   - $-\Omega_a, -\Omega_c \in [1.18\times 10^{-4}, 1.51\times 10^{-1}] > 0$ on the closed triangle; $a_E, c_E, a_\ell, c_\ell, a_y, c_y$ match root-finding finite differences to $\le 5.2\times 10^{-9}$.
   - H-Per period check: $T_\ell|_E < 0$ strictly across all tested energies $E \in U_*(0) + [0.10, 0.98](e_c - U_*(0))$.
3. **Lemma 6 trace operator norm `(2.15)` (`scripts/blind_verify_math_k2.py`, `scripts/blind_diag_T_m_and_Tell.py`, `scripts/blind_verify_Tm_scaling_and_rest.py`):**
   - Twist identity `(2.14)` (`-\partial_a u^2 = N/r^2`) verified to $6.66\times 10^{-12}$.
   - Direct SVD of discretized $T_m$ initially showed pre-asymptotic growth of $\sqrt{m}\|T_m\|$ on a uniform grid, with top singular vectors localizing near $a = O(m^{-2}), r = O(m^{-1})$. Asymptotic zoom-in analysis $\theta(a,r) \approx (\Omega/v_0)\sqrt{r^2 - a}$ yielded the scale-invariant operator $(\tilde T^{(M)}\tilde g)(\alpha) = \int_{\sqrt\alpha}^M e^{i\kappa\sqrt{\rho^2-\alpha}}\tilde g(\rho)\,d\rho/\rho$.
   - On a quadratically graded grid resolving $a \sim m^{-2}$ up to $m = 512$, $\sqrt{m}\|T_m\|$ took values `0.929, 1.287, 1.722, 2.195, 2.636, 2.995, 3.269, 3.482, 3.639, 3.781` with geometrically shrinking doubling increments (`+0.473 -> +0.441 -> +0.358 -> +0.275 -> +0.213 -> +0.157 -> +0.142`); the zoom-in operator $\|\tilde T^{(M)}\|$ for $M = 4..128$ likewise converged monotonically (`1.452 -> 1.984 -> 2.505 -> 2.866 -> 3.124 -> 3.296`, increments shrinking by $\approx 0.70\times$ per doubling), confirming `(2.15)` independently of the package diagnostics.
4. **Moving-cutoff slab `(3.5)`, 20-period ODE check of `(1.5)`, Lemma 3 $V_m$, Theorem 15 $M_N(u)$, and exact exponents (`scripts/blind_verify_Tm_scaling_and_rest.py`, `scripts/blind_verify_extra.py`):**
   - `(1.5)` verified on a 20-period $k=2$ radial ODE trajectory ($T=18.258, \chi=-3.259$): $|dr_\tau/dw|$ grew from $39.47$ to $353.48$, while $|L_\tau| = |dr_\tau/dw - \tau w_0\chi w_\tau|$ stayed bounded at $10.777 \to 10.781$.
   - Moving-cutoff bound `(3.5)` verified across $r = R_*$ for both radial and velocity-dependent perturbations $W(r,v)$: $\|\rho_{\varphi(W)} - \rho_*\|_{W^{j,\infty}}/\varepsilon$ remained uniformly bounded as $\varepsilon \to 0$ for all $j = 0, 1, 2$.
   - Lemma 3: $\|V_m\|_2 = 0.811 \le a^{-1/4} = 1.414$; H\"older ratios $\le 0.095$ for $h = 10^{-1}..10^{-3}$.
   - Theorem 15: $\sum_{j=1}^N j^{-1} < 2\log(e+N)$ verified for $N=1..10^4$; exact truncated Taylor coefficients of $M_N(u)$ verified $\le 8C(D_N/c_2)^j$ (`max_ratio = 0.125` for $N=10, 40$).
   - Every rational exponent in Theorems 4, 12, Corollary 14, Theorem 15, and Proposition 16 verified in exact `fractions.Fraction` arithmetic.

---

## 6. Phase B — Isolated Replay, Package Integrity & Overclaiming Audit

All replay runs executed inside a clean mirrored copy at `replay/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_spherical_cutoff_damping_v2/` (with all 13 `verify/INPUTS.sha256` files mirrored at their exact relative offsets):

| Check | Result |
|---|---|
| `sh verify/reproduce.sh --with-inputs` — Run 1 (`Python 3.10.14`, `pdfTeX 1.40.29 / TeX Live 2026`, `Poppler 26.02.0`) | **PASS** (exit 0, `PASS serial offline replay`) |
| `sh verify/reproduce.sh --with-inputs` — Run 2 (`Python 3.15.0`, reference toolchain) | **PASS** (exit 0, identical output) |
| Closed manifest `PACKAGE.sha256` & `milestone.json` | **20/20** payload files + manifest; **19/19** milestone evidence digests; `unfiled: true`, `review.status: "pending"` |
| `verify/INPUTS.sha256` & verbatim CONTRACT line 3 | **13/13** inputs match (in replay & in-place); CONTRACT line 3 verbatim in `STATUS.md` |
| `verify/exact.py` vs `verify/exact.log` | **2,613** comparisons, **424** rejected negative controls (byte-identical log) |
| `verify/numerical.py` vs `verify/numerical.log` | **97** comparisons, **79** rejected negative controls (byte-identical log); **503** total rejected controls |
| Fresh TeX builds (two 3-pass builds inside replay) | Auxiliary files stable; **0** final TeX warnings, missing characters, or bad boxes; **28** pages; **83/83** labels referenced; **60** consecutive equations; **7** citations; **16** numbered statements |
| PDF byte-identity (`cmp`) | **BYTE-IDENTICAL** (`cmp` exit 0): first build = second build = shipped target `paper/main.pdf` = standalone independent 3-pass rebuild (`e303ccf2e3517a85525f95a746b07ecf22655f996bbe228a444509d797ff5c45`) |
| Overclaiming / Rung 7 scan (`logs/phase_b_setup_and_overclaim.log`) | `breakthrough`: **0** hits; `beats`: **0** hits; `unconditional`: **0** hits; `rung 7`: 4 hits (all *"remain OPEN"*); `global`: 12 hits (disclaimers, Prop 16 conditional title, Pfaffelmoser citation); `optimal`: 5 hits (*"no optimality"*, `[smooth]` title). **ZERO Rung 7 overclaiming.** |

---

## 7. UTC Timeline

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T06:08:37Z` | Audit directories created; `START_SHA256.txt` and `START_STAT.txt` pinned for all 21 target files |
| `2026-12-20T06:08:37Z` – `06:13:19Z` | Phase A blind reading of all 7 `paper/*.tex` files (2,209 expanded lines); 3 parallel strictly blind `research` subagents dispatched |
| `2026-12-20T06:13:19Z` – `06:13:49Z` | Blind Python verification scripts `blind_verify_tex_structure.py` and `blind_verify_math_k2.py` executed |
| `2026-12-20T06:14:57Z` – `06:19:05Z` | Blind deep diagnostics `blind_diag_T_m_and_Tell.py` ($T_\ell < 0$ confirmed, singular-vector analysis) and `blind_verify_Tm_scaling_and_rest.py` (quadratically graded $T_m$, zoom-in $\tilde T^{(M)}$, `eq:slab`, exponents, Prop 16) executed |
| `2026-12-20T06:25:16Z` – `06:31:54Z` | All 3 blind `research` subagent audit reports received and adjudicated directly against TeX |
| `2026-12-20T06:33:xxZ` | Extra blind numerical check `blind_verify_extra.py` (20-period `eq:phaseD`, velocity-dependent `eq:slab`, Lemma 3 $V_m$, Theorem 15 $M_N(u)$) passed |
| `2026-12-20T06:34:35Z` | **PHASE A BLIND FREEZE:** `blind/BLIND_VERDICTS.md` written and 11 blind files hashed into `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T06:34:35Z` | **PHASE B UNBLIND START:** Package metadata, `verify/*`, and v1 audit report opened and cross-checked |
| `2026-12-20T06:35:38Z` | Mirrored replay tree built (`phase_b_setup_and_verify.py`), 21/21 package + 13/13 input hashes verified, overclaiming scan completed |
| `2026-12-20T06:35:39Z` – `06:35:48Z` | Isolated `sh verify/reproduce.sh --with-inputs` (Python 3.10.14): **PASS** |
| `2026-12-20T06:35:48Z` – `06:35:57Z` | Isolated `sh verify/reproduce.sh --with-inputs` (Python 3.15.0): **PASS** |
| `2026-12-20T06:35:57Z` – `06:36:00Z` | Standalone independent 3-pass `pdflatex` rebuild and `cmp` against target `paper/main.pdf`: **BYTE-IDENTICAL (exit 0)** |
| `2026-12-20T06:36:xxZ` | Read-only v1 vs v2 TeX diff (`phase_b_v1_v2_diff.py`) audited in full: 6/6 active v1 findings closed, 0 regressions |
| `2026-12-20T06:36:43Z` | `END_SHA256.txt` and `END_STAT.txt` pinned; 100% START = END invariance, blind freeze integrity, and 13/13 in-place inputs confirmed |

---

## 8. Hash & Stat Invariance Proof (START = END, All 21 Target Files)

- **`START_SHA256.txt` SHA-256 = `END_SHA256.txt` SHA-256:** `7e492bb917ffe994a07c51c5171f5831b66b4361af3591effa0a6730017d4597` (`cmp` exit code `0`)
- **`START_STAT.txt` SHA-256 = `END_STAT.txt` SHA-256:** `5158edd0c3de96e350aad69427615d522cac1972c2307f73eeb60ccc8c2a7dca` (`cmp` exit code `0`)
- **Blind freeze re-check (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`):** `11/11 OK` (exit `0`)
- **In-place sibling inputs re-check (`shasum -a 256 -c verify/INPUTS.sha256`):** `13/13 OK` (exit `0`)
- **Audit `tmp/` file count:** `0`

| File | Mode | Size (B) | `mtime` (epoch) | SHA-256 (START = END) | Identical |
|---|---:|---:|---:|---|---|
| `./HANDOFF.md` | 644 | 7797 | 1797743394 | `de5334f918e72dcd217b6c3dcb54ae24798ac0669f44e87d86670e9aaf51e7a9` | **YES** |
| `./PACKAGE.sha256` | 644 | 1652 | 1797743493 | `ab5396fc972896b9226721a23895d78467ca7d0e0d2ac4a34b66f1558c69f016` | **YES** |
| `./STATUS.md` | 644 | 7789 | 1797743359 | `6c6c16206534f92ec6f21ac6e75b9ada69fb7eb978c68dc9c385fcbdd3882840` | **YES** |
| `./milestone.json` | 644 | 9296 | 1797743493 | `aba1e6af8a921e2a8730bcbbe106e2242c8e210e25ec64de8bacb956fd0e0be4` | **YES** |
| `./paper/closure.tex` | 644 | 4732 | 1797742989 | `cf7da0c3abf432b6f5ecb3ea98bbc410430b26b5579e490870227f9529d5941e` | **YES** |
| `./paper/current.tex` | 644 | 11266 | 1797743128 | `30b0f8f0246a5c032efa23d16fff0b94d7cb975843a26fcfcba7b86d1a1bb83c` | **YES** |
| `./paper/lag.tex` | 644 | 10678 | 1797743257 | `a2f2688e83c23a28924e8373351e08f6d718d8e7fd232b803ca1b175b799c084` | **YES** |
| `./paper/main.pdf` | 644 | 552609 | 1797743303 | `e303ccf2e3517a85525f95a746b07ecf22655f996bbe228a444509d797ff5c45` | **YES** |
| `./paper/main.tex` | 644 | 6765 | 1797743257 | `271a2e9199a05378877c615cbb86062bfabb9a3f1c787dae11e8b66aba379c1d` | **YES** |
| `./paper/precision.tex` | 644 | 5490 | 1797743257 | `7d7589442117844f133a6d5a25bcf6d1b98774918e3f088bb79e33080a3db765` | **YES** |
| `./paper/result.tex` | 644 | 38374 | 1797743257 | `6e5ad856678ca7e396aa34cbb9e76e36215eec089dc8c5618342ecc59aba4914` | **YES** |
| `./paper/tube.tex` | 644 | 28564 | 1797743180 | `40877e2847ab0ed69d715472988886e2507b1e4e33f2c0a9b1b43ddd953dc801` | **YES** |
| `./verify/AUDIT.md` | 644 | 8802 | 1797743493 | `aad90c61e14231d73a4a6dc16d907f31bead0b7969bf10714a2513423c7a0765` | **YES** |
| `./verify/INPUTS.sha256` | 644 | 1519 | 1797743218 | `57901e027a1efb55d878c451ef4f95409dce4fa8dcd3c9e80a69ac92138f0785` | **YES** |
| `./verify/build.log` | 644 | 640 | 1797743303 | `ec84c2e7c4b445eee92a313e567517a0d356e557c86ad08050ba97f72cec7ca6` | **YES** |
| `./verify/check.py` | 644 | 8888 | 1797743218 | `848a4e5f391ca402d9719dad57d03f059acb31959d27d8d766ab37d5750f52e3` | **YES** |
| `./verify/exact.log` | 644 | 647 | 1797743281 | `2f1cdc8f118113373f1a6c366ed3c3d2f4fcc2e5b9a749c50b802576bfbe1f3e` | **YES** |
| `./verify/exact.py` | 644 | 5230 | 1797743281 | `6c217e52b231e20856d8c22aeb6efbe525e66d8d69195204283994a6ffe710a7` | **YES** |
| `./verify/numerical.log` | 644 | 618 | 1797743281 | `d8eededc43e5be2bd4e5a3d4df218e29804bc17c3504475972ea4c8a4004a7d7` | **YES** |
| `./verify/numerical.py` | 644 | 6741 | 1797743281 | `bab19ace0b88c1d05ce78e0595ec5dcbde42788bb5b7afcfd5377b0eb02058ab` | **YES** |
| `./verify/reproduce.sh` | 644 | 2206 | 1797743493 | `a8210c344ea835b2e22c30b1d37314de8849f739d56f03ded646ca822f9e3a68` | **YES** |

---

## 9. Audit Artifact Index

- Report: `REVIEW_SPHERICAL_CUTOFF_V2.md`
- Blind verdicts (frozen pre-unblinding): `blind/BLIND_VERDICTS.md`
- Hashes: `hashes/{START_SHA256.txt,START_STAT.txt,BLIND_FREEZE_SHA256.txt,END_SHA256.txt,END_STAT.txt}`
- Blind scripts & logs: `scripts/blind_*.py` (5), `logs/blind_*.log` (5)
- Phase B scripts & logs: `scripts/phase_b_*.py` (2), `logs/{phase_b_setup_and_overclaim.log,phase_b_replay.log,indep_pdf_cmp.log,phase_b_v1_v2_diff.log,start_end_verify.log,timeline_utc.log}`
- Isolated replay & standalone PDF build: `replay/`

**Bottom line:** Stream B v2 cleanly closes 100% of v1's active findings with zero regressions, passes all 16/16 mathematical results under hostile blind verification by a 3rd independent model family (`0 F / 0 SG / 0 LRG / 1 harmless FS / 5 ES`), reproduces byte-identically on both Python 3.10.14 and Python 3.15.0 with 503 rejected diagnostic controls and 0 TeX warnings, and makes zero Rung 7 overclaims.

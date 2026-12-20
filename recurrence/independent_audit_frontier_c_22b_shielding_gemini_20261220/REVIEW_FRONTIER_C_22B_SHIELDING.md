# Independent Blind Hostile Cross-Model Audit: Frontier C 22B (Stream B)

- **Target Package:** `recurrence/frontier_c_multiscale_dynamic_shielding/` (Frontier C `22B` Stream B — *The cost of shielding a stellar resonance: Multiscale preparation, nonlinear work and folded transport*, authored by Codex, 20 December 2026)
- **Independent Auditor:** 3rd independent model family (Gemini Neon, XHigh reasoning), with 3 parallel read-only blind subagents and fresh single-threaded blind Python symbolic/numerical verification (`scripts/blind_verify_22b.py`)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_22b_shielding_gemini_20261220/`
- **Protocol:** Two-phase strict blind-then-unblinded hostile audit; ZERO git commands; ZERO `/tmp` writes (`TMPDIR` confined to audit dir); target and all sibling directories strictly read-only throughout.

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs Final)

**FINAL VERDICT: PASS (CONDITIONALLY SOUND, REPRODUCIBLE, ZERO FATAL OR SERIOUS GAPS, ZERO RUNG 7 OVERCLAIMING).**

Every single one of the **13 numbered results** (Theorems 1, 6, 7, 11, 13; Corollaries 2, 5, 8, 10; Lemmas 3, 4, 9, 12) survives ruthless line-by-line hostile mathematical verification and 38/38 independent blind symbolic/numerical checks. All constants, signs, Jacobians, Hölder/Hardy/Abel/Sobolev exponents, point-mode Manley–Rowe cancellations, folded-cylinder work identities, and bootstrap quantifier hierarchies check out cleanly. All 10 identified Local Rigor Gaps (LRG) are minor, self-contained proof compressions fixable in 1–3 sentences without altering any theorem statement or proof architecture.

The package also passes **100% of Phase B integrity and reproducibility checks**: `sh verify/reproduce.sh --with-inputs` exits `0` in an isolated copy; all 74 closed files, 53 pinned input snapshots (matching live read-only sibling files 53/53 byte-for-byte), and 20 receipt hashes verify cleanly; both diagnostic suites pass with full failing controls (`34/34` exact, `27/27` numerical); independent 3-pass `pdflatex` produces a **byte-identical 38-page PDF** (`cmp -s` exit `0`, SHA-256 `0a2b0d8a65d4113ade2af74158d3b45425af58a202ddc5655fd9c7aff5fa90cc`) with **0 final TeX warnings, 0 bad boxes, 89 unique labels, 0 `??`**, and **zero Rung 7 overclaiming**.

| Severity Category | Phase A Blind Count (`paper/*.tex`) | Phase B Final Count (`paper/*.tex`) | Phase B Final Count (Full Package incl. docs) | Delta (Blind $\to$ Final) |
|---|---:|---:|---:|---|
| **F** (Fatal Error) | **0** | **0** | **0** | `0` |
| **SG** (Serious Gap) | **0** | **0** | **0** | `0` |
| **LRG** (Local Rigor Gap) | **10** | **10** | **10** | `0` (`STATUS.md` L23 echoes LRG-9) |
| **FS** (Fine / Formal / Notation Slip) | **8** | **8** | **8** | `0` |
| **ES** (Expository / Stylistic) | **7** | **7** | **8** | `+1` (`verify/AUDIT.md` L18 missing comma) |

---

## 2. Full Result-by-Result Audit Table (All 13 Numbered Results)

| # | Result | TeX File & Label | PDF Page | Blind Verdict | Final Verdict | Key Audited Mechanics & Remaining Minor Findings |
|---:|---|---|---:|---|---|---|
| 1 | **Theorem 1** (Nonlinear floor & sharp relative budget) | `paper/budget.tex` (`thm:sharp`), proved in `transport.tex` + `limit.tex` + `envelopes.tex` | p. 3 | PASS (LRG-1, LRG-2) | **PASS** | Exact Jacobian $\dd\mu = 2\pi^2(2\pi/\Om)uQ(a)Q(b)\dd a\dd b$, sharp constant $2\lambda\|\tau y_*\|_Y^2/N$, $\delta_{\rm in}$ transfer via $\eps^{k-1}\log H\to 0$, Hardy endpoint bound \eqref{eq:Hardy}, mollified-weight $\zeta_H$ weak limit avoiding any derivative of $p$. |
| 2 | **Corollary 2** (Passage bound) | `paper/budget.tex` (`cor:pass`) | p. 3 | PASS (FS-1) | **PASS** | Exact sharp horizon $(1+o(1))\frac{NQ}{2\lambda D_*}\eps^{-b_0}g_0^2$ and $\eps H\to 0$ for $0<b_0<1$. FS-1: smallness of $\delta,\eps$ implicitly inherited from Theorem 1. |
| 3 | **Lemma 3** (Concentration and the mode) | `paper/transport.tex` (`lem:energy`) | p. 5 | PASS (LRG-1, FS-3) | **PASS** | Exact Bessel factor-of-2 cancellation with $1/2$ in $\cF_t$; $J_F\gtrsim q|Z|^2$ and polar dual bound valid incl. vacuum. LRG-1: $(K_t-K)Z$ pairing should cite divergence identity (L131–134) or 3D $H^1_x\hookrightarrow L^6_x$ rather than 6D $H^1\hookrightarrow L^3$. |
| 4 | **Lemma 4** (Two tests) | `paper/limit.tex` (`lem:two`) | p. 7 | PASS (LRG-2, FS-4, ES-2) | **PASS** | All signs ($m_H-\ii$), exact $a_{j_v},b_{j_v}$ slicing, transported height integral eliminating $F_{EE}$, $O(L_1 R^2)$ material error, and freezing error verified. LRG-2: retain uniform $CH$ cap on $u\le H^{-1/8}$ for $\mu_H'(u)$ outside $|y|\le H^{-1/8}$. |
| 5 | **Corollary 5** (Rigidity of asymptotically optimal slopes) | `paper/limit.tex` (`cor:rigid`) | p. 12 | PASS | **PASS** | Sharp equality condition $\int|y_*|^2\int_{H^{-1}<|y|<h_c}|p/\sigma+\chi_H\operatorname{sgn}y|\frac{\dd y}{2|y|\log H}\dd Y\to 0$ verified analytically and numerically (matches $1-|m_H|/g$ to $O(1/\log H)$). |
| 6 | **Theorem 6** (Loss for a scalar envelope & bare non-Dini derivatives) | `paper/envelopes.tex` (`thm:envelope`) | p. 13 | PASS (LRG-3, FS-5, ES-3) | **PASS** | Mass rescaling $y/\kappa$, contour bound $g_z+O(\sigma)$, central-contour $\|W_z-W^g\|_X=o(1/g)$, and bare non-Dini asymptotics $L_H^{1-p_0}/(1-p_0)$, $\log L_H$, and $\log(1/b_1)$ verified. LRG-3: L156–164 trajectory limit follows L140–152 rather than being an "Alternatively" to it. |
| 7 | **Theorem 7** (Loss & absolute excursions, Parts 1–3) | `paper/bounce.tex` (`b:main`) | p. 16 | PASS (LRG-4, ES-5) | **PASS** | All 18 Part 3 inequalities ($\gamma<3/11$, $\max(2/3,8\gamma/3)<\beta<1-\gamma$), Part 2 ($\gamma=1/5$, $c\eps^{-6/5}\Gamma^{3/5}$), Part 1 ($o(\sqrt{g(H)})$), $B(v,a)\lesssim e^{5/7}$, $C_0^{5/7}$ bootstrap, and Manley–Rowe cancellation $s\widetilde\omega+(b_i-1)\tau_i-(b_j-1)\tau_j=s(\widetilde\omega-\omega)$ verified analytically & numerically. LRG-4: apply Cauchy–Schwarz in $k$ before factoring orbit average of $r_x^{-7/10}$. |
| 8 | **Corollary 8** (Approaching the trapping time) | `paper/bounce.tex` (`b:passage`) | p. 17 | PASS (ES-4) | **PASS** | Exact $\tau_{\rm sh}\sim S/\eps$, $\tau_{\rm pure}\sim\frac{D_* S}{G(0)g_1^2\eps}$, $S=c\sqrt{g_1}$ diagonalization, and sharp trapping-scale order $\Delta_{v\sqrt{g_1}/\eps}\asymp_v \eps^3/g_1^{3/2}$ verified. |
| 9 | **Lemma 9** (Integrability of the principal drive) | `paper/bounce.tex` (`b:lp`) | p. 18 | PASS (FS-6) | **PASS** | Direct Abel $T:X\to C^{1/4}([0,Z_*])$ verified in all regimes; $m\lesssim g^{(1-\xi_0)/3}$ and $L^p(Y)$ convergence ($2\le p<4$) verified analytically & numerically. FS-6: forward reference to lift in Lemma 12 (non-circular). |
| 10 | **Corollary 10** (Fitted force on longer intervals) | `paper/bounce.tex` (`cor:fit`) | p. 28 | PASS | **PASS** | Exact gap $4\sqrt{4\pi}\eps\|h\|_X + o(\eps)$ verified analytically and in 3D translation-minimization numerics; even/odd parity orthogonality $(D^2 U_F)a \perp \nabla h$ exact. |
| 11 | **Theorem 11** (Coupled cylinders on shielded trapping scale) | `paper/cylinder.tex` (`th:cyl`) | p. 29 | PASS (LRG-5, LRG-6, LRG-8, FS-7, ES-6) | **PASS** | Exact scaling $v=s/\sqrt g$, $\mathcal W_g=g^{3/2}\mathcal H_g(\sqrt g v)=\omega E/(4\pi^2)$, work identity \eqref{eq:drivework} verified to $5\times 10^{-14}$ in $\eta$-space, multiplier $B_n$ signs exact, convergence $\mathcal W_g\to\mathcal W_\infty$, and $1/\sqrt{12}$ long-window lower mean verified. |
| 12 | **Lemma 12** ($g r_g\to y_*$ in $L^{5/2}$) | `paper/cylinder.tex` (`lem:drivep`) | p. 30 | PASS (LRG-7, FS-6, FS-8) | **PASS** | Reverse Abel Hölder bound, $L^2$ modulus $O(\sqrt{h\log(2/h)})$, forward Abel $H^{3/2}$ multiplier, and $g^{1/4-2\beta/3}=o(1)$ ($\beta>3/8$) verified. LRG-7: omitted mixed term $2(\sqrt z)'\eta_d'(\phi_d*\tilde y_*)=O(d^{-1})\ll d^{\beta-2}$. |
| 13 | **Theorem 13** (Many-scale lower bound through growing bounce windows) | `paper/windows.tex` (`th:windows`) | p. 33 | PASS (LRG-9, LRG-10, FS-3, FS-8, ES-7) | **PASS** | Exact DC bound \eqref{eq:dc} ($H^{1/2-\alpha}$), improved projection \eqref{eq:finished}, dual-width test \eqref{eq:dualwidth} yielding $\eps H\lesssim\sqrt g$ ($\tau=1$, sharp on $o(\sqrt g)$) and $\eps H\lesssim g^{1/8}$ ($\tau=u$, sharp on $O(g^{1/8})$) all verified. |

---

## 3. Complete Classified Finding Catalog

### Fatal Errors (F): 0
None.

### Serious Gaps (SG): 0
None.

### Local Rigor Gaps (LRG): 10 (all locally repairable in 1–3 sentences)

1. **[LRG-1] `paper/transport.tex` L143–144 (Lemma 3):** Pairing $(K_t - K)Z$ with $Z/A_0$ cites \eqref{eq:Krough} (phase $H^1\hookrightarrow L^3$ in 6D), whereas $Z/A_0$ is only controlled in $L^{5/4}$ (not $L^{3/2}$); for coercivity ($A_0=\mathfrak m$ arbitrarily small relative to $\eps$), interpolating $|Z|\lesssim 1$ yields $\eps A_0^{-1/6}$ which need not vanish. *Fix:* Invoke the divergence identity already proved at L131–134 directly ($\br{Z,(K_t-K)Z}=O(\eps\mathfrak m^2)=o(A_0^2)$), or note 3D Sobolev $H^1_x\hookrightarrow L^6_x$ bounds $\|(K_t-K)Z\|_{L^6}\lesssim\eps\mathfrak m$ pairing directly with $L^{5/4}$.
2. **[LRG-2] `paper/limit.tex` L204–206 (Lemma 4):** Outside $|y|\le H^{-1/8}$, the stated bound $O(H^{1/8}u^{-1/2})$ for the explicit $\mu_H'(u)$ derivative times numerator fails to lie in $L^2(q^{-1})$ near $u=0$ ($u^{-1}\cdot u^{-1}=u^{-2}$). *Fix:* State explicitly that on $u\le H^{-1/8}$ one retains the uniform bound $CH$ and uses the small-set estimate from \eqref{eq:sliceq}, using $O(H^{1/8}u^{-1/2})=O(H^{3/16})$ only on $u>H^{-1/8}$.
3. **[LRG-3] `paper/envelopes.tex` L152–164 (Theorem 6):** Framing L152–164 as *"Alternatively, for the finite-time conclusion alone..."* is mildly misstructured: L140–152 prove only equilibrium convergence ($C^4$ potential, $C^1$ law), so the trajectory-convergence Gronwall and buffered-stop argument in L156–164 is still required *after* L140–152 (and $C^3$ potential convergence alone does not yield $C^1$ convergence of $F_\eta$ near circular orbits where $\Om_E$ uses $U^{(4)}$). *Fix:* Present L156–164 as the trajectory-limit continuation of L140–152.
4. **[LRG-4] `paper/bounce.tex` L915–921 (Theorem 7, `b:weak`):** Parseval on the differentiated normalized flow does not alone factor out the orbit average of $r_x^{-7/10}$, because $r_x(\theta)$ varies along the orbit and $r_x^{-7/10}$ is unbounded along radial orbits ($J=0$). *Fix:* Apply Cauchy–Schwarz in the orbital index $k$ first (using $\sum_k |k\Om-\bar z|^{-2}\lesssim r^2$) and then Parseval to get a $\theta$-independent pointwise bound, after which integrating against $r_x^{-7/10}\dd\theta$ validly factors out $O(b^{-7/20})$.
5. **[LRG-5] `paper/cylinder.tex` L341–351 (Theorem 11):** The set $\{\partial_\psi^{\le 2}\partial_y^{\le 1}\}$ does not close under commutation with $y\partial_\psi - \nu U_{\infty,\psi}\partial_y$ (generating $\partial_\psi^3, \partial_y^2, \partial_y^3$). Closing all derivatives through order 3 requires Plancherel bounds on $u_\infty^{\rm lin}$ through order 4 (not just one extra $\partial_y$); conversely, since L354 only needs one angle derivative, closing through order 2 with Plancherel through order 3 already suffices.
6. **[LRG-6] `paper/cylinder.tex` L56–57, L161–163, L360–363 (Theorem 11):** The incoming-trace convergence proved ($\int_0^{V_0}\mathfrak T_F^2\dd v\to 0$) uses the $g$-dependent weight $b=(1+g|r_g|)^{-1/2}$ on the principal ray. *Fix:* Clarify that $b$ depends on $g$ (and optionally record the immediate $g$-independent corollary $M_{2k,g}\to M_{2k,\infty}$ in $L^2([0,V_0]; L^{5/3}(\dd\sigma_\lambda))$ via Hölder and Lemma 12).
7. **[LRG-7] `paper/cylinder.tex` L145–150 (Lemma 12):** Leibniz enumeration for $\|\sqrt z\,y_d\|_{H^2}$ omits the mixed second-derivative term $2(\sqrt z)'\eta_d'(\phi_d*\tilde y_*)$, whose $L^2$ norm on $[d,2d]$ is $O(d^{-1})\ll d^{\beta-2}$ ($\beta<1/2$).
8. **[LRG-8] `paper/cylinder.tex` L297–299 (Theorem 11):** Excluding the stop $E=1$ on $[a,a+2l]$ requires $d$ small as well as $l$ small (present in the quantifier order at the end of the paragraph, omitted at L298).
9. **[LRG-9] `paper/windows.tex` L34–38 (post-Theorem 13 remark; echoed in `STATUS.md` L23):** Applying Theorem 13 at $H=v\sqrt{g_{\rm cap}}/\eps$ with $g_{\rm cap}=1+\sigma\log(1/\eps)$ requires $\sigma$ bounded so that Theorem 13's hypothesis $g\le C\log H$ holds.
10. **[LRG-10] `paper/windows.tex` L360–372 (Theorem 13, Sec. 7.3):** Implicitly extends \eqref{eq:dualwidth} to $n$ multiplied by a fixed smooth endpoint cutoff of width $d_0$ (valid at cost $O_{\kappa_0,d_0}(H^{-\alpha})$) and leaves implicit the required sequential limit order ($H\to\infty$, then $d_0\to 0$, then $\kappa_0\to 0$) in the phase case.

### Fine / Formal / Notation Slips (FS): 8

1. **[FS-1] `paper/budget.tex` L146–150 (Corollary 2):** First assertion implicitly inherits smallness of $\delta,\eps$ from Theorem 1.
2. **[FS-2] `paper/transport.tex` L228:** Misaimed citation: $wD(h_t-DS_t)=\ii\om e^{-\ii\om t}we+\cs$ is bounded by continuity/boundedness of $we$ (Sec. 2.1), not \eqref{eq:q}.
3. **[FS-3] `paper/transport.tex` L250 & `paper/windows.tex` L59:** Preliminary stop on $\mathfrak m=\mathfrak m_0$ (small fixed) before invoking Lemma 3 coercivity is left implicit.
4. **[FS-4] `paper/limit.tex` L84:** $\chi_s(y)$ should be specified as *even* to justify zero real integral by symmetry at L275.
5. **[FS-5] `paper/envelopes.tex` L148:** Inverted phrasing (*"the term with $\psi'$ integrated against a measure of bounded variation"* — $\psi'(y)\dd y$ is itself the BV measure integrated against the $1/2$-Hölder velocity slice).
6. **[FS-6] `paper/bounce.tex` L360–362 vs `paper/cylinder.tex` L103–159:** Structural forward-reference from Lemma 9 (`b:lp`, $L^p$ for $2\le p<4$) to the smooth lift inside Lemma 12 (`lem:drivep`, $L^{5/2}$), with Lemma 12 re-proving a weaker statement without citing Lemma 9 (non-circular, logically sound).
7. **[FS-7] `paper/cylinder.tex` L64, L94, L244:** *"temporal cutoff"* / *"temporal truncation"* used for a row-index cutoff $p\le P_0$ (temporal-harmonic truncation), easily misread as a time cutoff.
8. **[FS-8] Intra-section / table notation collisions:** Scope table (`main.tex` L91–93) displays $g_1,\Gamma$ undefined in the table lead-in; `bounce.tex` L846 reuses $\Delta$ for window error rate vs main observable $\Delta(t),\Delta_H$; `cylinder.tex` reuses $x$ (L62 slow time vs slice frequency), $g$ (L143 `$Ag$` vs penalty strength), and $r,r'$ (L185 radii vs drive $r=gr_g$); `windows.tex` L102 reuses $r$ as a small-$u$ cutoff next to trace residual $r(u)$.

### Expository / Stylistic (ES): 7 (Paper) + 1 (Unblinded Doc) = 8

1. **[ES-1] `paper/budget.tex` L45:** $\dd\mu/\dd\Om|_\lambda$ omits absolute value $|\dd\mu/\dd\Om|_\lambda$ ($\Om_b<0$).
2. **[ES-2] `paper/limit.tex` L115–116:** Clarify smoothing-vs-cutoff order in defining $r_s$.
3. **[ES-3] `paper/envelopes.tex` L54:** Specify lower cutoff $\chi_0(v/\eta)$ is nondecreasing for literal $\mathrm{TV}(\psi)\le 4$.
4. **[ES-4] `paper/bounce.tex` L157:** Stale signpost *"For the last claim"* in Corollary 8 proof (proves second claim; last claim \eqref{b:trap} follows at L159–162).
5. **[ES-5] `paper/bounce.tex` L33, L101, L362, L509, L763, L944:** Minor clarity polish (explicit $\sigma\le\sigma_*$ in Theorem 7; $g(H)\sim(2/\pi)G_1$ for $h_*=\exp(-\sqrt L)$; $L^\infty$ vs $L^2$ wording off-strip; $o_{C_0}(A^2)$ in \eqref{b:avg}; subpower log absorption without $c_1$).
6. **[ES-6] `paper/cylinder.tex` L241, L255–256:** Clarify LHS sign convention for boundary term in $\widetilde E'$ and explicitly cite the second inequality of \eqref{eq:trace22} when deriving $L\le Cv(1+L^{2/3})$.
7. **[ES-7] `paper/windows.tex` L3:** Refers to *"the general launch class of Section~\ref{sec:rough}"* (`transport.tex`) rather than Section 1 (`budget.tex`, unlabeled).
8. **[ES-8 — Phase B unblinded doc only] `verify/AUDIT.md` L18:** Missing comma in *"cubic stopping powers folded rescaling"*.

---

## 4. Blind-vs-Unblinded Diff

Comparing our frozen Phase A verdict ([BLIND_VERDICTS.md](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_22b_shielding_gemini_20261220/blind/BLIND_VERDICTS.md), SHA-256 `da78bf5013bb7b0af6267ac91b50f60adb49efe4b9b4e99213c4157d1b4c0556`, frozen at `2026-12-20T16:44:05Z`) against Phase B (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `diagnostics/*`, `verify/*`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, and rendered `paper/main.pdf`):

1. **Zero mathematical revisions:** Every single blind verdict on all 13 numbered results and all `0 F / 0 SG / 10 LRG / 8 FS / 7 ES` paper findings remained **100% invariant** after unblinding.
2. **Author awareness vs blind discoveries:**
   - `HANDOFF.md` explicitly acknowledges the non-circular forward reference from Lemma 9 to Lemma 12's Abel lift (our FS-6), and `verify/AUDIT.md` accurately distinguishes $g_1, \Gamma, g_R$, the $C_0^{5/7}$ bootstrap, and the $g^{3/4}$ circular factor.
   - None of the 10 local proof-compression LRGs (LRG-1 through LRG-10) were flagged in `verify/AUDIT.md`, confirming the value of blind hostile line-by-line review; conversely, none rises to SG or F.
3. **Companion doc alignment:**
   - All 7 theorem/corollary page links in `STATUS.md` (`#page=3, 12, 13, 16, 28, 29, 33`) and equation numbers (`(1.4)`, `(1.6)`) match the compiled 38-page PDF exactly.
   - `STATUS.md` L23 echoes LRG-9 (bounded $\sigma$ implicit in $g_{\rm cap}=1+\sigma\log(1/\eps)$).
   - `verify/AUDIT.md` L18 has one minor missing comma (ES-8).
4. **Rung 7 & Contract compliance:**
   - `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `paper/main.tex` uniformly and conservatively mark **Rung 7 OPEN**, preserve Contract line 3 verbatim in `STATUS.md` and `HANDOFF.md`, assess all 7 clauses honestly, label all cited manuscripts provisional, and claim zero proof inputs from diagnostics. **Zero Rung 7 overclaiming detected.**

---

## 5. Independent Blind Python & Phase B Replay Verification

### Phase A: Independent Blind Python Suite (`scripts/blind_verify_22b.py`)
- Executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir).
- **Result: 38/38 PASS (0 failures)** — log archived at `logs/blind_verify_22b.log`:
  - Orbit Jacobian $\dd E\dd(J^2)=\frac{1}{2}uQ(a)Q(b)\dd a\dd b$ (max rel err $2.09\times 10^{-8}$) and $a_{j_v}, b_{j_v}$ identities ($3.51\times 10^{-8}$).
  - Hardy bound \eqref{eq:Hardy} (max ratio $0.0940$); $\int|1-e^{-\ii z}|^2/z^2\dd z=2\pi$ (exact SymPy + numerical); Corollary 5 rigidity matching $1-|m_H|/g$ to $O(1/\log H)$.
  - Theorem 6 contour integral $g_z+O(\sigma)$ (max $|\text{err}|/\sigma \le 1.015$) and bare non-Dini asymptotics ($p_0\in\{0.4,0.7,1.0\}$ rel err $<5\times 10^{-9}$; $h_*=H^{-b_1}\to\log(1/b_1)$ to $10^{-6}$).
  - Theorem 7 exhaustive exponent grid: all 18 Part 3 constraints strictly positive up to $\gamma<3/11$; all Part 2 repair + `b:weak` + $\Gamma,g_1$ checks pass; $B(v,a)\le C e^{5/7}$ (max ratio $2.24$).
  - Point-mode Manley–Rowe cancellation \eqref{b:q} on random real-symmetric carrier with $\tau_2-\tau_1=\omega$: unrepaired mean $1.16\times 10^{-1}\to$ repaired mean $3.41\times 10^{-16}$.
  - Lemma 9 & 12: direct Abel $C^{1/4}$ kernel (max ratio $0.765$), reverse Abel Hölder (max ratio $0.181$), finite-matrix penalty $L_g = P+(g-\ii)T^*T$ verifying $S_{2,g}$ unitarity ($1.5\times 10^{-15}$), $S_{2,g}\bar r=r$ ($5.6\times 10^{-15}$), resolvent difference ($3.1\times 10^{-13}$), and $gr_g\to y_*$ in $L^2$ and $L^{3.5}$.
  - Corollary 10: 3D force-distance minimization matches $4\sqrt{4\pi}\eps\|h\|_X$ to $<10^{-4}$ with minimum at $a=0$.
  - Theorem 11: exact $\eta$-space coupled ($m=1,2$) folded-cylinder simulation verifies \eqref{eq:drivework} to $4.8\times 10^{-14}$ ($g=10$) and $5.8\times 10^{-14}$ ($g=\infty$), early slope $2\lambda D_*=4.000000$, convergence $\mathcal W_g\to\mathcal W_\infty$, and normalized mean $\ge 1/\sqrt{12}$.
  - Theorem 13: SymPy symbolic verification of `eq:truncated`, `eq:dc`, $\eps^3/g^{3/2}$, and $\eps^3/g^{15/8}$.

### Phase B: Isolated Replay, Sibling Input Audit & Byte-Identical PDF Verification
- **Live sibling input cross-check (`logs/sibling_check.log`):** All **53/53** vendored snapshots in `verify/inputs/*` match their live read-only sibling paths in `recurrence/` byte-for-byte (`match=53 mismatch=0 missing=0`).
- **Isolated `sh verify/reproduce.sh --with-inputs` (`logs/reproduce.log`):** Exit code `0`:
  - `PASS 22B B | 74 closed files, 53 pinned inputs, 20 receipt hashes, contract and clauses`
  - `PASS exact | 34 rational comparisons, 34 failing controls`
  - `PASS numerical | 27 independent comparisons, 27 failing controls`
  - `PASS fresh build first` & `PASS fresh build second` (`pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`)
  - `Fresh three-pass build. Final warnings 0. Bad boxes 0. 38 pages rendered. 89 unique labels.`
  - `PASS archived PDF equals both fresh builds.`
- **Independent standalone 3-pass `pdflatex` + `cmp` (`replay/standalone_pdf/`):**
  - `cmp -s replay/standalone_pdf/main.pdf <target>/paper/main.pdf` $\to$ **exit `0` (byte-identical)**
  - SHA-256: `0a2b0d8a65d4113ade2af74158d3b45425af58a202ddc5655fd9c7aff5fa90cc`
  - `FINAL_TEX_WARNINGS=0`, `TOTAL_PAGES_NONEMPTY=38`, `UNRESOLVED_QQ=0`.

---

## 6. UTC Audit Timeline (`logs/timeline.log`)

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T16:09:55Z` | `START_PIN` (target 75-file SHA-256 & stat pinned before opening any files) |
| `2026-12-20T16:09:56Z` | `START_PIN_DONE` |
| `2026-12-20T16:09:56Z`–`16:36:29Z` | Phase A strictly blind line-by-line TeX audit (main auditor + 3 read-only blind subagents) |
| `2026-12-20T16:35:27Z`–`16:39:26Z` | Phase A independent blind Python suite (`blind_verify_22b.py`, final run `rc=0`, 38/38 PASS) |
| `2026-12-20T16:44:05Z` | `BLIND_FREEZE` (`blind/BLIND_VERDICTS.md` + script + log hashed into `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T16:44:13Z` | `PHASE_B_UNBLIND_START` (first open of non-TeX files) |
| `2026-12-20T16:44:37Z`–`16:44:45Z` | Sibling input check (53/53) + isolated `sh verify/reproduce.sh --with-inputs` (`rc=0`) |
| `2026-12-20T16:44:58Z`–`16:45:01Z` | Standalone 3-pass `pdflatex` + `cmp` PDF check (`cmp=0`, `warn=0`) |
| `2026-12-20T16:45:29Z`–`16:45:31Z` | `END_PIN_START` / `END_PIN_DONE` (START vs END SHA-256 & stat invariance verified) |

---

## 7. Cryptographic Hash & Read-Only Invariance Proof

### Target Package (`recurrence/frontier_c_multiscale_dynamic_shielding/`, 75 regular files)
- `hashes/START_SHA256.txt` SHA-256: `f08dab285c8646558749099092282ff5181d0d16edb2b0e1a46b7f9ecb60b296`
- `hashes/END_SHA256.txt`   SHA-256: `f08dab285c8646558749099092282ff5181d0d16edb2b0e1a46b7f9ecb60b296`
  $\implies$ `cmp -s START_SHA256.txt END_SHA256.txt` **exit `0` (100% IDENTICAL)**.
- `hashes/START_STAT.txt`   SHA-256: `4c7382b9141b3be7f48e1a83abad2a8581c604168217502e1fd1bffa6f68fb0c`
- `hashes/END_STAT.txt`     SHA-256: `4c7382b9141b3be7f48e1a83abad2a8581c604168217502e1fd1bffa6f68fb0c`
  $\implies$ `cmp -s START_STAT.txt END_STAT.txt` **exit `0` (100% IDENTICAL across all 75 files' modes, sizes, and mtimes)**.

### Phase A Blind Freeze Integrity (`hashes/BLIND_FREEZE_SHA256.txt`)
- `da78bf5013bb7b0af6267ac91b50f60adb49efe4b9b4e99213c4157d1b4c0556  blind/BLIND_VERDICTS.md` — `shasum -a 256 -c`: **OK**
- `63de3c2ed4471899b49b27a82f32821e3bfb02a577f26f260940648257a461af  scripts/blind_verify_22b.py` — `shasum -a 256 -c`: **OK**
- `4b85f5f0e4a3a893b36a00fbf9d8df1a98b2ff55a372833a5c6efda4c5df9a23  logs/blind_verify_22b.log` — `shasum -a 256 -c`: **OK**

### Isolation Compliance
- **Zero git commands executed.**
- **Zero `/tmp` files created** (`TMPDIR`, `TEMP`, `TMP` confined inside audit directory; zero shell here-docs used).
- **Zero writes outside** `recurrence/independent_audit_frontier_c_22b_shielding_gemini_20261220/`.

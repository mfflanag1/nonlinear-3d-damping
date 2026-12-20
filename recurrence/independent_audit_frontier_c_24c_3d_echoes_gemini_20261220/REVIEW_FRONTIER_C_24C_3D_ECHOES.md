# Independent Blind Hostile Cross-Model Audit — Frontier C (`24C`)

- **Target package:** `recurrence/frontier_c_3d_modulated_sharpness_and_growing_echoes/` (*Growing echoes and equilibrium selection in three dimensions*, Frontier C · `24C`, 20 December 2026, authored by Codex)
- **Independent auditor:** 3rd independent model family (Google Gemini, high-effort reasoning) with 3 parallel read-only blind referee passes and 4 fresh single-threaded blind Python verification scripts
- **Audit workspace (isolated):** `recurrence/independent_audit_frontier_c_24c_3d_echoes_gemini_20261220/`
- **Protocol:** Strict two-phase blind-then-unblinded audit (Phase A read ONLY `paper/*.tex` and froze `blind/BLIND_VERDICTS.md` + SHA-256 BEFORE opening any non-paper file; Phase B audited all metadata/diagnostics/verify scripts/bundled inputs and ran isolated `./verify/reproduce.sh --with-inputs` plus standalone 3-pass `pdflatex` + `cmp`)

---

## 1. Executive Verdict & Severity Counts (Blind vs. Final)

**FINAL AUDIT VERDICT: PASS (MATHEMATICALLY SOUND CONDITIONAL ON EXPLICITLY STATED SECTION 1 PREMISES; REPRODUCIBLE BIT-FOR-BIT; ZERO RUNG 7 OVERCLAIMING).**

| Severity Code | Definition | Blind Count (Phase A) | Final Count (Phase B) | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal mathematical error invalidating a theorem/claim | **0** | **0** | 0 |
| **SG** | Serious gap (unproved nontrivial step / missing essential hypothesis requiring substantial work) | **0** | **0** | 0 |
| **LRG** | Locally repairable gap (genuine local slip, edge qualification, or compressed step fixable in 1–3 sentences) | **8** | **8** | 0 |
| **FS** | Framing / Scope issue (summary-table scope omission, understated premise dependency, or scope ambiguity) | **3** | **4** | +1 (`STATUS.md:23`) |
| **ES** | Editorial / Style (notation overloading, cross-reference pointer, wording precision, conservative bound) | **12** | **12** | 0 |

### Headline Assessment
1. **Analytical soundness (`F = 0`, `SG = 0`):** Every single numbered result (Lemmas 1, 3, 6; Theorems 2, 4, 5, 7, 8; Proposition 9) and every unlabeled extension/variant (visible odd component, pure odd spatial multipole $h_c$, symmetry breaking, moving comparisons `\eqref{slowtarget}`, Section 3.5 zonal chain & varying-axis calibration obstruction, Section 4 nonspherical examples, Section 5.4 quiet launch test, Section 6 unprepared VRR limit) was independently re-derived line by line from first principles and cross-checked with fresh blind Python scripts. Every sign, factor of $2$ and $\pi$, Fourier transform convention, phase-budget exponent, $n$-power margin, Schur kernel bound, VRR bracket coefficient, energy-coercivity cancellation, Morawetz Hessian bound, and Proposition 9 observer ODE identity holds.
2. **Conditional boundary respected:** All dependencies on upstream project manuscripts (`Release 28 v2`, `15A v2`, `16D`, `17C`, `19A v2`, `22A`, `23A`) are explicitly declared in Section 1 of `paper/main.tex` and verified against the 63 bundled files in `verify/inputs/` (exact theorem/lemma/proposition/equation-label match across every citation). No spectral certificate is inferred from diagnostics or replay.
3. **Bit-identical reproduction & zero TeX warnings:** Isolated `./verify/reproduce.sh --with-inputs` passed with exit code `0` (all 84 outer hashes, all 63 bundled input hashes, 7 manifest + 6 log negative controls, 9 deliberate diagnostic mutation rejections, 2 independent 3-pass `pdflatex` builds, 30-page raster/margin/font verification). An independent standalone 3-pass `pdflatex` build confirmed `pass_2.aux == pass_3.aux`, **0 TeX warnings/errors/bad boxes/missing characters**, and **byte-for-byte PDF identity** via `cmp` (`971a192e71c19220b405914359e3e4841523b389067c5eeeee9cf0dd7d71ee63`).
4. **Zero Rung 7 overclaiming:** Every manuscript and metadata file (`paper/main.tex:72, 234`, `STATUS.md:8, 14, 55`, `HANDOFF.md:60`, `milestone.json:5–11`, `verify/AUDIT.md:3, 116`) explicitly records `Rung 7 remains open`, `unfiled: true`, `review.status: "pending"`, and verbatim Contract line 3.
5. **Actionable minor polish:** Eight locally repairable proof compressions/qualifications (LRG-1 through LRG-8) and four minor framing/scope items—most notably adding `"mean-free"` to `paper/scope.tex:17` (Table Row 4) and `STATUS.md:23` (Theorem 5 summary row) and adding static energy-shell coercivity to `paper/main.tex:190` (Theorem 8 premise sentence, matching `verify/AUDIT.md:28`)—are recommended before any future filing.

---

## 2. Full Result-by-Result Verification Table

| # | Result | Source Location | Conditional Premises | Blind Verdict | Final Verdict | Independent Analytic & Python Verification Summary |
|---|---|---|---|---|---|---|
| **1** | **Lemma 1** (`\label{angular}`): Alternating magnetic sectors | `paper/angular.tex:18–75` | Unconditional | **SOUND** | **SOUND** | Condon–Shortley recurrence ($5.4\times 10^{-15}$), uniform path sign $(-1)^{(s-r+d)/2}$, equator sign cancellation leaving $\sigma=(-1)^{d/2}$, strict $A/B$ bipartition, BFS connectivity, compactness, reality ($m\in 2\Z$), seed overlap, and positive $L^2(S^2)$ distance to all rotated zonal subspaces verified for $d=2,4,6$ ($\Lambda=0.285016, 0.190354, 0.147899$ — matching `verify/numeric.log` to all 6 decimals; $\vartheta=0.3643, 0.3300, 0.3328$; $\dist_{\rm zonal} > 0.21$). |
| — | **Radial traces** `\eqref{trace}`–`\eqref{sandwich}` | `paper/angular.tex:77–141` | 17C Sec. 5.1 central quartic geometry | **SOUND** | **SOUND** | Exact IBP trace `\eqref{trace}` verified on numerical Lane–Emden $k=2$ ($n=7/2$) star to $4.2\times 10^{-14}$; $m^2\|T_m\|_2^2 \to D_0$, primitive $\|V_m\|_2 = O(1/m) \to 0$ (point has zero $\dot H^1(\R^3)$ capacity); compact-$K$ compression before large-$m$ limit establishes `\eqref{sandwich}` in operator norm without any uniform reverse Volterra constant. Numerically confirmed $B_{11}=-0.901$, $\det\partial(\Omega_r,\Omega_\phi)/\partial(E,J)=-0.0749$, $\partial_J\Omega_r|_{r,v_r}=-0.382$. |
| **2** | **Theorem 2** (`\label{echo}`): Growing nonradial echoes ($\asymp\log L$ returns, $1-\zeta\le\beta\le q$) + odd/symmetry/moving extensions + **Sec. 3.5** (`s:zonal`) axisymmetric chain | `paper/chain.tex:3–742` | Release 28 v2, 16D (Props. 3, 5; Sec. 6), 17C (Thm. 1; Lem. 4, 7; Prop. 5; Secs. 2, 5.1, 6; `strongerr.tex`) | **SOUND** (3 LRG) | **SOUND** (3 LRG) | Launch norm $p_X=\max(5,\gamma_X+2q)$ tight at $q=1$ ($5+5a$); exact signs and $2,\pi$ factors in `\eqref{block}`, `\eqref{profiles}`, $c_*$, $d_n(t_j)$, $w(T)^{-1}\le L^{q-\beta+2\tau}$, $b/w(T)\le L^{-2+u/10}$; all 8 phase-budget exponents strictly negative for all $q\ge 1, \beta\in[1-\zeta,q]$; $a_j\ge L^{-2\tau-o(1)}$ monotonicity $f'(h)>0$ verified; affine-axis half-turn recentering verified; $h_c$ great-circle Hessian density cancellation verified to $5\times 10^{-11}$; visible odd $G_o$ verified ($d'=3,5,7$); Gaunt triple product verified to $3.8\times 10^{-15}$ + Sec. 3.5 loop at $r=d$ & weak escape $E_m u\rightharpoonup 0$. See LRG-1, LRG-2, LRG-3. |
| **3** | **Lemma 3** (`\label{contract}`): Weighted operator-norm contraction | `paper/chain.tex:105–215` | 16D, 17C (Lem. 4, `ec:phase`, `eq:regmean`, `eq:high`, `eq:zero`) | **SOUND** | **SOUND** | Mean IBP in $J$ at fixed $(x,v_r,\hat v_\perp)$, Whitney dyadic separation, 4-fold nonparallel IBP via integer determinant, parallel symbol smoothing at cutoff $L^{1/4}$, band disjointness through $n\le N^{1+a/2}$, overlap $O(1+\nu D')$ above summing to $O(N^{-a}+N^{-3a/2})$, and $\sup_{z\ge 0} z^{j+2}e^{-z}/j!\le (j+2)^2$ ($O(h_0)$ independent of $C_0$) all verified. |
| **4** | **Theorem 4** (`\label{range}`): Infinite-dimensional span of $C_2^\infty(h)$ defeating fixed finite 17C calibration + nonspherical examples | `paper/range.tex:7–173` | 15A v2 (Lem. 2, Prop. 3), 17C (Thm. 1, Sec. 2), 22A (Prop. 2, Thm. 6), 23A | **SOUND** | **SOUND** | Scattering identity `\eqref{scatter}`, polarization `\eqref{thin}`, weak-null $Z_\epsilon$, strong $L^2$ convergence of $K_+h_\epsilon$, exact inner-turn derivative asymptotic $J_{Z_\epsilon}$ verified numerically on Lane–Emden $k=2$ star ($O(\epsilon)$ convergence confirmed), finite-rank precompactness via fixed smooth tests without invalid point-evaluation bound, $C^{1,1}$ quadratic Taylor remainder $O(\delta^{4-2\epsilon_0})=o(\delta^2)$, and exact $h_{\rm odd}$ Gronwall bound verified. |
| **5** | **Theorem 5** (`\label{stability}`): Nonsymmetric stability ($b=\delta^{1+\beta}$, $T=\delta^{-1}n^{-60}$) + **Sec. 5.4** (`s:quiet`) launch test | `paper/stability.tex:3–35, 167–427` | 15A v2 (Prop. 3), 16D (Prop. 5), 17C (Lem. 4, Prop. 5, Sec. 4), 19A v2 (Sec. 6.D, `eq:trace`), 22A (Sec. 4, Thm. 9), 23A (Sec. 2 `(2.4)`, Thm. 1) | **SOUND** (FS-1, FS-3) | **SOUND** (FS-1, FS-3, FS-4) | Complete $\delta$- and $n$-power audit across `\eqref{worknew}`, field budget, material derivative of $c_i$, `\eqref{piece}`, `\eqref{price}`, `\eqref{freq}` (both $R\le n^{20}$ and $n^{20}<R\le 2T^{5/4}$, $R\le U^2$ and $R>U^2$), energy matching, and $2<\beta\le 5/2$ remark closes with large slack. Sec. 5.4 exponents ($\delta^{30}\to\delta^{29}\to\delta^{58/3}\to\delta^{116/15}\to\delta^{101/15}\ll\delta^5$), 1D interpolation on $S<1$, and Theorem 2 converse verified. |
| **6** | **Lemma 6** (`\label{gain}`): Spatial frequency gain for full mean | `paper/stability.tex:41–166` | 17C (Sec. 4) | **SOUND** | **SOUND** | $\Phi''(s)>0$ verified globally on Lane–Emden $k=2$ star ($\min\Phi''=1.11\times 10^{-3}$); $|\nabla_v a|, |\nabla_v c|\le 3.85$ verified numerically across near-circular, near-diameter, and small-$c$ orbits; fixed-fraction differentiation, near/far turn IBP Schur bounds, and all 3 angular-cutoff regions verified (Region 3 yields $n^{3/2}R^{-1/2}\le n^2 R^{-1/2}$). |
| **7** | **Theorem 7** (`\label{slow}`): Gevrey pure quadrupole static-fit horizon $O(\delta^{-1})$ without dynamical mode exclusion + unprepared VRR remark | `paper/planes.tex:22–396` | Static gap + regular geometry + 19A v2 (Sec. 6, Sec. 7.A, Cor. 13) [unprepared remark uses 17C Thm. 14] | **SOUND** (3 LRG) | **SOUND** (3 LRG) | VRR bracket sign, $a''(0)_2 = \frac{4pb_2h_1^2}{J^2}\omega_3^2\partial_\phi^2 Q_2$ (+4 factor, exact $m=\pm 2$ isolation, degree-4 pairing $-0.8126$), reverse Abel uniqueness, exterior tail $L^1+L^{5/3}\to L^{6/5}$ ($D_f^{5/6}$), cutoff first moment $Z_c$, relative coercivity `\eqref{coercive}` exact cancellations, $B_\lambda$ derivative exact cancellations, weak-limit resonance-free invariance, non-circular Gronwall ($\kappa\exp(C\sqrt{|\log\kappa|})\to 0$), and $\widehat x_1\omega_1-\widehat x_2\omega_2$ degree-2 / inversion-odd / trivial-$O(3)$-stabilizer verified analytically and numerically. See LRG-4, LRG-5, LRG-6. |
| **8** | **Theorem 8** (`\label{criterion}`): Stopped spatial energy continuation criteria (i) $\rho>2$, (ii) angular $H^{1+\epsilon}(S^2)$ at $\rho>1$, (iii) path-net tube `\eqref{tube}` at $\rho>1$ | `paper/criterion.tex:12–165` | Local calibration `\eqref{finite}`–`\eqref{variation}` + static energy-shell coercivity (17C Sec. 6 / Sec. 6.2) | **SOUND** (2 LRG, FS-2) | **SOUND** (2 LRG, FS-2) | Harmonic-kernel smoothing `\eqref{pointwise}` ($\|\nabla R\|_\infty\lesssim \|R\|_{\HH}^{2/5}$, $\rho>2$), polygonal net + tube integral `\eqref{tube}` ($r_m=\delta^{2/3}m^{-(2\rho+1)/3}$, $\rho>1$), $H^{1+\epsilon}(S^2)$ smoothing + Morawetz Hessian $D^2\sqrt{b_0^2+|x|^2}\ge b_0^2(b_0^2+|x|^2)^{-3/2}I$ + Hölder ($\alpha\in(1/(\rho+1/2), 2/3)$, $\rho>1$), $dE_P/dt=\dot P-v\cdot\nabla R$, convergence in $\BB$, and pointwise tail $\delta\av t^{-\beta}+\delta^2\av t^{1-\beta}$ verified. See LRG-7, LRG-8, FS-2. |
| **9** | **Proposition 9** (`\label{concentration}`): Field-only work counterexample at $\rho=2$ | `paper/criterion.tex:167–204` | Unconditional | **SOUND** | **SOUND** | Zero mass & dipole ($5.2\times 10^{-17}$), $O(\delta)$ density preserving positivity, $\|R\|_{\HH}=c\delta l^{5/2}$, dyadic $\rho=2$, exact observer ODE $\ddot X=-\nabla(U_*+R)(t,X)$ with $\phi(t)=\Omega t+\delta l(t)\sin t$, bounded $e(t)$ ($\max|e|\approx 2.23$, ODE residual $0.0$), and diverging work $r_0^2|\dot\phi\ddot\phi|$ (identity error $2.3\times 10^{-17}$) verified analytically and numerically. |

---

## 3. Complete Findings Catalogue (Final)

### Fatal Errors (F: 0)
None.

### Serious Gaps (SG: 0)
None.

### Locally Repairable Gaps (LRG: 8)
1. **LRG-1 (`paper/chain.tex:634–640`, Moving comparisons without an axis):** The sentence *"The estimate also holds for differentiable moment calibrations with uniformly bounded inverse and uniformly bounded frozen-test velocity derivatives when the tests commute with $E_V$ and the selected field is $O(\delta)$ from the star in $\BB$"* omits requiring centering, stellar mass, and uniform compact support (plus small $\|f-G_c\|_2$ for $V$-dependent tests) when passing from $\|\dot V\|_{\HH}\lesssim\delta\|U_f-V\|_{\HH}$ to `\eqref{slowtarget}` (a translated star $V=U_*(\cdot-a)$ with $|a|\asymp\delta$ has $\DD(V,U_*)=0$ yet $\|U_f-V\|_{\HH}\asymp\delta$). *Fix:* qualify that this calibration class lies inside the centered, stellar-mass, uniformly compact family of the preceding sentence.
2. **LRG-2 (`paper/chain.tex:13, 515, 570`, Patch-containment in odd variants):** Theorem 2 asserts existence on *"every sufficiently small ball of radius $\delta$ containing the patch above"* (`angular.tex:77–86`), whereas the visible odd variant places $G_o$ on *"a small near-circular patch"* (`chain.tex:515`) and the pure-odd-multipole correction $h_c$ places $\chi$ in *"a slightly larger regular patch"* (`chain.tex:570`). *Fix:* anchor both inside the single open regular patch of `angular.tex:77–86` (which already uses small positive $I_r/J$ near the center where $\cos\chi>0, \partial_J\Omega_\phi\ne 0$, and shrinking $\nu\to 0$ keeps $A_\nu, F_\nu$ strictly interior so no larger patch is needed for $h_c$).
3. **LRG-3 (`paper/chain.tex:715–742`, Compressed steps in Sec. 3.5 varying-axis calibration proof):** (a) At line 717, since $\|g\|_2\asymp N^2/L\gg Y$, note that the $P$-variation $\int g(\psi_i(E_P,L_e)-\psi_i(E,L_e))\,dz = O(\delta\|\Delta P\|_{\BB})$ is absorbed into the invertible linearization of `\eqref{finite}`. (b) At lines 735–742, note explicitly that independent rotations $O\in SO(3)$ in $\DD$ preserve the compact union $\bigcup_{O\in SO(3)} O\cdot\mathcal S_0$, and average $\min(\DD(U_f,U_*),\inf_e\DD(U_f,P_e))$ on $I_{j_*}$ to yield a single time $t_+$ witnessing both simultaneously.
4. **LRG-4 (`paper/planes.tex:327–335`, Existence of disjoint unused regular patches):** Since $g^0(0)=a(0)-pN_0V(0)$ is supported on the full occupied star $\{E<e_c\}$, explicitly state that the weighted-tail cutoff restricts the approximation to $\{E\le e_c-\delta_2\}$ (mollification scale $\ll\delta_2$), leaving the outer regular shell $\{e_c-\delta_2<E<e_c\}$ unused for the 6 disjoint symmetry-breaking patches.
5. **LRG-5 (`paper/planes.tex:276–283, 312–317`, Integral Gronwall & $E>e'$ duality):** Because $\int_{E<e_c}(e+pW)N_0(\{B_\lambda,V\}-\dot V)$ vanishes only after $\tau$-integration, Gronwall must be applied in integral form using uniform-in-$\tau$ $o(1)$ in `\eqref{coercive}`. Also, replacing $\int_{E<e_c}e\dot V$ by $\int_{\R^6}e\dot V$ drops $\{E>e'\}$ via duality $-(W_{\rm out},\dot V)_{\HH}=O(K^{5/6}\epsilon^{2/3})$ (line 283 cites only scaled mass and bounded derivatives).
6. **LRG-6 (`paper/planes.tex:255–262`, Smoothness across $r=R_*$/circles & cutoff derivative):** Explicitly note that $\rho_*\in C^{3,1/2}\implies U_*\in C^{5,1/2}$ keeps the bounded-time Cartesian flow $X_t(x,v)$ $C^4$ across $r=R_*$ and circular orbits on $\{E\le e'\}$, and that $\nabla_v(\chi(J/\lambda))B$ has $L^\infty_x L^2_v$ norm $O(1)$ independently of $\lambda$.
7. **LRG-7 (`paper/criterion.tex:60–66`, Closing the provisional stop):** Removing $D_f/\delta^2=K$ in the self-contained phase-$L^2$ proof requires substituting $c\|U_g\|_{\HH}^2\le H_\delta+C+o_K(1)$ back into the conservation law $D_f/\delta^2=H_\delta+\tfrac12\|U_g\|_{\HH}^2$ (noting $c$ is independent of $K$ for small $\delta$).
8. **LRG-8 (`paper/criterion.tex:120–131`, Central-ball speed reduction):** Explicitly note that reducing $|v|^{2/(2-\alpha)}$ to $|v|^2$ uses both $|v|\ge c_v>0$ and $\frac{2}{2-\alpha}<2$ (for $\alpha<2/3$), and that $|v|\ge c_v>0$ ensures $|\{t:x(t)=0\}|=0$.

### Framing / Scope Issues (FS: 4 — 3 Blind + 1 Phase B)
1. **FS-1 (`paper/scope.tex:17`, Table Row 4 — Blind):** States *"High order, unrestricted errors of size $\delta^{1+\beta}$ about radial data"* directly above *"Unrestricted smooth means"*, omitting the required **mean-free** ($\Pi h_3=0$) hypothesis of Theorem 5 (`paper/stability.tex:9`). *Fix:* *"High order, unrestricted-angle mean-free errors of size $\delta^{1+\beta}$ about radial data."*
2. **FS-2 (`paper/main.tex:190`, Theorem 8 dependencies — Blind, corroborated in Phase B):** States *"The last criterion needs only local calibration and elementary field estimates."*, omitting the **static energy-shell coercivity / box phase-$L^2$ stability estimate** (`criterion.tex:55–68`). Notably, `verify/AUDIT.md:28` independently states *"Theorem 8 uses local calibration, static coercivity and the stopped hypotheses only"*, confirming this manuscript omission.
3. **FS-3 (`paper/stability.tex:376–389`, Section 5.4 inputs — Blind):** Does not explicitly identify which subset of Section 1 premises enters its lower bound (16D causal inverse/Prop. 5, 17C calibration, 15A v2 radial contraction) vs. its converse (Theorem 2 echo inputs).
4. **FS-4 (`STATUS.md:23`, Positive lower times row — NEW in Phase B):** States *"Around a high-order spherical ball one can allow general $C^1$ errors of size $\delta^{1+\beta}$ through $\delta^{-1}\log^{-60}(2/\delta)$..."*, omitting the **mean-free** ($\Pi h_3=0$) condition of Theorem 5 (`paper/stability.tex:9`), paralleling FS-1 in `paper/scope.tex:17`.

### Editorial / Style Issues (ES: 12)
1. `paper/chain.tex:633`: Self-referential *"as in Section~\ref{s:chain}"* inside Section~\ref{s:chain}.
2. `paper/chain.tex:54` vs `231`: Odd-variant restriction $a'<a/2$ introduced belatedly in Sec. 3.3 rather than alongside $0<a'<\eta-(1+4q)a$ in Sec. 3.1.
3. `paper/chain.tex:566`: Slightly inverted wording (*"larger initial constant in the exponent"* — larger Gevrey derivative constant yields slightly *smaller* decay constant $c'<c$).
4. `paper/chain.tex:16, 146, 209/247`: Conservative $O(\delta)$ for $\|h\|_{C^1}$ (proof gives $o(\delta)$); elliptical *"The input $\nabla Y$ is constant under this differentiation"* (at fixed physical position); symbol $D'$ overloaded across Lemma 3 and Sec. 3.3.
5. `paper/angular.tex:77–78` vs `paper/chain.tex:145–146, 217–218`: Overloading $x$ as radial frequency $\Omega_r$ and physical position in consecutive sentences.
6. `paper/range.tex:67, 106–114, 132–135, 144`: Conjugate reflection for $\sin(m\theta)$; clarify fixed-test bound applies to the first term of `\eqref{thin}` and $1-\MM:\HH_{\rm rad}\to\HH_{\rm rad}$; note $(P,c)=(U_*,0)$ is exact for $f_*+\delta g$ and fix $\epsilon_0\in(0,1)$; line 144 cross-reference points to half-turn argument rather than direct two-centered-densities argument at `chain.tex:735–741`.
7. `paper/stability.tex:42, 81–96, 138–144, 236–247, 319, 382`: Unused $R\le 2T^{5/4}$ hypothesis in Lemma 6; minor Lemma 6 IBP compressions; Region 3 yields $n^{3/2}R^{-1/2}$; conservative $O(n^{24}\delta T^{13/16})$ at line 319 and $\beta\le\min(2,q)$ at line 382.
8. `paper/planes.tex:11`: State explicitly that $d\sigma(\omega)$ is probability measure (yielding $8\pi^2$).
9. `paper/planes.tex:77` vs `93`: Distinguish *"odd in $\omega$"* vs *"odd [in $x$]"*.
10. `paper/planes.tex:25`: Overloading $\|h\|_X$ for the Gevrey norm (used for $H^q/W^{q,\infty}$ in Theorem 2).
11. `paper/planes.tex:44–46, 185, 251, 281`: Clarify seminorm neighborhood quantifier; note $K$-dependence of $O(\epsilon), o_\lambda(1)$ and $S$-dependence of $C_K$.
12. `paper/criterion.tex:115`: $\min\{1,x\}\le x^{3\alpha/2}$ holds for $0\le\alpha\le 2/3$ (strict $\alpha<2/3$ enters in the subsequent dyadic sum).

---

## 4. Blind-vs-Unblinded Diff

Comparing the frozen Phase A artifact `blind/BLIND_VERDICTS.md` (`sha256: 454aad3721b7ac276e088dd4eb06279d9232f28f3b7d99f65ad2839ab66ec221`, unchanged since `2026-12-20T18:46:23Z`) against Phase B unblinded inspection:

1. **Zero verdict reversals:** `F = 0`, `SG = 0`, and all 8 LRGs + 3 blind FSs + 12 ESs survived unblinding completely intact. None of the 8 LRGs or FS-1/FS-3/FS-4 were noted in Codex's internal `verify/AUDIT.md`, confirming independent blind coverage.
2. **Exact corroboration of FS-2:** In Phase A we flagged `paper/main.tex:190` for omitting static coercivity from Theorem 8's dependencies; upon unblinding, `verify/AUDIT.md:28` explicitly listed *"Theorem 8 uses local calibration, static coercivity and the stopped hypotheses only"*.
3. **One Phase B scope finding added (FS-4):** Reading `STATUS.md:23` revealed the same omitted `"mean-free"` qualifier for Theorem 5 that Phase A flagged in `paper/scope.tex:17` (`FS`: $3 \to 4$).
4. **Six-decimal numerical convergence across independent implementations:** Our blind `scripts/blind_check_1_angular_lemma1_zonal.py` (exact Condon–Shortley matrix build + `eigh`) yielded $\Lambda = 0.285016, 0.190354, 0.147899$ for $d = 2, 4, 6$, matching Codex's `diagnostics/numeric.py` (shifted power iteration + Gauss–Legendre quadrature, `verify/numeric.log`) to all 6 reported decimal places.
5. **Upstream citation integrity verified:** `scripts/unblind_check_upstream_refs.py` (`logs/unblind_upstream_refs.log`) plus direct inspection of `17C/paper/cascade.tex` (which `\input`s `strongerr.tex` as Lemma 7 at line 246) and `23A/paper/material.tex` confirmed that **every single** cited theorem, lemma, proposition, corollary, and equation label across `15A v2`, `16D`, `17C`, `19A v2`, `22A`, and `23A` exists verbatim at the exact cited number/label in `verify/inputs/`.
6. **Minor self-correction in audit prose:** In `blind/BLIND_VERDICTS.md` (kept frozen and unedited), `s:zonal` in `chain.tex` was referred to as Section 3.4; compiling the PDF in Phase B confirmed `chain.tex` has 5 subsections (3.1–3.5), so `s:zonal` is **Section 3.5** (corrected in this final report).

---

## 5. Isolated Replay, TeX Log Audit, PDF Identity & Diagnostics Summary

### Isolated Replay (`./verify/reproduce.sh --with-inputs`)
Executed inside `replay/pkg/` (an isolated `cp -a` copy inside the audit directory) with `TMPDIR` inside the audit directory and single-threaded BLAS/OMP (`logs/reproduce_with_inputs.log`, exit code `0`, wall time `17 s`):
- **Closed package & receipt:** `PASS` (84 outer files in `PACKAGE.sha256`, 20 authored artifacts in `milestone.json`, 7 manifest negative controls + 6 TeX log negative controls rejected).
- **Bundled upstream inputs:** `PASS` (all 63 files in `verify/INPUTS.sha256` match byte-for-byte).
- **Verbatim contract line 3:** `PASS` in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`.
- **Diagnostics & negative controls:** `PASS` byte-for-byte match against `verify/exact.log` and `verify/numeric.log`; all 9 deliberate corruption controls (`vrr`, `phase`, `time`, `work`, `zonal`, `drift`, `angular`, `trace`, `turn`) rejected with exit code `7` and exact `REJECT NAME`.
- **Reproducible PDF & rasterization:** `PASS` (two independent 3-pass serial `pdflatex` builds, stable `.aux`, zero warnings/bad boxes/missing glyphs/unresolved refs, 30 pages, Type 3 font check, grayscale raster/margin checks, byte-equal to `paper/main.pdf`, invariant package inventory after cleanup).

### Independent Standalone 3-Pass TeX Build & Direct `cmp`
Built independently in `replay/standalone_pdf/` (`logs/standalone_build.log`):
- `AUX_PASS2_PASS3_IDENTICAL=YES`
- `PDF_CMP_BYTE_IDENTICAL=YES` against original `recurrence/frontier_c_3d_modulated_sharpness_and_growing_echoes/paper/main.pdf`
- SHA-256 of freshly built PDF = `971a192e71c19220b405914359e3e4841523b389067c5eeeee9cf0dd7d71ee63` = SHA-256 of distributed PDF
- Direct grep scan of final `main.log` (`logs/tex_warning_scan.log`): **0 warnings, 0 errors, 0 Overfull/Underfull boxes, 0 missing characters, 0 undefined/multiply-defined references** (the sole match line was the benign package banner `Package: infwarerr ... Providing info/warning/error messages`).

### Independent Blind Python Verification Scripts (Phase A)
All 4 scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `< 5 s` total) and passed every assertion:
- `scripts/blind_check_1_angular_lemma1_zonal.py` (`logs/blind_check_1.log`): Condon–Shortley recurrence ($5.4\times 10^{-15}$), Lemma 1 ($d=2,4,6$), Gaunt triple product ($3.8\times 10^{-15}$), Sec. 3.5 zonal operator ($d=2,4,6$), Lane–Emden $k=2$ star ($R_*=9.535805$, $M_*=1.890557$, $\min\Phi''=1.11\times 10^{-3}$), exact trace `\eqref{trace}` ($4.2\times 10^{-14}$), $m^2\|T_m\|_2^2\to D_0$, $\|V_m\|_2\to 0$.
- `scripts/blind_check_2_chain_exponents_and_hc.py` (`logs/blind_check_2.log`): Lemma 3 $\sup_z z^{j+2}e^{-z}/j!\le (j+2)^2$, launch norm $p_X=\max(5,\gamma_X+2q)$, Gevrey exponent, all 8 phase-budget & rough-field exponents, $a_j$ monotonicity, exact $h_c$ density cancellation ($5\times 10^{-11}$), visible odd $G_o$ ($d'=3,5,7$).
- `scripts/blind_check_3_range_stability_planes_criterion.py` (`logs/blind_check_3.log`): Theorem 4 inner-turn derivative $J_{Z_\epsilon}$ $O(\epsilon)$ convergence on Lane–Emden $k=2$, all Theorem 5 & Sec. 5.4 exponents, Theorem 7 VRR bracket/second derivative/degree-4 pairing/$\widehat x_1\omega_1-\widehat x_2\omega_2$/$D_f^{5/6}$ interpolation, Theorem 8 Morawetz Hessian, Proposition 9 exact ODE ($0.0$ residual), work identity ($2.3\times 10^{-17}$), dyadic $\rho=2$, diverging work, dipole integral ($5.2\times 10^{-17}$).
- `scripts/blind_check_4_deep_numerical_probes.py` (`logs/blind_check_4.log`): Lane–Emden $k=2$ regular patch ($B_{11}=-0.901$, $\det=-0.0749$, $\partial_J\Omega_r|_{x,v_r}=-0.382$), Lemma 6 $|\nabla_v a|, |\nabla_v c|\le 3.85$ across near-circular/near-diameter/small-$c$ regimes, echo sector-ratio contraction & product growth $> e^{2j_*}$.

---

## 6. UTC Audit Timeline

Recorded in `logs/timeline_utc.log`:

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T17:46:11Z` | `AUDIT_START` (audit directory created, `TMPDIR` pinned inside audit dir) |
| `2026-12-20T17:46:12Z` | `START_HASHES_PINNED` (85 target files SHA-256 + stat pinned) |
| `2026-12-20T17:46:12Z`–`18:46:23Z` | **Phase A (STRICTLY BLIND):** 100% line-by-line audit of all 8 `paper/*.tex` files + 3 read-only blind referee passes + 4 fresh single-threaded blind Python scripts |
| `2026-12-20T18:33:36Z` | `BLIND_SCRIPTS_START` |
| `2026-12-20T18:33:41Z` | `BLIND_SCRIPTS_END` (subsequent script refinements completed & logged before freeze) |
| `2026-12-20T18:46:23Z` | `BLIND_FREEZE_COMPLETE` (`blind/BLIND_VERDICTS.md` + scripts + logs hashed into `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T18:46:31Z` | `PHASE_B_UNBLIND_START` (first open of non-paper files) |
| `2026-12-20T18:47:05Z` | `REPLAY_START` (isolated copy into `replay/pkg/` + `./verify/reproduce.sh --with-inputs`) |
| `2026-12-20T18:47:22Z` | `REPLAY_END` (exit code `0`) |
| `2026-12-20T18:47:27Z` | `STANDALONE_TEX_CMP_END` (standalone 3-pass `pdflatex` + `cmp` byte-identical PDF + 0 TeX warnings) |
| `2026-12-20T18:52:01Z` | `END_HASHES_PINNED` (85 target files END SHA-256 + stat verified 100% identical to START) |

---

## 7. Hash Invariance Proof & Isolation Attestation

- **Target file count:** 85 files in `recurrence/frontier_c_3d_modulated_sharpness_and_growing_echoes/`
- **SHA-256 invariance (`hashes/START_SHA256.txt` vs `hashes/END_SHA256.txt`):**
  - `START_SHA256.txt`: `b58b3bb1ee78d6d671925c5899d1aae4fc4d80364ad9f6b119d5f915d9e47d29`
  - `END_SHA256.txt`:   `b58b3bb1ee78d6d671925c5899d1aae4fc4d80364ad9f6b119d5f915d9e47d29`
  - `cmp`: **IDENTICAL (85/85 files)**
- **Stat invariance (`size`, `mtime`, `mode`; `hashes/START_STAT.txt` vs `hashes/END_STAT.txt`):**
  - `START_STAT.txt`: `c03e11e81b1040c416052f13add7bf2123ef93d75dd377b6f1344c91d120740b`
  - `END_STAT.txt`:   `c03e11e81b1040c416052f13add7bf2123ef93d75dd377b6f1344c91d120740b`
  - `cmp`: **IDENTICAL (85/85 files)**
- **Blind freeze integrity (`hashes/BLIND_FREEZE_SHA256.txt`):** Verified `OK` on `blind/BLIND_VERDICTS.md` (`454aad3721b7ac276e088dd4eb06279d9232f28f3b7d99f65ad2839ab66ec221`) and all 4 blind scripts and logs after Phase B completion.
- **Isolation compliance:** Zero `git` commands executed; zero files written to `/tmp`; zero shell here-docs used; zero modifications to the target directory, sibling directories, shared registries, or handoffs. All audit artifacts reside exclusively inside `recurrence/independent_audit_frontier_c_24c_3d_echoes_gemini_20261220/`.

# Independent Blind Hostile Cross-Model Audit Report: Frontier C / 20B

- **Audited Package:** `recurrence/frontier_c_vrr_nekhoroshev_persistence/` (*Nutation of orbital planes in a self-gravitating star*)
- **Producer Audited:** Codex (Frontier C, 20B, 19 December 2026)
- **Independent Auditor:** Gemini (3rd independent model family; coordinator full line-by-line review + 3 blind read-only adversarial subagents + fresh single-threaded blind Python symbolic/numerical checks + isolated Phase B replay)
- **Audit Workspace (Sole Write Root):** `recurrence/independent_audit_frontier_c_20b_vrr_nekhoroshev_gemini_20261219/`
- **Overall Mathematical Verdict:** **PASS / SOUND (0 Fatal Flaws, 0 Substantial Gaps).** Every one of the 16 numbered results (`Proposition 1`–`Proposition 16`) and all 30 labeled equations `(1.1)`–`(5.7)` withstood hostile line-by-line verification and independent symbolic/numerical checks. All scope caveats are accurately stated with **zero Rung 7 overclaiming**.
- **Overall Reproducibility Verdict:** **PASS WITH ONE PORTABILITY SLIP (FS-3).** Every hash (`PACKAGE.sha256`, 19/19 `milestone.json` evidence digests, 24/24 `verify/INPUTS.sha256`), diagnostic (`exact.py`, `numeric.py`), contract check, Poppler 22-page render/margin check, 0-warning TeX build, and POSIX `cmp` byte-identical PDF rebuild (`SHA-256 = 46bcd686d44a6df6d87780980b82b5b82dfcffbb07f2751f36bd65ae4fe9132f`) passed 100% in isolated replay; however, verbatim `sh verify/reproduce.sh --with-inputs` exits with code 1 when executed from a relocated copy because `milestone.json` embeds absolute original workspace paths and `verify/replay.py:110` resolves them via `Path(entry["path"]).relative_to(ROOT)` (a behavior explicitly noted in `verify/AUDIT.md:23`).

---

## 1. Explicit Severity Counts (Blind vs. Final)

| Severity Class | Code | Phase A Blind (TeX Only, Frozen) | Phase B Delta (Metadata / Replay) | Final Total (Manuscript TeX) | Final Total (Combined Pkg) |
|---|---:|---:|---:|---:|---:|
| Fatal flaw (false claim / broken proof) | **F** | **0** | 0 | **0** | **0** |
| Substantial gap (major unproven step) | **SG** | **0** | 0 | **0** | **0** |
| Local rigor gap (minor local proof/quantifier gap, cleanly repairable) | **LRG** | **5** | 0 | **5** | **5** |
| Formal slip (formal statement/regularity/portability slip) | **FS** | **2** | +1 (`FS-3`) | **2** | **3** |
| Expository slip (terse wording / notation collision / clarity) | **ES** | **11** | 0 | **11** | **11** |

---

## 2. Full Result-by-Result Audit Table (All 16 Numbered Results + 30 Equations)

| # | Result | Label & Source | Blind Verdict | Final Verdict | Core Verification & Findings |
|---:|---|---|---|---|---|
| 1 | **Proposition 1** (A restriction on pure quadrupoles) | `pr:even` (`paper/main.tex:153`) | PASS (LRG-1) | PASS (LRG-1) | Even-even bracket is odd; smooth even-only nutation is stationary. `LRG-1`: unelaborated remark "holds in distributions" (`main.tex:160`) needs a weak-solution class. |
| 2 | **Lemma 2** (Physical separation) | `le:transfer` (`paper/main.tex:172`) | PASS (LRG-2) | PASS (LRG-2) | $O(\delta)$ shift bound, oddness of linear shift of $U_*$, even projection, and Chebyshev discard all sound. `LRG-2`: statement omits explicit uniformity of $\delta$-threshold over compact family/remainders and positive-measure condition on windows. |
| 3 | **Theorem 3** (Periodic nutation and twist) | `th:spin` (`paper/reduced.tex:35`) | PASS (ES-2, ES-3) | PASS (ES-2, ES-3) | Annuli $(\rho_i\epsilon,2\rho_i\epsilon)$ with $(1,20,400)$, (2.3)–(2.5), free ratio $35(0.1)^2/(0.9)^4=3500/6561\approx 0.5335<1<3$, reduced ODE `(2.6)`, period expansion `(2.7)` with $T'(0)>0$, all three $x^2,y^2,z^2$ nonconstant, full & degree-2 observability, and symmetrized weak form `(2.8)` all verified analytically and numerically to $4.5\times 10^{-7}$. |
| 4 | **Theorem 4** (Smooth approximation of the spin motion) | `th:packet` (`paper/reduced.tex:300`) | PASS (LRG-3, ES-4) | PASS (LRG-3, ES-4) | $C^j$ norm $C_j\eta^{-4-j}$, cross-force global Lipschitz & $d^{3/10}\log(2/d)$ action Hölder bound, exact $\dot M_i$ `(3.3)`, Gronwall $I\le Ce^{C\tau}\eta^{1/2}$ `(3.4)`, and $\eta^{1/16}$ error `(3.1)` all exact. `LRG-3`: "fitted contrast in slow force" omits the 2-line translation-exclusion step (or rotational-fit clarification) relative to Thm 3. |
| 5 | **Corollary 5** (Repeated observations on finite orbits) | `co:many` (`paper/reduced.tex:417`) | PASS | PASS | Composes Thm 4 and Lemma 2 for fixed $N$, $\eta_N$, then small $\delta(N,\eta_N)$; zero mass, inversion symmetry, positivity, and smooth defining energy verified. |
| 6 | **Theorem 6** (Prepared transport) | `th:tracking` (`paper/tracking.tex:15`) | PASS (FS-1, FS-2) | PASS (FS-1, FS-2) | Regularity bootstrap `(4.2)`, $h=\delta^{1/8}$ / $h^3$-mollified launch preserving degree-2 and $\{f(0)>0\}=\{f_*>0\}$, defect `(4.3)`, fast-test elimination `(4.6)`, exact cancellation in `(4.8)`, $L^2_v$ log bound `(4.7)`, and Gronwall $\exp(CBS\sqrt L)=\exp(o(L))=\delta^{-o(1)}$ under $P^{D_0}(1+S)=o(W)$ all airtight. |
| 7 | **Lemma 7** (Uniform angular Lipschitz estimate) | `le:planar` (`paper/planar.tex:1`) | PASS | PASS | Annular layer $\phi$ $L^1$-modulus $C_K|h|^{1/2}$, zero plane integral of $D^2G(\cdot,s)$, $|s|^{-1/2}$ Hessian bound, distributional Radon measure via $\Delta Z=4\pi\mu$, and $C^{1,1}(\mathbb S^2)$ limit for bounded $\rho$ all airtight. |
| 8 | **Lemma 8** (Coercivity with a vanishing allowance) | `le:gap` (`paper/tracking.tex:160`) | PASS (ES-5) | PASS (ES-5) | Tail field $O(D^{5/6})$, ordinary compactness contradiction against even static gap, convex completion at $f^w=\varphi(E-\delta w)$ with $C^{2,1}$ minimum $-a_*(e_c-E+\delta w)_+^3/3$ giving $O(B\delta^3)$ remainder (verified numerically), and $R\ge\delta^{1/3}$ vs $R<\delta^{1/3}$ split all airtight. |
| 9 | **Corollary 9** (A growing count of fitted observations) | `co:grow` (`paper/tracking.tex:327`) | PASS | PASS | $\eta=W^{-b}$, $P=O(\eta^{-6})=O(W^{6b})$, $S=c_1\log W$ satisfy $P^{D_0}(1+S)=o(W)$ ($6bD_0<1$) and $e^{CS}\eta^{1/16}=o(1)$ ($Cc_1<b/16$), yielding $\lfloor c\log W\rfloor$ peak-to-trough cycles with fitted gap $\ge c'\delta$. |
| 10 | **Lemma 10** (Two visits to small balls) | `le:visits` (`paper/tracking.tex:355`) | PASS | PASS | Log-Lipschitz acceleration on pieces of length $c/\sqrt{\log(2/\lambda)}$, absorption of $\ddot z$ into $Cr/(t-s)$, visiting measure $Cr^3\min(1,(r/(t-s))^3)$, Schur test $L^2_z\to L^2_t$, dyadic shells, and countable rational path supremum all airtight (sharp loss $(\log(2/\lambda))^{5/4}\le\log^2(2/\lambda)$). |
| 11 | **Corollary 11** (Every support label) | `co:box` (`paper/tracking.tex:403`) | PASS | PASS | Stopping time at enlarged ceiling, $\rho=\delta^{1/4}$, material identity $\mathcal T_fb=-pD(A-\delta V)+\delta\nabla A\cdot\nabla_vq^\rho-\delta^2\partial_\tau q^\rho$ (exact signs), $\|b\|_2+\|\mathcal T_fb\|_2\le C\delta^{1+c_2}$, omitted field $B\delta\rho^{2/3}$, and trajectory energy variation $o(1)$ confine full support through $S/\delta$. |
| 12 | **Proposition 12** (A decreasing quadrupole norm) | `pr:shape` (`paper/shape.tex:7`) | PASS (ES-6) | PASS (ES-6) | Symbolic & 2-patch Lagrangian PDE verification: azimuthal order 2 of $[[a_0,\mathcal Ca_0],\mathcal Ca_0]$ is $-16b_2h_1^2J^{-2}\omega_3^2Q_2$, ratio $1/7$, second derivative $-\frac{32}{7}\|Q_2\|_2^2(\int b_2d\nu)(\int b_2h_1^2J^{-2}d\nu)<0$ (matches PDE simulation to $1.0\times 10^{-7}$). Pure degree-2 launch via Thm 6 without dynamic mode exclusion. |
| 13 | **Lemma 13** (Incidence of radial directions) | `le:incidence` (`paper/radiation.tex:57`) | PASS (LRG-4, ES-10) | PASS (LRG-4, ES-10) | Radial chart $P,\Gamma>0$ and strictly decreasing $B''=U_*'/(2r)+2\pi\rho_*>0$ verified on $n=7/2$ polytrope; torque identity, $\mathbb S^2$ geometric incidence proof, and quadrupole example $-2e_3n_3^2w_3/R$ + primitive verified symbolically (exact 0 diff). `LRG-4`: Abel inversion omits explicit citation of evenness of $V=\mathcal Va$ and $v(r)=o(r)$ near $r=0$. |
| 14 | **Proposition 14** (No finite-measure second coefficient) | `pr:nosecond` (`paper/radiation.tex:122`) | PASS | PASS | 2nd-order equation $D(q_2+pV_2)+\partial_\tau q+\{q,V\}=0$ (exact signs), $pV_2$ $o(h)$ via absolute continuity, torque $\ge ch$, total variation $|q_2|(I\times A_h)\ge c>0$ across disjoint dyadic shells, and $L^2\ge c/h$ all airtight. |
| 15 | **Theorem 15** (Phase accuracy on sliding intervals) | `th:radphase` (`paper/radiation.tex:168`) | PASS (LRG-5, ES-9, ES-11) | PASS (LRG-5, ES-9, ES-11) | Weak equation `(5.5)`, velocity reversal $e(x,-v)=-e(x,v)$, Hardy/angular lift bounds `(5.6)`, outer $L^1$ bound $C\delta h^{4/3}$ (true scaling $O(\delta h^2\log(1/h))$), $L^2$ bound $c\delta^2\min(T,\delta^{-1/2})$ `(5.4)`, localized $A_{\sqrt\delta}$ bound, $L^1$ bound $c\delta^2\log T$ `(5.3)` via $L^6$ inner gradient + $m_h^{2/3}$ interpolation, sliding $L^2$ convergence, and $o(\delta^{-3/2})$ budget cap all airtight. `LRG-5` in follow-up "Phase derivatives" paragraph. |
| 16 | **Proposition 16** (Transport in the radial layer) | `pr:layer` (`paper/radiation.tex:319`) | PASS (ES-8) | PASS (ES-8) | Scaled $h=\sqrt\delta$ weak limit, seam $\partial_s m=0$ forcing $m$ even in $e$, eq. `(5.7)` signs, and $T^*\mathbb{RP}^2$ Hamiltonian $\mathcal K_E=\frac{\Gamma}{2P}|Y|^2+W(E,e)$ with $Y=e\times\pi$ yielding exact $\dot e=(\Gamma/P)(Y\times e)$, $\dot Y=-e\times\nabla_e W$ all verified symbolically (exact 0 diff) and numerically. |

**Labeled Equations `(1.1)`–`(5.7)`:** All **30/30** labeled equations were independently checked for signs, normalization constants ($4\pi, 8\pi^2, 5/4, 35, 3, -32/7, 1/7, 2$), and exponents: **30/30 EXACT**.

---

## 3. Complete Catalog of Findings

### Local Rigor Gaps (LRG — 5; all cleanly repairable, 0 break any theorem)

1. **`LRG-1` (`paper/main.tex:160`, Prop. 1 proof):** "This argument also holds in distributions" does not specify a weak-solution class for the nonlinear PDE `(1.2)`. For an arbitrary distribution $a$, $[a,\mathcal Ca]$ is undefined; even in `(2.8)`, an even atomic measure $\delta_{n_i}+\delta_{-n_i}$ puts positive mass on the antipodal set where the self-force kernel is singular. *Repair:* Specify the weak class (e.g., $\mathcal Ca\in C^1_\omega$ or integrable weak solutions of `(2.8)`).
2. **`LRG-2` (`paper/main.tex:172-182`, Lemma 2 statement):** Statement omits two quantifiers required by its own proof (and Corollary 9): (i) uniformity of the small-$\delta$ threshold over $V_1,V_2$ in the compact family and uniform $o_{\mathcal H}(\delta)$ remainders; (ii) positive Lebesgue measure / positive length of the disjoint fixed slow windows.
3. **`LRG-3` (`paper/reduced.tex:308, 405-407`, Thm. 4):** Claims "fixed positive fitted contrast in slow force", while Section 1 defines "fitted" modulo translations and rotations ($\mathcal D$) and Theorem 3 only establishes separation modulo rotations. The claim modulo full rigid motions is true (nonzero $V_{\rm at}\in\mathcal H_{\rm even}$ cannot be periodic and translates weakly to $0$ as $|a|\to\infty$), so adding two lines (or clarifying rotational fit in slow force) closes it completely.
4. **`LRG-4` (`paper/radiation.tex:75-81`, Lemma 13 proof):** Abel inversion does not explicitly cite evenness of $V=\mathcal Va$ from `(1.1)` (essential because odd spherical harmonics have $W\equiv 0$ identically since $\xi_E(1-s)=-\xi_E(s)$) or $v(r)=o(r)$ for even $\ell\ge 2$ ($V\in C^1$) ensuring continuity of $v/U_*'$ at $u=U_*(0)$ for Fubini.
5. **`LRG-5` (`paper/radiation.tex:279-280, 290-291`, §5.2 "Phase derivatives"):** Claims the bound holds "pointwise in time on $I$" while line 290 shrinks $I$ again. *Repair:* Fix $I$ small enough once for both Lemma 13 and this estimate, or invoke compactness of $I$ since Lemma 13 ensures $H(\tau,E,\cdot)$ is nonconstant on $K_E$ for every $\tau\in I$.

### Formal Slips (FS — 2 Blind TeX + 1 Phase B Packaging = 3 Total)

1. **`FS-1` (`paper/tracking.tex:50` vs. `95-96, 310`):** Summary after `(4.2)` states time-Hölder bounds only for "the undifferentiated terms, including $\dot a,\dot V$", understating what §4.1 already proves (`tracking.tex:95-96` gives $C^{1/3}_\tau$ for $D_{\alpha,\omega}a$ and $\|\dot V\|_{C^{1,\gamma}}\le B$ gives time-Lipschitz $\nabla_x V$) and what §4.4 uses in $F$.
2. **`FS-2` (`paper/tracking.tex:240-246, 275-284`):** Section 4.3 implicitly quantifies uniformly over all small $r>0$ with a fixed Hölder exponent $\gamma>0$, and differentiating $\zeta_k(\alpha)/(ik\cdot y(\alpha))$ uses $y\in C^1(\Omega_{r/2})$ (true for $f_*=a_*(e_c-E)_+^2$ since $U_*\in C^{5,1/2}$), whereas `main.tex:60` states only "bi-Lipschitz".
3. **`FS-3` [Phase B Packaging] (`verify/replay.py:110` + `milestone.json`):** `milestone.json` stores hardcoded absolute paths from the original workspace (`.../recurrence/frontier_c_vrr_nekhoroshev_persistence/...`), and `verify/replay.py:110` calls `Path(entry["path"]).relative_to(ROOT)`, causing verbatim `sh verify/reproduce.sh --with-inputs` to raise `ValueError` (exit code 1) on any relocated isolated copy. (`verify/AUDIT.md:23` explicitly notes "Paths identify the original isolated workspace"; storing relative paths in `milestone.json` or adding a `--origin-root` option in `replay.py` would enable verbatim out-of-place replay.)

### Expository Slips (ES — 11; all from Phase A Blind TeX audit)

- **`ES-1` (`main.tex:109, 130`):** Unspecified domain for $\mathcal V$ on line 109; "spatial integral against $a$" on line 130 where $d\lambda$ integrates over action-normal space.
- **`ES-2` (`reduced.tex:118-135`):** Proof of `(2.4)` omits explicitly noting that the nonlocal $O(L^{-3})$ term of $B_\ell$ paired with $\|v_i^0\|_\ell\|v_j^0\|_\ell=O(\epsilon^{-1}L^{-2}\log(2L))$ is the dominant $O(\epsilon^{-1}L^{-5}\log(2L))$ contribution.
- **`ES-3` (`reduced.tex:270`):** Non-optimal cutoff $L=1/\sin\theta$ (true crossover $L=1/\sin^2\theta$); inequality valid as stated.
- **`ES-4` (`reduced.tex:365-368`):** Passing $N\to\infty$ in `(3.3)` implicitly uses $SO(3)$-equivariance and $p\ge p_{\min}>0$ on the compact interior patches.
- **`ES-5` (`tracking.tex:183-186`):** Compressed contradiction IVT stopping wording in Lemma 8's ordinary bound.
- **`ES-6` (`shape.tex:8`):** Indefinite article "For a smooth initial mean of degree two there is..." could be misread universally rather than existentially.
- **`ES-7` (`main.tex:221`):** Notation collision: "now with $P$ fixed" (Theorem 6's $C^2$ bound) directly follows Section 5 where $P=P_r$ is the radial period.
- **`ES-8` (`radiation.tex:319-325`):** Proposition 16 implicitly inherits from Section 5.2 that $g=(f-f_*)/\delta$, $V_g=U_g$ solves exact Vlasov–Poisson.
- **`ES-9` (`radiation.tex:301`):** "through physical time $T_{\rm end}$ and including $I$" mixes physical time $T_{\rm end}$ and slow interval $I$ (should read "including $\delta^{-1}I$").
- **`ES-10` (`radiation.tex:88, 112-113`):** Line 88 says planar IBP tests "the negative of" $(e\times\nabla_e W)\cdot\nabla_Y H$, while line 112–113 calls $-2e_3n_3^2w_3/R=+(e\times\nabla_e W)\cdot\nabla_Y H$ "the tested expression".
- **`ES-11` (`radiation.tex:164`):** "zero angular mean" vs `main.tex:181` "zero mass" (stronger hypothesis, valid as stated).

---

## 4. Independent Blind Python Verification Summary (Phase A)

All blind scripts were authored directly from `paper/*.tex` and executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir) **prior to unblinding**:

1. **[blind_check_spin.py](scripts/blind_check_spin.py) ([log](logs/blind_check_spin.log)):**
   - **Polytrope $n=7/2$ radial chart (§5.1):** Numerically solved Lane–Emden ($R_*=9.5358053442$, $M_*=1.8905570934$, $e_c=-0.1982587758$); verified $B''(y)=U_*'/(2r)+2\pi\rho_*>0$ strictly decreasing (FD max err $6.0\times 10^{-8}$), $P$ & $\Delta\phi=\pi+J\Gamma$ ($\Gamma\approx 0.59871>0$) matching direct orbit integration to $4.4\times 10^{-12}$ and $10^{-14}$, and $2\Omega_\phi-\Omega_r=2J\Gamma/P$ to $10^{-16}$.
   - **3-spin ODE & $T'(0)>0$ (Thm. 3):** Computed free pair kernels $W_{ij}^{\rm free}$ for $(1,20,400)$ by both quadrature and $\ell\le 24$ Legendre sum (agreement $\le 2.4\times 10^{-16}$); verified $a_{ij}>0$, $b_{ij}/a_{ij}\in\{0.0982, 0.0982, 0.000249\}$, pointwise ratio $\le 0.3418 < 0.5335 = 35(0.1)^2/(0.9)^4 < 1 < 3$. Integrated full 9-coordinate 3D spin ODE and reduced ODE `(2.6)`: $|T_{3D}-T_{\rm red}|/T\le 5\times 10^{-13}$, total spin drift $\le 6\times 10^{-15}$, all three $x^2,y^2,z^2$ strictly nonconstant, and $(T(h)-T(0))/h$ matching `(2.7)`'s analytical $T'(0)>0$ to $4.45\times 10^{-7}$ (full kernel) and $9.31\times 10^{-7}$ (degree-2 only) at $r_0=10^{-3}$.
   - **Negative controls:** 2-spin ODE preserves $n_1\cdot n_2$ to $0.000$; artificial $b_j=10a_j>3a_j$ yields $T'(0)=-2.418399<0$ matched to $2.26\times 10^{-6}$.
2. **[blind_check_shape_and_rad.py](scripts/blind_check_shape_and_rad.py) ([log](logs/blind_check_shape_and_rad.log)):**
   - **SymPy exact algebra:** Prop. 1 parity `[Q1,Q2](-w)+[Q1,Q2](w)=0`; Prop. 12 azimuthal order 2 of `[[a0,Ca0],Ca0]` equals $-16b_2h_1^2J^{-2}\omega_3^2Q_2$ (diff `0`), only $m=0,2,4$ modes present, ratio $\int\omega_3^2Q_2^2/\|Q_2\|_2^2=1/7$ exact. Direct 2-patch Lagrangian continuum VRR PDE simulation matches Prop. 12's $-\frac{32}{7}$ formula to $9.97\times 10^{-8}$.
   - **SymPy exact §5.1 & §5.3 checks:** Quadrupole incidence $(e\times\nabla_e W)\cdot\nabla_Y H = -2e_3n_3^2w_3/R$ and its primitive (both diff `0`); torque identity $(\nabla_v(L\cdot b_Y))\cdot\nabla V=(x\times\nabla V)\cdot b_Y$ (diff `0`); Prop. 16 canonical Hamilton equations for $\mathcal K_E=\frac{\Gamma}{2P}|Y|^2+W(E,e)$ on $T^*\mathbb S^2$ with $Y=e\times\pi$ identically equal $\dot e=(\Gamma/P)(Y\times e)$ and $\dot Y=-e\times\nabla_e W$ (diff `[0,0,0]`).
   - Exact closed-form evaluation of $\sup_y\int_{A_h}|x-y|^{-1}\,dz$ confirms scaling $O(h^2\log(1/h))\ll O(h^{4/3})$.
3. **[blind_check_polytrope_incidence.py](scripts/blind_check_polytrope_incidence.py) ([log](logs/blind_check_polytrope_incidence.log)):**
   - Verified $W_{\rm rad}(E)=2.336880>0$ and strictly positive direct & IBP incidence torque integrals on the $n=7/2$ polytrope, with spherical negative control $=0.000$.
   - Verified Lemma 8 Casimir convex completion remainder $\int|\text{rem}|/\delta^3\to 0.7324$ and $\|(f^w-f_*)/\delta-q\|_2/\delta\to 1.6900$ across the stellar boundary.
   - Integrated Prop. 16 layer ODE: $|e|-1$ err $2.4\times 10^{-13}$, $e\cdot Y$ err $2.2\times 10^{-14}$, $\mathcal K_E$ err $4.6\times 10^{-13}$, $\operatorname{ptp}(|Y|^2)=2.8247\le 2P\operatorname{osc}(W)/\Gamma=4.0$, and $\operatorname{ptp}(H(Y/|Y|))=0.1025>0$ confirming outer $H(n)$ is not steady in the layer.

---

## 5. Blind-vs.-Unblinded Diff (Phase A vs. Phase B)

- **Frozen Blind Reference:** [blind/BLIND_VERDICTS.md](blind/BLIND_VERDICTS.md) (`SHA-256 = f3e65abf6b0e1ad8ba92a6f337490a3c3f6a8e2414092e4b82b774ea76eba00e`, `chmod a-w`, frozen at `2026-12-20T05:27:15Z` prior to opening any non-TeX file).
- **Mathematical Diff:** **ZERO changes.** None of the 16 result verdicts, 30 equation verdicts, or 18 blind TeX findings (`0 F / 0 SG / 5 LRG / 2 FS / 11 ES`) changed after unblinding `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `diagnostics/*`, and `verify/*`.
- **Cross-check with Package Diagnostics:** Both `diagnostics/exact.py` and `diagnostics/numeric.py` independently test the same core identities (3-spin brackets, $3500/6561$ bound, $T'(0)$ twist, quadrupole incidence $-2e_3n_3^2w_3/R$ and $4/315$ mean square, rank-1 static polarization identity, $-32/7$ curvature, and two-visit majorant $<3/2$) together with strong negative controls; zero discrepancies or circular proof dependencies were found.
- **New Phase B Finding (`+1 FS` in Packaging):** Added `FS-3` documenting that `milestone.json` absolute workspace paths break verbatim out-of-place execution of `sh verify/reproduce.sh --with-inputs` at `verify/replay.py:110`.
- **Rung 7 Overclaiming Check:** **ZERO overclaiming.** `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `paper/main.tex` uniformly and explicitly state that Rung 7, all-future box confinement, fixed-orbit infinite recurrence, exponential/arbitrary-power Nekhoroshev persistence, smooth invariant tori, outer layer matching, and net radiative energy flux sign all remain open; `milestone.json` is `"unfiled": true` with `"review": {"status": "pending"}`.

---

## 6. Isolated Replay & Verification Summary

- **Replay Environment ([logs/tool_versions.log](logs/tool_versions.log)):** `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, Poppler `26.02.0` (`pdfinfo`, `pdftoppm`), `Python 3.10.14` (single-threaded, `TMPDIR` inside audit dir).
- **Mirror Setup:** Copied target (`frontier_c_vrr_nekhoroshev_persistence/`) and all 24 read-only sibling inputs listed in `verify/INPUTS.sha256` (`angle_time`, `frontier_c_nonradial_3d_echo_and_modulation`, `frontier_c_smooth_target_3d_beats_past_delta2`, `frontier_c_superpolynomial_3d_beats`) into `replay/` preserving exact relative paths.
- **Verbatim Run ([logs/replay_verbatim.log](logs/replay_verbatim.log)):** Exited code 1 at `verify/replay.py:110` solely due to `FS-3` (relocated path vs hardcoded original workspace path in `milestone.json`).
- **Full 8-Stage Isolated Replay ([scripts/isolated_replay_runner.py](scripts/isolated_replay_runner.py), [logs/isolated_replay.log](logs/isolated_replay.log)):** Executed on the unmodified relocated copy without altering any file in the copied package:
  1. `internal_controls()` (malformed manifest rejection): **PASS**
  2. `closed()` (`PACKAGE.sha256`, 20 files + manifest, 0 stray files/dirs/symlinks): **PASS**
  3. `milestone.json` receipt (19/19 evidence SHA-256 digests match `PACKAGE.sha256` relative to original workspace root; `unfiled=True`, `review.status=pending`): **PASS**
  4. `verify/INPUTS.sha256` (24/24 pinned sibling inputs verified) + Contract line 3 verbatim in `STATUS.md` and `HANDOFF.md`: **PASS**
  5. `diagnostics/exact.py` and `diagnostics/numeric.py` (`python3 -I -B -W error`) byte-identical to `verify/exact.log` and `verify/numeric.log`: **PASS**
  6. `verify/replay.py` `rebuild()` (two fresh 3-pass `pdflatex` builds via `verify/build.sh`, stable `.aux`, Poppler 22 rendered pages & margin checks, byte-identical to `paper/main.pdf` and `verify/build.log`): **PASS**
  7. Independent fresh `verify/build.sh` + POSIX `cmp` directly against READ-ONLY target `paper/main.pdf` (`SHA-256 = 46bcd686d44a6df6d87780980b82b5b82dfcffbb07f2751f36bd65ae4fe9132f`): **PASS (byte-identical, 0 final TeX warnings / overfull / underfull / missing glyphs / undefined references)**
  8. Post-cleanup `closed()` and `INPUTS.sha256` invariance: **PASS**

---

## 7. UTC Timeline & Strict Isolation / Hash Invariance Confirmation

```text
2026-12-20T05:01:47Z START_PIN
2026-12-20T05:03:34Z PHASE_A_START
2026-12-20T05:27:15Z PHASE_A_BLIND_FREEZE
2026-12-20T05:27:21Z PHASE_B_UNBLIND_START
2026-12-20T05:34:06Z PHASE_B_REPLAY_PREP
2026-12-20T05:34:36Z PHASE_B_REPLAY_DONE
2026-12-20T05:35:04Z END_PIN
```

- **Target SHA-256 Invariance:** `diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` → **0 differences (`21/21` files 100% identical)**.
- **Target Stat Invariance (mode, size, mtime, path):** `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` → **0 differences (`21/21` files 100% identical)**.
- **Blind Freeze Integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` → **7/7 OK** (`blind/BLIND_VERDICTS.md` + 3 blind Python scripts + 3 blind logs).
- **Strict Isolation Compliance:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` pinned inside audit dir, zero shell here-docs used); target directory and all sibling directories remained strictly read-only; no shared registry or handoff touched.

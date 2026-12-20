# Independent Blind Hostile Cross-Model Audit: Frontier C · `17A`

**Target Package:** `recurrence/frontier_c_infinite_echo_train_cneg/`
**Manuscript:** *A countable train of stellar echoes and the cost of recurrence* (`paper/main.tex`, `paper/transfer.tex`, `paper/echo.tex`, 16 pp.)
**Producer Audited:** Codex (Frontier C `17A`, 19 December 2026)
**Independent Auditor:** Gemini (3rd independent model family, strictly blind in Phase A)
**Audit Directory:** `recurrence/independent_audit_frontier_c_17a_echo_train_gemini_20261220/`
**Audit Date (UTC):** 2026-12-20

---

## 1. Executive Verdict & Severity Counts (Blind vs. Final)

**Final Verdict: PASS (CONDITIONAL ON DISCLOSED PROVISIONAL COMPANION INPUTS) — REPRODUCIBILITY & ISOLATION VERIFIED.**

Across a strictly blind, line-by-line hostile mathematical audit of all 1,315 lines of `paper/*.tex` (conducted across three independent blind passes plus eight fresh single-threaded Python symbolic/numerical verification scripts on the exact $k=2$ / $n=7/2$ Lane–Emden star) followed by an unblinded metadata review and an isolated `sh verify/reproduce.sh --with-inputs` replay:

- **Zero Fatal (F) defects** and **Zero Serious Gaps (SG)** were found in any theorem, proposition, lemma, or labeled equation.
- Every core mechanism targeted for adversarial breaking — **Proposition 2**, **Lemma 3** (passage through $E=0$), **Theorem 4** (squared 2-variation bound & ordered disjoint interval quantifiers), **Theorem 5** (virial lower bound $\sqrt{D_*^2+2q^2}-D_*$), and **Theorem 6** (reverse-temporal-order $2\to 3\to 4$ coupling, sharp 6D $C^1$ series cost $\le C a^{1/5}$, uniform all-future compact phase box, and divergent excess ratio $\sup_{I_n}\|A(t)\|_{\mathcal H}/(b_n L_n^{1+\delta})\to\infty$) — held up to every sign, factor of $2$, Fourier convention, Abel constant, and exponent inequality.
- **Five minor Local Rigor Gaps (LRG-1 through LRG-5)** were identified strictly blind in Phase A (none noted in `verify/AUDIT.md`). Each is locally repairable in 1–2 sentences without affecting any statement's truth or proof architecture.
- **Zero Rung 7 overclaiming** across the manuscript, compiled PDF, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md`.
- **Isolated replay passed completely**: 16/16 package hashes, 15/15 evidence bindings, 20/20 read-only input hashes, verbatim Contract line 3, all 13 paired diagnostic + `REJECT` controls, 0 TeX warnings/bad boxes/missing characters, 16-page raster/trim checks, and **byte-identical PDF** via `cmp` (`544da2bc3ae1d68cd6da69d8150664bb0547116c0741a41b88c3e8dda2967ed3`).
- **100% Target Read-Only Invariance**: START and END SHA-256 digests and `stat` records (size, mtime, mode) match byte-for-byte across all 17 target files.

### Explicit Severity Counts

| Code | Severity Definition | Phase A (Blind) | Phase B (Final) | Diff (Final − Blind) | Item IDs |
|---|---|---:|---:|---:|---|
| **F** | Fatal (mathematical falsehood / unrepairable proof failure) | **0** | **0** | `0` | — |
| **SG** | Serious Gap (substantial unproved claim needing major new argument) | **0** | **0** | `0` | — |
| **LRG** | Local Rigor Gap (minor missing hypothesis / quantifier / compressed step, locally repairable) | **5** | **5** | `0` | `LRG-1`, `LRG-2`, `LRG-3`, `LRG-4`, `LRG-5` |
| **FS** | Framing / Scope (conditional dependency disclosure; **0** Rung 7 overclaiming) | **1** | **1** | `0` | `FS-1` |
| **ES** | Editorial / Style (wording, implicit notation, or conservative bound polish) | **3** | **3** | `0` | `ES-1`, `ES-2`, `ES-3` |

---

## 2. Adversarial Stress-Test Summary on Core Targets

### (a) Proposition 2 (`prop:labels`) & Theorem 4 (`thm:reset`, `(2.5)`) — Squared 2-Variation Bound & Quantifiers
- **Proposition 2 (unused-label field bound):** Both regimes verified airtight. Under a common future box, volume preservation of $\Psi_t$ + bounded velocity fibers give $\|F_{g_N\circ\Psi_t^{-1}}\|_2 \le C d_N$. On a strict interior patch of $f_*>0$ (without assuming a box), $|g_N|\le C d_N f_{\rm in}$ is preserved by $\Psi_t$, positivity of the Newton kernel gives $\|F_{g_N\circ\Psi_t^{-1}}\|_2 \le C d_N \|F_f(t)\|_2$, and velocity splitting + interpolation ($\|\rho\|_{5/3}\lesssim\|f\|_\infty^{2/5}K^{3/5}$, $\theta = 5/12 \implies \|\rho\|_{6/5}^2 \lesssim K^{1/2}$) with energy conservation $K/2 - \|F_f\|_2^2/(8\pi) = \mathscr E$ uniformly bounds $\|F_f(t)\|_2$.
- **Lemma 3 (`lem:obs`, `(2.1)`–`(2.2)`) through escape energy $E=0$:** Every divided-difference identity for $P(s)=2sU_*(\sqrt{s})$ ($P'<0$, $2P''=4\pi\rho_*+m_*/r^3>0$, $P'''<0$ including $r=0$ and across $r=R_*$ where $\rho_*\in C^{3,1/2}$), the exact period integral $\frac{2\pi}{\Omega}=\int_0^\pi P[a,c,a+(c-a)\sin^2(\gamma/2)]^{-1/2}\,d\gamma$, the escape exponents (`(2.2)`: $\Omega\asymp c^{-3/4}$, $-\Omega_c\gtrsim c^{-7/4}$, $|J|\lesssim c^{-3/2}$), orbital coefficient bounds $C_R\Omega a^{-1/4}\|Z\|_{\mathcal H_R}$, the coarea multiplier sum $\sum_{|m|\gtrsim|\xi|,m\ne 0}|m|^{-1}|\xi/m|^{2/3}=O(1)$, the $E\ge 0$ uniform residence bound, the zero-derivative extension of $\mathcal K(t)$ outside $R>R_*$, time differentiation with endpoint term $\mathcal K(t)V(0)$, and Duhamel + velocity reflection were verified analytically and numerically on the exact $n=7/2$ Lane–Emden star (with minor compression `LRG-2` on $E\ge 0$ radial current).
- **Theorem 4 (`(2.5)`) exact interval disjointness quantifiers:**
  - Static gap $1-\mathcal M$ transfers identically to $\mathcal H_R$ (independently computed numerically on the $k=2$ star: fluid $\|K_0\|\approx 3.500>1$ vs. kinetic $\|\mathcal M\|\approx 0.5877<1$, confirming the Antonov static gap $\approx 0.4123$).
  - Mild equations `(2.3)`–`(2.4)` hold through $E=0$ with zero boundary flux because $\Pi S(\tau)=\Pi$ on both $\{E<0\}$ and $\{E\ge 0\}$.
  - Greedy grouping of ordered endpoints $t_1<s_1<\dots<t_n<s_n$ produces $G\le 1+V_2(B;I)^2/(\gamma d)^2$ groups. Because pairs are **ordered and disjoint** ($t_i<s_i<t_{i+1}$), $t_i$ and $s_i$ are consecutive in the sorted list of $2n$ endpoints, so each group boundary cuts **at most one** pair ($\le G-1$ straddling pairs total). Adversarial counterexample (`blind_adversarial_models.py`): dropping disjointness to nested pairs $t_1<\dots<t_n<s_n<\dots<s_1$ breaks `(2.5)` immediately ($V_2^2=d^2$ yet $n$ arbitrary), proving the ordered-disjoint quantifier is sharp and necessary.
  - Freezing $B$ at group start costs $\le d/4$ per endpoint; Lemma 1 + conserved total mass equates the full fitted force gap $\sqrt{4\pi}\,d$ to $\sqrt{4\pi}\|A(t_i)-A(s_i)\|_{\mathcal H_R}$ even without assuming $\int f=\int f_*$; separated observation counts $\le 16 C K^2/d^2$ non-straddling pairs per group, yielding `(2.5)`. Minor quantifier slip: `LRG-3` ($I$ should be restricted to $I\subset[0,\infty)$ since the all-future box controls $t\ge 0$).

### (b) Theorem 5 (`thm:virial`, `(2.6)`–`(2.7)`) — Virial Non-Decay Lower Bound $\sqrt{D_*^2+2q^2}-D_*$
- **Energy shift:** Because $\mathscr E(f)=\frac{1}{2}\int|v|^2 f\,dz-\frac{1}{2}\|U_f\|_{\mathcal H}^2$ and $-(U_*,U_h)_{\mathcal H}=+\int U_* h\,dz$, expanding around $f_*$ gives $\mathscr E(f_*+h)=\mathscr E(f_*)+\int E h\,dz-\frac{1}{2}q^2$. The hypothesis that all $h_i$ are supported on a **fixed negative energy band** is load-bearing and present: on $E<0$, $\Pi$ is the orbit average, so $\Pi h_i=0 \implies \int E h_i\,dz=0 \implies \mathscr E(f)=\mathscr E(f_*)-q^2/2$.
- **Virial identity:** Symmetrizing the Newton force yields $-2\int(x\cdot\nabla U)\rho\,dx = -\|U\|_{\mathcal H}^2$, hence $I''=2\int|v|^2 f\,dz-\|U\|_{\mathcal H}^2=4\mathscr E(f)+\|U\|_{\mathcal H}^2=\|U\|_{\mathcal H}^2-(D_*^2+2q^2)=\|U\|_{\mathcal H}^2-B_q^2$ (with $4\mathscr E(f_*)=-D_*^2$ verified numerically to $1.07\times 10^{-11}$ on the $k=2$ Lane–Emden star). Every factor of $2$ in $B_q=\sqrt{D_*^2+2q^2}$ and $d_q=B_q-D_*$ is exact.
- **Box-free dyadic hitting $[T,2^m T]$, linear subtraction under (R), and future-box average `(2.7)`:** All verified exact, including the $c/2$ gap via IVT (valid for all $c>0$, including $c\ge 2B_q$) and the converse energy identity $\int E(f(0)-f_*)\,dz=\frac{1}{2}\|U(0)-U_*\|_{\mathcal H}^2$. Minor local compression `LRG-1` in the post-Theorem-5 $q>0$ remark.

### (c) Theorem 6 (`thm:etrain`, `(3.1)`–`(3.4)`), Lemma 7 (`lem:eshort`), Proposition 8 (`prop:eprep`), & Sections 3.3–3.4
- **Lemma 7 (`(3.5)`–`(3.7)`):** Turn-derivative identity $E_\ell|_x-\frac{1}{2R^2}=-(\partial_\ell\Omega|_{r,w})/\Omega_E\ne 0$ verified analytically and numerically to $1.8\times 10^{-7}$ on the exact $k=2$ star; analyticity of $J_0(y)$, divided-difference sublevel bound $\delta^{1/N}$, short-delay tangential vector field $V=\partial_x+c_1\partial_\theta+c_2\partial_\ell$ ($\det=J_0(qx)$, $VR_0=VR_q=0$), all exponents ($2\beta-1/(16N)=-4.25\beta<-2\beta$, $-1+5\beta+3/8\le -0.575<-2\beta$), and long-delay concavity ($s^\sigma-u_0^\sigma\ge\sigma s^{\beta/2}$) verified for all $N\ge 1$. Minor wording slip `LRG-5` ("smooth tests" $\to$ "smooth inputs and tests").
- **Proposition 8 (`(3.8)`–`(3.10)`), single compact phase box, and $C^1$ series cost $\le C a^{1/5}$:**
  - Direct packet summation establishes $|G|_{1,\infty}\le Ca$ with no polynomial loss; velocity reflection yields the exact sign of $\mathcal K^-$ in `(3.9)`.
  - Bootstrap exponents ($\nu=4/5$, $\|h\|_2\lesssim ae^{-9t^\sigma/10}$, ball estimate $\|U_h'\|_\infty\lesssim\|h\|_\infty^{1/3}\|h\|_2^{2/3}\implies\|A'\|_\infty\lesssim(1+K^{1/3})ae^{-13t^\sigma/15}$ with $13/15>4/5$) close cleanly with uniform energy slack, confining every prepared solution for all $t\ge 0$ and all small $a$ inside **one fixed negative energy band** $\{E\le e_1<0\}$, hence inside **one common compact phase box**.
  - Radial force gains $\|\nabla U_\rho\|_{W^{j+1,\infty}}\lesssim\|\rho\|_{W^{j,\infty}}$ ($j=0,1$, no Calderón–Zygmund log loss), Alekseev–Gröbner variation of constants, and $W_T\in W^{2,\infty}$ give uniform $W^{2,\infty}(\mathbb R^6)$ bounds on $f=\varphi(W_T)$ ($\varphi\in C^{1,1}$), $\|f(0)-f_*\|_{C^1}\le Ca$, and connected positivity via regular level set $\{E=e_c\}$.
  - Two-limit comparison closes in $|\cdot|_{1/2,\infty}$ ($4/5+1/3=17/15>1/2$), yielding $\|\delta f_n\|_{L^2(\mathbb R^6)}\le C a e^{-L_n^\sigma/2}$. In 6D, mollification at scale $\varepsilon$ gives $\|\nabla\eta_\varepsilon\|_{L^2(\mathbb R^6)}=C\varepsilon^{-4}$, balancing $\varepsilon=d\varepsilon^{-4}\implies\varepsilon=d^{1/5}$ (sharp on $u_s(z)=s^2 e^{-|z|^2/(2s^2)}$ in $\mathbb R^6$!). Summing gives $\sum_{n\ge 1}\|\delta f_n\|_{C^1}\le Ca + Ca^{1/5}\sum_{n\ge 2}e^{-L_n^\sigma/10}\le C'a^{1/5}$ (because the $O(a)$ free-boundary shift leaves $\|f_n(0)-f_*\|_{W^{2,\infty}}=O(1)$ rather than $O(a)$, making the $a^{1/5}$ interpolation genuinely required and sharp).
- **Reverse-temporal-order $2\to 3\to 4$ coupling & divergent excess ratio (`(3.11)`–`(3.16)`):**
  - Explicit orbital representative $r T_j'(r)=-\sin(j\theta(r))/(\pi j r)$ verified to $10^{-6}$ on the $k=2$ star; Abel inversion yields smooth Volterra kernel with diagonal $\frac{\pi}{2}k_j(v_1,v_1)\ne 0$ (verified to $4.4\times 10^{-16}$), giving injectivity of $(T^{[j]})^*$ and Fredholm finite-dimensional kernel avoided by real positive Gevrey amplitudes $U$ ($W_2,\Lambda_3,\Lambda_4\ne 0$).
  - Exact transpose $\mathcal K(q)^{\rm tr}V = U_{pS(-q)DV}$, annular $H^1$ gain, smoothing scale $h_1=L^{-\beta/40}$, tail factor $r_0 h_1=L^{9\beta/40}$, and $H^{3/4}$ interpolation error $h_1^{1/14}=L^{-\beta/560}\ll L^{-\delta}$ ($\delta=\beta/1000$) all exact.
  - All signs, complex conjugates, and factors of $2$ across `(3.11)`, $F$, $\Psi$, and `(3.15)` match identically (verified to $<10^{-12}$ in `blind_adversarial_models.py` and to $O(1/L)$ in direct finite-difference Kepler simulation `sub2_verify_coupling.py`):
    - At $j=3$ ($k=1,l=2,\tau_3=2L/3$): $\frac{kl}{2}=1$ and $s/L\to 1 \implies \langle Y_n,F\rangle \to \langle\Lambda_3,\Psi\rangle=\langle W_3,F\rangle=\langle\Lambda_4,\psi Z\rangle\ne 0$.
    - At $j=4$ ($k=1,l=3,\tau_4=L/2$): $\frac{kl}{2}=\frac{3}{2}$ and $s/L\to\frac{2}{3}$ ($\frac{3}{2}\cdot\frac{2}{3}=1$) $\implies \langle Y_n,F\rangle \to 0$, contradicting $\langle W_3,F\rangle\ne 0$.
  - Every non-resonant mode $(j,k,i)$ verified, including $L_n=8^n$ ($k=2$ at $j=3$: $s+2L_i\le 7L/4$, gap $L/4$) and the critical $j=4,k=2$ resonance at $s=L-L_i$ (split at $L_i\le r_0$, where $|s-(L-L_i)|\le r_0\implies s\ge L-2r_0$ lies in the $O(b)$ suffix `(3.12)`, vs. $r_0<L_i<L$, where $b_i\le a e^{-r_0^\sigma}$ kills any polynomial loss).
  - Terminal linear response $\|A_{\rm lin}\|_{L^\infty([t_0,\infty);\mathcal H)}=O(b_n)$ and Lemma 1 give the divergent excess ratio $\sup_{I_n}\|A(t)\|_{\mathcal H}/(b_n L_n^{1+\delta})\to\infty$ and vanishing absolute separation.

---

## 3. Full Result-by-Result & Label-by-Label Verification Table (All 32 Compiled Labels)

| Compiled # / Section | TeX Label(s) | Page | File & Lines | Blind Verdict | Final Verdict | Notes / Finding IDs |
|---|---|---|---|---|---|---|
| **§1** Equation & Premise (R) | — | p. 1–2 | `main.tex` L44–89 | PASS | PASS | Exact PDE, $\mathcal H$, $S(t)$, $D$, and Premise (R) conventions. (`FS-1`) |
| **Lemma 1** (Centered fit) | `lem:rigid` | p. 2 | `transfer.tex` L8–21 | PASS | PASS | Exact rigid-motion reduction via radial convolution & shell formula. (`ES-1`) |
| **Proposition 2** (Unused labels) | `prop:labels` | p. 2 | `transfer.tex` L23–54 | PASS | PASS | Box + strict-interior-patch bounds; exact $5/3, 6/5, 1/2$ kinetic exponents. (`ES-2`) |
| **Lemma 3** (Separated observations) | `lem:obs`, `eq:observe` `(2.1)`, `eq:escape` `(2.2)` | p. 3–4 | `transfer.tex` L65–184 | PASS | PASS | Through-$E=0$ estimate verified analytically & on $k=2$ star. (`LRG-2`, `LRG-3`, `FS-1`) |
| **§2.2** Coordinates & profile | `eq:reset` `(2.3)`, `eq:profile` `(2.4)` | p. 4 | `transfer.tex` L186–218 | PASS | PASS | Exact signs, mild validity across $E=0$, static gap $\|\mathcal M\|\approx 0.5877<1$. (`FS-1`) |
| **Theorem 4** (2-variation bound) | `thm:reset`, `eq:count` `(2.5)` | p. 4–5 | `transfer.tex` L220–281 | PASS | PASS | Greedy grouping, $\le G-1$ straddling pairs, compactness/thinning exact. (`LRG-3`, `ES-2`) |
| **§2.3** Finite cascades + tail | — | p. 5–6 | `transfer.tex` L283–314 | PASS | PASS | Perturbed-flow Gronwall & finite-horizon stability valid. (`LRG-4`, `FS-1`, `ES-2`) |
| **Theorem 5** (Virial constraint) | `thm:virial`, `eq:vir` `(2.6)`, `eq:viravg` `(2.7)` | p. 6–7 | `transfer.tex` L316–406 | PASS | PASS | Exact $B_q=\sqrt{D_*^2+2q^2}$, $d_q=B_q-D_*$, $[T,2^m T]$, `(2.7)`, energy constraint. (`LRG-1`, `ES-2`) |
| **§3 / Theorem 6** (Prepared echo train) | `sec:etrain`, `thm:etrain`, `eq:eg` `(3.1)`, `eq:eupper` `(3.2)`, `eq:elaunch` `(3.3)`, `eq:egain` `(3.4)` | p. 7–8 | `echo.tex` L1–80 | PASS | PASS | All parameter constraints, compact box, $C^1$ cost $Ca^{1/5}$, excess ratio $\to\infty$ verified. (`FS-1`) |
| **Lemma 7** (Decaying suffix norm) | `eq:etransfer` `(3.5)`, `lem:eshort`, `eq:esuffix` `(3.6)`, `eq:esub` `(3.7)` | p. 8–9 | `echo.tex` L81–205 | PASS | PASS | Turn derivative, $J_0$ sublevel bound, $V$ IBP, short/long delay powers exact. (`LRG-5`, `ES-3`) |
| **Proposition 8** (Half-line prep) | `eq:efree` `(3.8)`, `prop:eprep`, `eq:eeq` `(3.9)`, `eq:edef` `(3.10)` | p. 9–11 | `echo.tex` L206–358 | PASS | PASS | Gevrey decay, reflection sign, $4/5,9/10,13/15$ bootstrap, $W^{2,\infty}$, 6D $1/5$ cost exact. (`FS-1`, `ES-3`) |
| **§3.3** Nonzero frequency transfers | `eq:ecoupling` `(3.11)` | p. 11–12 | `echo.tex` L360–430 | PASS | PASS | Exact $r T_j'$, Abel diagonal $\pi k_j/2$, Fredholm compression, $W_2,\Lambda_3,\Lambda_4\ne 0$. (`FS-1`) |
| **§3.4** Extraction on one orbit | `eq:eprimary` `(3.12)`, `eq:ebad` `(3.13)`, `eq:dualtest` `(3.14)`, `eq:epair` `(3.15)`, `eq:etail` `(3.16)` | p. 12–15 | `echo.tex` L432–724 | PASS | PASS | Exact transpose, $h_1^{1/14}$ smoothing, $2\to 3\to 4$ signs/factors ($1$ and $\frac{3}{2}\cdot\frac{2}{3}=1$), $L-L_i$ split, linear subtraction. (`FS-1`) |
| **§4** Forward question, checks & contract | — | p. 15–16 | `main.tex` L91–185 | PASS | PASS | Exact Gaussian & ball numbers reproduced; verbatim Contract line 3; **Rung 7 open**. |

*(All 32 `\newlabel` entries in `main.aux` and all 5 bibliography entries are accounted for with zero undefined or duplicate labels.)*

---

## 4. Complete Catalog of Findings & Concrete Repairs

### Local Rigor Gaps (`LRG`: 5 — all minor, locally repairable)
1. **`LRG-1` (`paper/transfer.tex` L376–387, post-Theorem 5 $q>0$ remark):** Choosing an interior orbit with $\cos(d L_i \Omega)\ne 0$ and a nonnegative bump near the inner turn implicitly requires (i) the packet to have cosine phase $B(E,\ell)\cos(d\theta)$ (not stated in §2.3) and (ii) the chosen interior orbit to be **non-circular** ($r_- < r_+$, since on a circular orbit $Z_d \equiv 0$ for all $d\ge 1$). *Repair:* State "on a non-circular interior orbit with cosine-phased packet $B(E,\ell)\cos(d\theta)$".
2. **`LRG-2` (`paper/transfer.tex` L147–156, Lemma 3 proof on $E\ge 0$):** "Squaring the local $L^2$ estimate and integrating time" is proved earlier only for $O b$, without writing out the companion local $L^2$ bound for the time derivative $(\partial_t O S(t) g_+)'(r) = -4\pi \int w S(t) g_+\,dv$ (bounded in $\mathcal H_R$ by $C_{R,E_+}\|(S(t)g_+)\mathbf 1_{r\le R}\|_2$ via the velocity cap) or noting that $Z(R)=0$ eliminates any boundary delta at $r=R$ under $D$. *Repair:* Add 2 sentences noting $(O D h)'(r) = 4\pi \int w h\,dv$ on $[0,R]$ and the velocity cap.
3. **`LRG-3` (`paper/transfer.tex` L74–84 & L225–235, Lemma 3 & Theorem 4):** Theorem 4 says "On any interval $I$" without restricting $I\subset[0,\infty)$, even though the all-future phase box only controls $t\ge 0$. Also Lemma 3 does not explicitly mention dependence of $C$ on $(R,E_+)$ until Theorem 4. *Repair:* Write "On any interval $I\subset[0,\infty)$" in Theorem 4 and note $C=C(R,E_+)$ in Lemma 3.
4. **`LRG-4` (`paper/transfer.tex` L283–314, Subsection 2.3):** Cites Lemma 3 (which assumes Premise (R)) for continuity of the linear response without listing Premise (R) in Subsection 2.3. On the finite horizon $[0,(d+1)L]$, continuity of $L(t)$ holds unconditionally without (R) because $pDO$ is bounded on $\mathcal L$. *Repair:* Cite boundedness of $pDO$ on the finite interval $[0,(d+1)L]$ instead of Lemma 3 (or state (R) explicitly).
5. **`LRG-5` (`paper/echo.tex` L124, L176, L204, Lemma 7):** Line 124 states "First use smooth tests" (smoothing $Z$), whereas the integration by parts with $V$ on line 176 uses $V(Y'(s,R_0))=0$ and thus requires smooth input $Y$ as well before the density step on line 204. *Repair:* Change line 124 to "First use smooth inputs and tests".

### Framing / Scope (`FS`: 1 — zero overclaiming)
1. **`FS-1` (`paper/main.tex` L55–66; `verify/INPUTS.sha256`):** The main results rely conditionally on provisional companion inputs (`[R]`, `[launch]`, `[cutoff]`, `[15A]`, `[16A]`, pinned by 20 SHA-256 digests in `verify/INPUTS.sha256`). All dependencies are disclosed transparently; independent numerical verification confirmed the $k=2$ Antonov static gap ($\|\mathcal M\|\approx 0.5877<1$) and radial force gains ($j=0,1$). **Zero Rung 7 overclaiming** anywhere in the package.

### Editorial / Style (`ES`: 3)
1. **`ES-1` (`paper/transfer.tex` L15, Lemma 1):** Calls the inner product $4\pi\iint|x-y-b|^{-1}\rho_1(x)\rho_2(y)\,dx\,dy$ "the cross term in the square" (omitting the factor $-2$; the monotonicity logic is unaffected).
2. **`ES-2` (`paper/transfer.tex` L32, L104, L236, L311, L345):** Minor notation/wording compressions ($m_*(r)$ and $\rho_*$ used without prior formal symbol definition in Lemma 3; "total size" in Prop 2; "the force converges" in $L^2(\mathbb R^3)$ in Thm 4; "Positivity there" on the invariant $(E,\ell)$-band in §2.3; "within $d_q/2$" in $\mathcal H$ field units in Thm 5).
3. **`ES-3` (`paper/echo.tex` L181, L350):** In Lemma 7, $C C_d P^{-1}(1+q)^4\delta^{-3}$ is valid but conservative by one factor of $(1+q)/\delta$ (actual bound is $(1+q)^3\delta^{-2}$); in Prop 8, the trivial bound $\|\Delta g(0)\|_2\le C D_g$ joining $\|\Delta h(0)\|_2\le C D_g$ to $\|\Delta f(0)\|_2\le C D_g$ is left implicit.

---

## 5. Blind-vs.-Unblinded Diff

Comparing `blind/BLIND_VERDICTS.md` (frozen at `2026-12-20T15:56:02Z`, SHA-256 `1ed760a82701164dccd77887ccd3d488cdfdfd695364051f3ff2c7761b5eae7d`) against the unblinded package metadata (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `diagnostics/*`, `verify/*`):

- **Severity Count Diff:** `F: 0 -> 0`, `SG: 0 -> 0`, `LRG: 5 -> 5`, `FS: 1 -> 1`, `ES: 3 -> 3`. **Zero verdict reversals.**
- **Author Audit Priority Alignment:** `verify/AUDIT.md` flagged three priority review points — the localized transposed inverse `(3.14)`, the future integral restrictions `(3.15)`–`(3.16)`, and the through-escape estimate `(2.1)`. All three were independently targeted and verified during Phase A blind analysis (confirming `(3.14)`–`(3.16)` airtight and flagging only the minor `LRG-2` compression on $E\ge 0$ in `(2.1)`).
- **New Findings Added Beyond `verify/AUDIT.md`:** None of `LRG-1` through `LRG-5` appeared in `verify/AUDIT.md`.
- **Metadata & Cross-Reference Audit (Phase B):** Every compiled equation number (`(2.1)`, `(2.3)`, `(2.7)`, `(3.10)`, `(3.11)`, `(3.14)`–`(3.16)`) and every PDF page anchor (`#page=2,3,4,5,6,7,8,10,12`) cited in `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` matches `main.aux` identically.
- **Rung 7 Claim Audit (Phase B):** `STATUS.md` ("**Rung 7 OPEN**"), `HANDOFF.md` ("Independent proof review and Rung 7 remain open"), `milestone.json` (`"unfiled": true`, `"review": {"status": "pending"}`, `"Rung 7 remains open"`), `verify/AUDIT.md` ("Rung 7 is open"), and `paper/main.tex` ("**Rung 7 remains open.**") are 100% consistent with **zero Rung 7 overclaiming**.
- **Scope of Package Diagnostics:** `diagnostics/exact.py` and `diagnostics/windows.py` are elementary rational/quadrature sanity checks with paired `REJECT` controls (explicitly disclaimed as non-proof checks in `verify/AUDIT.md`), whereas our Phase A blind suite (`scripts/blind_audit_verify.py`, `scripts/blind_adversarial_models.py`, `scripts/sub1_*.py`, `scripts/sub2_*.py`) additionally verified the self-consistent $k=2$ Lane–Emden star ODE, virial identity $4\mathscr E_*+D_*^2=0$ ($1.07\times 10^{-11}$), kinetic Antonov static gap ($\|\mathcal M\|=0.5877<1$), escape-energy asymptotics, $T_j'$ orbital representatives, turn-derivative identity, Abel inversion diagonal, and end-to-end $2\to 3\to 4$ coupling signs and factors.

---

## 6. Phase B Isolated Replay Verification

Target package and all 20 read-only input files listed in `verify/INPUTS.sha256` were copied into `replay/` preserving exact relative paths (`replay/frontier_c_infinite_echo_train_cneg/` and `replay/<sibling>/...`), with zero writes outside the audit directory and zero `/tmp` usage.

1. **Official Replay (`sh verify/reproduce.sh --with-inputs`, log: `logs/reproduce_replay.log`):**
   - Exit code: `0` (`PASS serial offline replay`).
   - Closed manifests (pre- and post-run): `PASS 16 package hashes and 15 evidence bindings` and `PASS 20 read-only input hashes and verbatim contract`.
   - Paired diagnostics: All 9 checks in `diagnostics/exact.py` and all 4 checks in `diagnostics/windows.py` matched archived `.log` files byte-for-byte with both `PASS` and `REJECT` controls verified.
   - Clean double build: Both independent 3-pass `pdflatex` builds (`first` and `second`) matched archived `paper/main.pdf` byte-for-byte, matched `verify/build.log`, had 0 warnings/bad boxes/missing characters, 32 distinct labels, 5 bibliography entries, and 16 pages with text, raster ink, and clear trim margins.
2. **Independent Standalone 3-Pass `pdflatex` + `cmp` Verification (`replay_pdf_check/`):**
   - `cmp main.aux.pass2 main.aux`: **PASS** (byte-identical auxiliary file between passes 2 and 3).
   - `cmp replay_pdf_check/main.pdf <target>/paper/main.pdf`: **PASS** (exit 0, byte-identical; both SHA-256 = `544da2bc3ae1d68cd6da69d8150664bb0547116c0741a41b88c3e8dda2967ed3`).
   - `grep` check on final `main.log`: **PASS** (0 warnings, 0 Overfull/Underfull boxes, 0 missing characters, 0 undefined references).

---

## 7. UTC Timeline & Cryptographic Hash / Stat Invariance Proof

### UTC Timeline (`logs/timeline.log`)
```text
2026-12-20T15:15:19Z START_PIN
2026-12-20T15:15:19Z START_PIN_DONE
2026-12-20T15:56:02Z BLIND_FREEZE
2026-12-20T15:56:02Z BLIND_FREEZE_DONE
2026-12-20T15:56:09Z UNBLIND_START
2026-12-20T15:56:48Z REPLAY_START
2026-12-20T15:56:54Z REPLAY_DONE
2026-12-20T15:57:10Z END_PIN
2026-12-20T15:57:10Z END_PIN_DONE
```

### Cryptographic Invariance & Blind Freeze Proof
- **Target SHA-256 Snapshot Invariance (17/17 files, `diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` = empty):**
  - `SHA256(hashes/START_SHA256.txt)` = `eee7244603b9b27b88acd8a10256d32de161368df8be19ac180a8237923890e5`
  - `SHA256(hashes/END_SHA256.txt)  ` = `eee7244603b9b27b88acd8a10256d32de161368df8be19ac180a8237923890e5` (**100% IDENTICAL**)
- **Target `stat` (size, mtime, mode) Invariance (17/17 files, `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` = empty):**
  - `SHA256(hashes/START_STAT.txt)  ` = `31dce3165d69851c2d8556ace1b25106956ce4d92ef779ee02db68cd7a10b4d3`
  - `SHA256(hashes/END_STAT.txt)    ` = `31dce3165d69851c2d8556ace1b25106956ce4d92ef779ee02db68cd7a10b4d3` (**100% IDENTICAL**)
- **Blind Freeze Commitment (`hashes/BLIND_FREEZE_SHA256.txt`):**
  - `SHA256(hashes/BLIND_FREEZE_SHA256.txt)` = `2c757537dd812838cf2ccec7fd9faf953debbbfeaed18be66e23d9e79cca788a`
  - `SHA256(blind/BLIND_VERDICTS.md)       ` = `1ed760a82701164dccd77887ccd3d488cdfdfd695364051f3ff2c7761b5eae7d` (`shasum -a 256 -c` verified `OK` for all 9 frozen blind files after unblinding and replay).
- **Strict Isolation Confirmed:** ZERO `git` commands executed; ZERO `/tmp` files written (`TMPDIR` confined inside audit directory); target directory and all sibling directories remained strictly read-only throughout.

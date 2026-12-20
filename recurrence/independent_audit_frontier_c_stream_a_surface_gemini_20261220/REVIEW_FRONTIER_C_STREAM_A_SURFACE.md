# Independent Blind Hostile Cross-Model Audit: Frontier C · Stream A (`frontier_c_surface_trapped_c1_witness`)

- **Target Package (strictly read-only):** `recurrence/frontier_c_surface_trapped_c1_witness/` (*Surface flights and force rigidity in a compact star*, Codex draft dated 19 December 2026)
- **Audit Workspace (sole write root):** `recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/`
- **Auditing Model Family:** Independent 3rd model family (Gemini, high-effort hostile audit with 3 blind read-only subagents + 4 fresh single-threaded blind Python verification scripts + isolated offline replay)
- **Audit Date (UTC):** 2026-12-20 (`16:47:54Z` – `17:08:22Z`)
- **Final Recommendation:** **ACCEPT MATHEMATICAL CORE WITH MINOR LOCAL REPAIRS (`0 F`, `0 SG`, `3 LRG`, `2 FS`, `10 ES`).** Zero fatal errors, zero serious proof gaps, zero Rung 7 overclaiming, 100% closed package/input integrity, and 100% byte-identical isolated PDF replay.

---

## 1. Executive Summary & Explicit Severity Counts (Blind vs. Final)

### Taxonomy
- **F (Fatal):** Falsifies a theorem/claim or renders a proof fundamentally unfixable.
- **SG (Serious Gap):** Substantive proof gap or missing core argument threatening validity.
- **LRG (Local Repairable Gap):** Localized technical omission or missing statement quantifier fixable cleanly in a few lines without altering the mathematical conclusion.
- **FS (Framing / Scope):** Quantifier-ordering clarity or scope-wording precision issue.
- **ES (Editorial / Stylistic):** Minor notation reuse, implicit standard 1-line check, or pronoun ambiguity.

### Explicit Severity Counts

| Severity | Phase A (Strictly Blind) | Phase B (Final / Unblinded) | Delta | Identifiers |
|---|---:|---:|---:|---|
| **F** (Fatal) | **0** | **0** | `0` | — |
| **SG** (Serious Gap) | **0** | **0** | `0` | — |
| **LRG** (Local Repairable Gap) | **3** | **3** | `0` | `LRG-1`, `LRG-2`, `LRG-3` |
| **FS** (Framing / Scope) | **2** | **2** | `0` | `FS-1`, `FS-2` |
| **ES** (Editorial / Stylistic) | **10** | **10** | `0` | `ES-1`–`ES-10` |

### Bottom Line
Every single one of the **11 numbered mathematical statements** (`th:holes`, `th:flights`, `lem:ballistic`, `lem:two-traces`, `th:untrimmed`, `lem:cubic-log`, `th:band-flights`, `th:full-flight`, `prop:prepare-edge`, `cor:gradient-flights`, `th:silent`) and **23 labeled equations** (`(1.1)`–`(7.1)`) is **mathematically sound**. The proofs exhibit unusual analytical discipline across weak indicator transport, harmonic Kelvin decay, complex monodromy around outer and inner turns, the $p=3$ cubic Lane–Emden resonant logarithm ($2/135 \, x^4\log x$), band-limited frequency bounds, 3D oriented $SO(3)$ virtual flights with Hardy–Littlewood maximal-function closure, and exact mass-matched non-Dini classical 3D Vlasov–Poisson solutions.

Three genuine but strictly **local repairable gaps** (`LRG-1`, `LRG-2`, `LRG-3`) were discovered blindly in `paper/result.tex`, none of which were flagged by the author's self-audit (`verify/AUDIT.md`). None threatens any theorem statement once repaired in 1–3 sentences.

---

## 2. Full Result-by-Result & Labeled-Equation Table

All 11 numbered statements, all 23 labeled equations, and auxiliary remarks/sections were verified line by line in Phase A (blind) and cross-checked against Phase B artifacts.

| # | Statement / Label | TeX Location | Page | Blind Verdict | Final Verdict | Technical Summary & Independent Verification |
|---|---|---|---|---|---|---|
| — | Abstract & Intro | `paper/main.tex:30–56` | p01 | PASS (`ES-10`) | PASS (`ES-10`) | Accurate summary of `th:silent`, `th:untrimmed`, `th:full-flight`; explicitly leaves full IVP open. |
| **1** | **Theorem 1 (`th:holes`)** | `paper/geometry.tex:14–75` | p01 | PASS (`ES-1`, `ES-2`) | PASS (`ES-1`, `ES-2`) | Weak transport of $\mathbf 1_{P_t}$ via $C^1$ volume-preserving flow, space-time $Cs\log(e/s)$ modulus, cylinder test, and Kelvin exterior $C A (R_0/r)^2 \in L^2$ decay all airtight. |
| — | Eq. `(1.1)` (`eq:holebound`) | `paper/geometry.tex:20–23` | p01 | PASS | PASS | $A s^{11/2}\lesssim m$ with $s=cA/\log(e/A)$ yields exact $m^{2/13}\log^{11/13}(e/m)$ after splitting $A\le m$ vs $A>m$. |
| — | Eq. `(1.2)` (`eq:indicator`) | `paper/geometry.tex:35–38` | p01 | PASS | PASS | Exact signs and $n_*=\frac{4\pi}{3}[2(E_0-U_0)]_+^{3/2}$ verified by testing against $v_i\chi(v)\varphi(t,x)$. |
| — | Eq. `(2.1)` (`eq:edge-law`) | `paper/result.tex:18–20` | p03 | PASS | PASS | $\rho_* = A(E_c-V)^p$, $5/2<p<5$; yields inward real-analyticity of $V$ on $(R-\delta_0,R)$ (and past $R$ for integer $p$). |
| — | Eq. `(2.2)` (`eq:core-pin`) | `paper/result.tex:29–31` | p03 | PASS | PASS | Pinning remark verified: $f=f_*$ on $\{E_*<E_c-h\}$ yields $q'(E_c-E_*)v\cdot(F-F_*)=0$ on open velocity balls for every $0<r<b$. |
| **2** | **Theorem 2 (`th:flights`)** | `paper/result.tex:52–82` | p03 | **LRG-1, LRG-2, FS-1** (`ES-3`) | **LRG-1, LRG-2, FS-1** (`ES-3`) | Statements (a)(b)(c) mathematically true. Part (b) under (ii) calls Lemma 3 constant-input case (`LRG-1`); part (c) two-limit comparison omits two explicit justifications (`LRG-2`); $d_0$ quantifier dependencies noted (`FS-1`). |
| — | Eq. `(2.3)` (`eq:diam-flight`) | `paper/result.tex:60–62` | p03 | PASS | PASS | Subtracting `eq:flight-error` for two late limits yields $CHd^{5/2}D$ in $L^\infty$ and extra $C\sqrt d$ in $L^2$. |
| — | Eq. `(2.4)` (`eq:thin-angular`) | `paper/result.tex:66–68` | p03 | PASS | PASS | Ensures $R-a\le C_L d$ and $r_{\rm in}\lesssim (Ld)^{1/4}\to 0$, producing common observation interval below all changed turns. |
| — | Eq. `(2.5)` (`eq:outer-ode`) & Subsec 2.1 | `paper/result.tex:93–173` | p03–04 | PASS | PASS | $4\pi^2\,dr\,dw\,d\ell$, $P''(s)=\frac{1}{2}(4\pi\rho_*+m_*/r^3)$ (verified symbolically & numerically), $T_z>0$, noncrossing mixing, compactness all exact. |
| — | Eq. `(2.6)` (`eq:core-reading`) | `paper/result.tex:215–218` | p05 | PASS | PASS | Outward/inward core transit times yield exact $G_+(t+\tau_y(r),y)$ and $G_-(t-\tau_y(r),y)$ signs; all crossing labels have $r_{\rm in}\lesssim d^{1/4}\ll b$. |
| **3** | **Lemma 3 (`lem:ballistic`)** & Eq. `(2.7)` (`eq:virtual`) | `paper/result.tex:233–288` | p05 | **LRG-1** | **LRG-1** | Analytic loop monodromy and boundary averaging exact when $V$ is analytic past $a_{\max}$. **LRG-1:** Constant-input case for nonintegral $p$ with $a$ reaching $R$ naively invokes the common-neighborhood factorization $v_y=(a-r)^{1/2}Q_y$, which fails at $a=R$; locally repairable in 2–3 sentences. |
| — | Eq. `(2.8)` (`eq:flight-error`) & sharp $5/2$ | `paper/result.tex:316–365` | p06–07 | PASS | PASS | Extended flight displacement $C'dB$, strip mass $CHd^{5/2}B$, and constant-gravity tail $\frac{2}{3g}(W^2-2gx)_+^{3/2}$ verified symbolically. |
| **4** | **Lemma 4 (`lem:two-traces`)** | `paper/result.tex:397–568` | p07–09 | PASS (`ES-4`) | PASS (`ES-4`) | Analytic continuation above outer turns, $(s,z)$ germ vanishing at $z=-cs^{p+1}$, irrational exponent separation, and $C_j,S_j$ induction all exact. |
| — | Eq. `(2.9)` (`eq:continued-two`) | `paper/result.tex:419–425` | p07 | PASS | PASS | $Y''=-c(1+s)^{-4}Y^p$ verified symbolically; branch $1/v_y=+i/\sqrt{-v_y^2}$ and shifts $\mp iB_y$ exact. |
| — | Eq. `(2.10)` (`eq:first-fraction`) & $B_m$ rec. | `paper/result.tex:457–556` | p08–09 | PASS | PASS | Verified numerically for $\nu=0.85,1.35,1.70$; $B_m$ recurrence verified symbolically for $m=1\dots 11$; at most one zero for $m\ge 3$ verified across $\nu\in(3/4,2)\setminus\{1\}$. |
| **5** | **Theorem 5 (`th:untrimmed`)** | `paper/result.tex:600–610, 722–857` | p10–12 | PASS (inherits `LRG-2`, `FS-2`, `ES-5`) | PASS (inherits `LRG-2`, `FS-2`, `ES-5`) | Strictly concave $B_y(s)$ gives $s_{\rm in}=O(d)$ uniformly; upper detour above inner turns, irrational & cubic inductions airtight; closes via Sec. 2.4 (`LRG-2`). |
| — | Eq. `(3.1)` (`eq:imag-ode`) | `paper/result.tex:625–627` | p10 | PASS | PASS | $X''+2X'/q=cX^p$, blowup $q_*<\infty$, $A(x)\to a_0'>0$, $xA'(x)\to 0$ exact. |
| **6** | **Lemma 6 (`lem:cubic-log`)** & Eq. `(3.2)` (`eq:cubic-resonance`) | `paper/result.tex:639–720` | p10–11 | PASS | PASS | Resonance ODE, weights 1–4 ($1/3, 2/9, 4/27, 2/27, 2/135$), majorant, contraction matching ($\mu=7/2, 9/2$), $J''=2J^3$, $(J')^2-J^4=20/135$, and simple zero $z_0=-79.7650538045$ verified symbolically and to 30-digit mpmath precision ($q_*=2.574836741937\dots$). |
| — | Eq. `(3.3)` (`eq:inner-cont`) | `paper/result.tex:769–773` | p11 | PASS | PASS | Branch signs, $U(xu,u^4z+(xu)^4\log u)$, and $W(z)^{-1/2-j-n}$ vs $O(W(z)^{-j-n})$ singularity dominance as $z\downarrow z_0$ verified symbolically. |
| **7** | **Theorem 7 (`th:band-flights`)** | `paper/result.tex:873–1016` | p13–15 | **LRG-3** (`ES-6`, `ES-7`) | **LRG-3** (`ES-6`, `ES-7`) | **LRG-3:** Statement omits *"with $d>0$ sufficiently small"* (and $L$/height dependence under `(2.4)`), needed for $\log(1/d)>0$ and $CHd^{3/2}<1/4$. Proof itself is rigorous; $SO(3)$-averaging remark (L1018–1025) exact. |
| — | Eqs. `(4.1)`–`(4.5)` (`eq:lowdiam`, `eq:flight-frequency`, `eq:odd-flight`, `eq:odd-test`, `eq:paired-times`) | `paper/result.tex:878–977` | p13–14 | PASS (given `LRG-3`) | PASS (given `LRG-3`) | Continuation w/o loop around $R$ splits $a$ properly; smoothness of $\tau_y/v_y$ and $\tau_y^2$ across $a=r$, $\Lambda^3/\Lambda^4$ scaling, and uniform `eq:paired-times` ratios verified numerically. |
| **8** | **Theorem 8 (`th:full-flight`)** | `paper/result.tex:1038–1204` | p15–17 | PASS (`ES-8`, `ES-9`) | PASS (`ES-8`, `ES-9`) | 3D core pinning, Osgood uniqueness, short outer visits without $\ell$-conservation, $4\pi^2\,dr\,dw\,d\ell\,dQ$ Haar Jacobian, loop swap of $n_\mp$ (verified symbolically), $\Phi$-IBP sign, maximal function estimate, and $O(d^{5/2})$ contraction airtight. |
| — | Eqs. `(5.1)`–`(5.2)` (`eq:full-flight-support`, `eq:cost-3d`) | `paper/result.tex:1048–1050, 1163–1165` | p15, p17 | PASS | PASS | Support gives `eq:core-pin` without symmetry; `eq:cost-3d` follows cleanly by double integration, $O(T^2)$ absorption, Cauchy–Schwarz, Tonelli, and $H_1$ bound. |
| — | "A necessary approach to the edge at all powers" | `paper/result.tex:1206–1228` | p17–18 | PASS (inherits `LRG-1`, `ES-9`) | PASS (inherits `LRG-1`, `ES-9`) | Invokes constant-input Lemma 3 at nonintegral $p$ (inherits `LRG-1` repair); otherwise exact. |
| **9** | **Proposition 9 (`prop:prepare-edge`)** | `paper/result.tex:1233–1294` | p18 | PASS | PASS | $Q_\sigma'>0$, $O(\sigma^k)/O(\sigma^{k-1})$ errors, $\lambda^2 g(\lambda x,v)$ mass/Poisson/transport rescaling, $E\le E_0-\sigma/2$, and $C^1$ convergence verified symbolically and numerically ($k=1.5,\kappa=2.5$ down to $\sigma=5\times 10^{-4}$). |
| **10** | **Corollary 10 (`cor:gradient-flights`)** | `paper/result.tex:1296–1358` | p19 | PASS | PASS | Bounded $P'''<0$ at $s=0$ and $s=R^2$ (verified numerically), $\nabla_{e,\ell}T$ up to $\ell=0$, fixed-$n$ linear upper bound, and $\Omega_z<0$ linear lower bound exact. |
| **11** | **Theorem 11 (`th:silent`)** & Eq. `(7.1)` (`eq:silent`) | `paper/examples.tex:9–110` | p19–21 | PASS | PASS | Tangential velocity reversal (preserves $\theta$, flips $N$) and simultaneous inversion (preserves $n,\theta$, zeros CoM/momentum) verified to $10^{-14}$; outer-turn IFT gives $|\nabla\theta|=O(1)$ as $d\downarrow 0$; $C^1$ norm $O_\sigma(d^{k-1})$, non-Dini modulus, and $c_\varepsilon(1+t)\le\|\nabla f_1(t)\|_\infty\le C_\varepsilon(1+t)$ exact. |
| — | "A spherical check" | `paper/examples.tex:111–127` | p21–22 | PASS | PASS | Preserves $Q_\sigma'>0$, $O(\sigma^k)/O(\sigma^{k-1})$ error orders, and edge power law while creating non-Dini radial-velocity gradient modulus. |
| — | Section 8 (`sec:scope`) & Contract Table | `paper/examples.tex:129–181` | p22 | PASS | PASS | Accurate interface boundaries vs Paper 4B and Release 31 v2; candid that fitted force gap fails (0) and Rung 7 remains open. |

---

## 3. Detailed Findings & Concrete Local Repairs

### Local Repairable Gaps (`LRG`: 3)

1. **`LRG-1` — Constant-input case of Lemma 3 (`lem:ballistic`) at nonintegral $p$ with $a\to R$**
   - **Location:** `paper/result.tex:242–243, 253–262, 284–286` (invoked in `th:flights`(b) under (ii) at `result.tex:303–314` and in Sec. 5 at `result.tex:1218–1225`).
   - **Defect:** In Lemma 3, the proof constructs the uniform factorization $v_y(r)=(a-r)^{1/2}Q_y(r)$ on a *common complex neighborhood of all outer turns*. For constant inputs without analytic continuation past $R$, lines 284–286 assert *"For constant inputs the odd term vanishes from the start and the last argument alone works at every $r<R$, using only the inward law."* However, when $p\notin\mathbb Z$ and outer turns reach $R$ (specifically when comparing a trimmed late limit to the untrimmed comparison star $f_*$), $V$ is not analytic at $R$, so no common complex neighborhood enclosing all turns exists.
   - **Concrete Repair (2–3 sentences):** For constant inputs, $\tau_y$ does not appear. Fix any $r_0\in(b,R)$ and $r_1\in(r_0,R)$. Using only the inward law, $V$ is real-analytic on a complex neighborhood $\Omega$ of $[r_{\rm int},r_1]$ strictly separated from $R$. Because $V''$ is uniformly bounded on $\Omega$ and $2V'(x)-2\ell/x^3\ge c_0>0$ on $[r_{\rm int},r_1]$, $v_y(x\pm i\epsilon)^2 = v_y(x)^2 \mp i\epsilon(2V'(x)-2\ell/x^3)+O(\epsilon^2)$ stays away from $0$ on $\Omega\cap\{\operatorname{Im} r\neq 0\}$ for all labels $y$ (including $a(y)\in(r_1,R]$), and $|v_y(r_0\pm i\epsilon)|^{-1}\le C|a(y)-r_0|^{-1/2}$ holds uniformly up to $a(y)=R$. Taking $r_0\pm i\epsilon$ and averaging yields \eqref{eq:virtual} at every $r_0\in(b,R)$. *(Note: the author already performs this exact splitting in Section 4, `result.tex:912–918`, but omitted it in Lemma 3.)*

2. **`LRG-2` — Two implicit steps in the two-limit actual-flight comparison (`th:flights`(c) & `th:untrimmed`)**
   - **Location:** `paper/result.tex:570–578` (reused at `result.tex:854` to finish `th:untrimmed`).
   - **Defect:** Adapting \eqref{eq:flight-error} to compare two *actual* late limits $F^{(1)}, F^{(2)}$ with identical outgoing traces leaves two nontrivial points implicit:
     1. *Uniformity of the spatial Lipschitz constant $L_2$ of $F^{(2)}$ as $d\to 0$:* Needed so that the constant $C$ in $CHd^{5/2}<1$ does not depend on $d$ or the limit. (Holds because $F^{(2)}=F_*$ on $r\le b$, $m_2=M$ on $r\ge R$, and on $[b,R]$, $|\partial_r(-m_2/r^2)| = |2m_2/r^3 - 4\pi\rho_2|\le C$ uniformly via the standing height bound / $\rho_2=O(Hd^{3/2})$.)
     2. *Extended change of variables past return for a time-dependent Lipschitz force $F^{(2)}$:* In \eqref{eq:flight-error}, the coordinate map was applied to the stationary smooth comparison flight. For a time-dependent Lipschitz limiting force $F^{(2)}$, strict concavity $\ddot r_2 \le -c_1 < 0$ on the enlarged annulus still gives a unique transverse backward outward crossing of $r=b$ on $[t-C\sqrt d,t]$, so smooth approximation yields injectivity and Jacobian $w_0$ past return.
   - **Concrete Repair:** Add 3–4 sentences at `result.tex:573–576` stating the uniform bound on $|\partial_r F^{(2)}|$ and strict concavity $\ddot r_2\le -c_1<0$ for the extended change of variables.

3. **`LRG-3` — Missing small-$d$ hypothesis in the statement of Theorem 7 (`th:band-flights`)**
   - **Location:** `paper/result.tex:873–896`.
   - **Defect:** Unlike Theorem 2 (`result.tex:53`) and Theorem 5 (`result.tex:602`), Theorem 7 states *"Assume \eqref{eq:core-pin} and retain $D,H$ from Theorem~\ref{th:flights}"* without stipulating **"with $d>0$ sufficiently small"** (and under \eqref{eq:thin-angular}, smallness depending on fixed $L$ and the standing height bound). Without small $d$, \eqref{eq:flight-frequency} ($D\le CHd^{5/2}/\log(1/d)$) and the time separation $C\sqrt d/\log(1/d)$ break down for $d\ge 1$, and the proof explicitly requires small $d$ (edge-law neighborhood, \eqref{eq:flight-error}, common interval width $(C_L+3)d$, and line 1002 *"hence less than $D/4$ for $D>0$ and small $d$"*).
   - **Concrete Repair:** Insert *"with $d>0$ sufficiently small"* in line 875 (and state that under \eqref{eq:thin-angular}, $L<\infty$ is fixed and smallness of $d$ may depend on $L$ and the standing height bound).

### Framing / Scope (`FS`: 2)
- **`FS-1` (`paper/result.tex:52–82`):** Quantifier dependencies of *"with $d>0$ sufficiently small"* in `th:flights` should be stated explicitly: depends on $f_*$ alone in (a); on $(f_*,\text{standing height bound}, L)$ in (b) (mentioned only later at line 229); and on $(f_*,\text{standing height bound})$ independent of $\eta$ in (c).
- **`FS-2` (`paper/result.tex:605–609`):** Final *"In particular..."* sentence of `th:untrimmed` compresses the standing spherical-symmetry, mass, and height hypotheses and uses *"late positive gap"* informally.

### Editorial / Stylistic (`ES`: 10)
- **`ES-1`** (`geometry.tex:15,71`): Define $P_t=\{f(t)>0\}$ explicitly; "have the stellar mass" in `th:holes` is unused in the proof.
- **`ES-2`** (`geometry.tex:47–52`): "ball of radius $3s$" reused for temporal displacement $O(s)$ where cutoff radius is $C_1 s$ ($2V_{\max}s$).
- **`ES-3`** (`result.tex:68–69`): Pronoun ambiguity in *"return to that force"* (nearest antecedent is $F_*$, intended referent is $F$).
- **`ES-4`** (`result.tex:552–554`): Adding *"hence $B_m$ has at most one zero for $m\ge 3$"* clarifies why $B_m\neq 0$ for large $m$ even when $B_m<0$ forever (e.g. $\nu\to 1^+$).
- **`ES-5`** (`result.tex:764`): $a=x^\sigma\xi$ reuses the outer-turn symbol $a$.
- **`ES-6`** (`result.tex:948`): Shorthand $\psi_\Lambda''(t)$ instead of $\psi_\Lambda''(t+q)$ in the $e$-derivative subtraction explanation.
- **`ES-7`** (`result.tex:1007–1008`): Reuses constant symbol $C$ within one sentence for the tail threshold in $C/\Lambda$.
- **`ES-8`** (`result.tex:1073–1075`): 1-line check that $\dot X=V$ obeys $|V_1-V_2|\le D\log(e/D)$ for 6D Osgood uniqueness left implicit.
- **`ES-9`** (`result.tex:1051,1122,1199,1207`): Informal "recurrent" reference to `th:flights`(b); boundary averaging trivial on $(b,\inf a)$ if $b<\inf a$; finiteness of $B_2$ implicit from $O(r^{-2})$ tail; "A necessary approach to the edge" inherits small $h$ and $b=R-C_0 h$ without restating them.
- **`ES-10`** (`main.tex:43–56`): Abstract highlights `th:silent`, `th:untrimmed`, `th:full-flight` without listing `th:holes`, `th:flights`, `th:band-flights`.

---

## 4. Independent Blind Python Verification Summary (Phase A)

All blind verification scripts were written from scratch against `paper/*.tex` alone and run single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir):

1. **[blind_verify_1_core.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/blind/blind_verify_1_core.py)** (`6.71s`, exit 0):
   - Symbolically verified $P''(s)=\frac{1}{2}(4\pi\rho_*+m_*/r^3)$, constant-gravity tail $\frac{2}{3g}(W^2-2gx)_+^{3/2}$ and its $d^{5/2}$ $g$-derivative scaling, $\partial_s^2 V(R/(1+s)) = R^2(1+s)^{-4}\Delta V$, and the $B_m$ recurrence for $m=1\dots 11$.
   - Numerically verified $B_m$ sign monotonicity for $m\ge 3$ across $\nu\in\{0.76,0.99,1.001,1.05,1.35,1.75,1.99\}$ (explicitly observing both forever-negative tails near $\nu=1^+$ and single-zero crossing near $\nu=1.35$).
   - Symbolically verified `eq:cubic-resonance`, $(\mathcal D-4)(\mathcal D+1)z = 5x^4$, weights 1–4 ($1/3, 2/9, 4/27$, weight-4 RHS $= 2/27$, $W'(0)=2/135$), $(4z\partial_z-1)(4z\partial_z-2)W=2W^3$, $J''=2J^3$, $(J')^2-J^4=20/135$, and exact first zero $h_0=2.9884993494$, $z_0=-79.7650538045$.
   - Numerically checked `eq:first-fraction` via ODE solution of $Z''=z_s(1+su)^{-4}Z^p$ at $p=2.7,3.7,4.4$ ($\nu=0.85,1.35,1.70$).
2. **[blind_verify_2_highprec_and_sections.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/blind/blind_verify_2_highprec_and_sections.py)** (`0.34s`, exit 0):
   - Verified cubic identity $u^4z+(xu)^4\log u = (xu)^4\log(xu)$ on $z=x^4\log x$ and $W^{-1/2-j-n}$ vs $W^{-j-n}$ singularity separation.
   - Numerically verified $P''(s)>0$ and $P'''(s)<0$ bounded up to both $s=0$ and $s=R_0^2$ on the $k=3/2$ pure polytrope.
   - Verified `th:silent` tangential velocity reversal (exact density cancellation) and simultaneous inversion $(x,v)\mapsto(-x,-v)$ (exact zero momentum) to $10^{-14}$, and symbolically verified Sec. 5 3D loop swap of $n_\mp$ and boundary-value cancellation.
3. **[blind_verify_3_deep_checks.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/blind/blind_verify_3_deep_checks.py)** (40-digit `mpmath` Taylor ODE):
   - Verified cubic imaginary-radius Lane–Emden blowup $q_*=2.57483674193721826910805486029$, $a_0'=0.549243973157338740554011989049$, stable $\alpha\approx 0.07485$, and empirical $\log x$ coefficient $0.0148126227853$ vs exact $2/135 = 0.0148148148148$ ($\text{rel\_err}=1.48\times 10^{-4}$ at $x\sim 10^{-5}$, matching $O(x\log x)$ remainder).
4. **[blind_verify_4_band_and_prepare.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/blind/blind_verify_4_band_and_prepare.py)** (`0.70s`, exit 0):
   - Verified smoothness and bounded $e$-derivatives of $\tau_y/v_y$ and $\tau_y^2$ across $a=r$, and uniform `eq:paired-times` constants across $B\in[10^{-4},10^{-2}]$ and $w_0\in[0.05,0.3]$.
   - Numerically constructed Proposition 9 ($k=1.5,\kappa=2.5$) down to $\sigma=5\times 10^{-4}$, confirming strict interior margin $\max(E-E_0)/\sigma = -0.9984 \le -0.5$, exact mass $M$, and $O(\sigma^k)$ scaling.

---

## 5. Phase B: Unblinded Inspection, Isolated Replay & Rung 7 Check

### 5.1 Unblinded Package & Rung 7 Overclaiming Audit
All non-TeX files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, `verify/check.py`, `verify/exact.py`, `verify/exact.log`, `verify/numerical.py`, `verify/numerical.log`, `verify/build.log`, `verify/reproduce.sh`) were inspected ONLY after freezing `hashes/BLIND_FREEZE_SHA256.txt`:
- **Zero Rung 7 Overclaiming:** `STATUS.md`, `HANDOFF.md`, `milestone.json`, `paper/main.tex`, and `paper/examples.tex` consistently and explicitly state that **C-NEG and Rung 7 remain OPEN**, the fitted late force gap of `th:silent` **fails** (identically 0), `milestone.json` is `"unfiled": true` with `"review": {"status": "pending"}`, and no diagnostic supplies proof input.
- **Contract Alignment:** `STATUS.md` quotes line 3 of `../angle_time/notes/CONTRACT.md` verbatim (verified programmatically by `verify/check.py` during `--with-inputs`).
- **Diagnostic Integrity:** `verify/exact.py` (`829` comparisons, `804` rejected controls) and `verify/numerical.py` (`90` comparisons, `90` rejected controls) use Python stdlib only, match their shipped logs byte-for-byte, and honestly disclaim all-time VP simulation or proof-by-computation.

### 5.2 Isolated Replay (`sh verify/reproduce.sh --with-inputs`)
Target (`18` files) and all `7` read-only sibling inputs from `verify/INPUTS.sha256` were copied into `replay/` preserving exact relative paths (`replay/frontier_c_surface_trapped_c1_witness/` + sibling input paths), and `sh verify/reproduce.sh --with-inputs` was executed single-threaded inside `replay/frontier_c_surface_trapped_c1_witness/` (full log: [replay_reproduce.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/logs/replay_reproduce.log)):
- **Exit code:** `0` (`PASS serial offline replay`)
- **Closed package hashes:** `PASS package files 17 and local evidence 16` (checked before AND after builds)
- **Sibling input fingerprints:** `PASS input fingerprints 7` + verbatim Contract line 3 match
- **Diagnostics & negative controls:** `PASS exact 829 comparisons and 804 rejected negative controls`; `PASS numerical 90 comparisons and 90 rejected negative controls` (byte-identical to shipped logs via `cmp`)
- **Two fresh 3-pass pdfLaTeX builds:** `PASS zero final TeX warnings, missing characters and bad boxes`; `PASS PDF pages 22 text and low-resolution render`; `PASS labels 45 equation numbers 23 cited items 4`; `PASS numbered statements 11`
- **Byte-identical PDF via `cmp`:** Both fresh builds (`first/main.pdf`, `second/main.pdf`) matched each other AND shipped `paper/main.pdf` byte-for-byte (`SHA256 c2ef26c9b69d85d5604a7c9c7c5aa40780a2e18dc05f95cca447b355a5a2fd76`).

---

## 6. Blind-vs-Unblinded Diff

| Dimension | Phase A (Blind) | Phase B (Unblinded) | Diff / Explanation |
|---|---|---|---|
| Severity counts (`F/SG/LRG/FS/ES`) | `0 / 0 / 3 / 2 / 10` | `0 / 0 / 3 / 2 / 10` | **Zero changes.** No blind verdict was downgraded, upgraded, or added upon unblinding. |
| Numbered statements & labeled equations | 11 statements, 23 equations audited | Confirmed exact by `verify/build.log` (`11`, `23`, `45` labels) | **100% match.** |
| Overlap with author's `verify/AUDIT.md` | Found `LRG-1`, `LRG-2`, `LRG-3`, `FS-1`, `FS-2` | None of these 5 items appear in `verify/AUDIT.md` | Author self-audit checked high-level structural failure modes and algebraic/numerical fixtures; blind audit surfaced 3 localized technical/statement omissions (`LRG-1`–`LRG-3`). |
| Contract & Rung 7 scope | Checked `paper/*.tex`: zero overclaiming | Checked `STATUS.md`, `HANDOFF.md`, `milestone.json`, `CONTRACT.md`: zero overclaiming | **100% consistent.** |

---

## 7. UTC Timeline

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T16:47:54Z` | **START pin:** Hashed and `lstat`-pinned all 18 files of target into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`; enumerated ONLY `paper/*.tex` (`4` files). |
| `2026-12-20T16:48Z–17:05Z` | **Phase A (Strictly Blind):** Read every line of all 4 `paper/*.tex` files; dispatched 3 parallel blind read-only hostile subagents (`Sec 1–2`, `Sec 3–4`, `Sec 5–8`); ran 4 fresh single-threaded blind Python verification scripts (`blind_verify_1`–`4`). |
| `2026-12-20T17:02:41Z` | Blind subagent 1 (`Sec 1–2`) returned report (`0 F, 0 SG`, identified `LRG-1`, `LRG-2`, `FS-1`). |
| `2026-12-20T17:02:43Z` | Blind subagent 3 (`Sec 5–8`) returned report (`0 F, 0 SG, 0 LRG, 0 FS`). |
| `2026-12-20T17:05:03Z` | Blind subagent 2 (`Sec 3–4`) returned report (`0 F, 0 SG`, identified `LRG-3`, `FS-2`). |
| `2026-12-20T17:06:51Z` | **BLIND FREEZE:** Wrote `blind/BLIND_VERDICTS.md` and pinned SHA-256 of all 9 blind artifacts into `hashes/BLIND_FREEZE_SHA256.txt` prior to opening any non-TeX file. |
| `2026-12-20T17:07:00Z–17:07:35Z` | **Phase B (Unblinded):** Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, and all `verify/*` scripts/logs. |
| `2026-12-20T17:07:36Z` | **Isolated Replay Setup:** Copied target (`18` files) + `7` sibling inputs into `replay/` mirroring relative paths. |
| `2026-12-20T17:07:50Z` | **Isolated Replay Complete:** `sh verify/reproduce.sh --with-inputs` exited `0` with byte-identical PDF (`cmp`), `0` TeX warnings, closed hashes, and all controls passing. |
| `2026-12-20T17:08:22Z` | **END pin & Invariance Proof:** Pinned `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; verified `cmp` identity against `START_*` and verified `BLIND_FREEZE_SHA256.txt` invariance (`hashes/INVARIANCE_PROOF.txt`). |

---

## 8. Hash Invariance & Strict Isolation Proof

- **Zero git commands executed.**
- **Zero `/tmp` files written:** `TMPDIR` was confined to `.../independent_audit_frontier_c_stream_a_surface_gemini_20261220/tmp` (and `$root/.replay.*` inside `replay/` during `reproduce.sh`), zero shell here-docs were used, and all scripts were created via `write_file` and run with `python3 -B` and single-threaded BLAS/OMP variables.
- **Target read-only invariance (all 18 files in `recurrence/frontier_c_surface_trapped_c1_witness/`):**
  - `START_SHA256.txt` SHA-256: `2dd035947e2393dde9b909a503ef528e1bfc8f5d1b3a0f072e9c2999443f27db`
  - `END_SHA256.txt`   SHA-256: `2dd035947e2393dde9b909a503ef528e1bfc8f5d1b3a0f072e9c2999443f27db` (**IDENTICAL**, `cmp` exit 0)
  - `START_STAT.txt`   SHA-256: `46f5d5c7cf52294f2294fca58e09f6dd1e5c889f61e021a5ae440aab8f9005c0`
  - `END_STAT.txt`     SHA-256: `46f5d5c7cf52294f2294fca58e09f6dd1e5c889f61e021a5ae440aab8f9005c0` (**IDENTICAL** in `size`, `mtime_ns`, `mode`, `type` for all 18 files, `cmp` exit 0)
- **Blind freeze immutability:**
  - `BLIND_FREEZE_SHA256.txt` SHA-256: `a333f67816f8e71177530dd4095579767d9225550a69f2344bf35f8cd47fae1d`
  - `blind/BLIND_VERDICTS.md` SHA-256: `7686392fda151c5852b11bb2200397f298e544d5a95ef33c96c760df0f009824` (all 9 frozen blind artifacts verified unaltered at `2026-12-20T17:08:22Z`).

### Key Audit Artifacts
- [REVIEW_FRONTIER_C_STREAM_A_SURFACE.md](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/REVIEW_FRONTIER_C_STREAM_A_SURFACE.md)
- [blind/BLIND_VERDICTS.md](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/blind/BLIND_VERDICTS.md)
- [hashes/START_SHA256.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/START_SHA256.txt) · [hashes/END_SHA256.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/END_SHA256.txt)
- [hashes/START_STAT.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/START_STAT.txt) · [hashes/END_STAT.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/END_STAT.txt)
- [hashes/BLIND_FREEZE_SHA256.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/BLIND_FREEZE_SHA256.txt) · [hashes/INVARIANCE_PROOF.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/hashes/INVARIANCE_PROOF.txt)
- [logs/replay_reproduce.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_stream_a_surface_gemini_20261220/logs/replay_reproduce.log)

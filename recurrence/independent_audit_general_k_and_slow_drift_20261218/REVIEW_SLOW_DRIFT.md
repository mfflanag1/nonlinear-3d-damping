# Independent blind referee audit of `recurrence/track_b_slow_drift/` ("Slow orbit averages", Track B / Paper 5A successor, draft of 18 Dec 2026)

**Object:** `recurrence/track_b_slow_drift/`: the paper (`paper/main.tex`, 2181 lines, no `\input`; `paper/main.pdf`, 28 pages) and its `verify/` package (19 manifest entries).
**Date:** 18 December 2026, 14:22–15:23 UTC (report written 15:23–15:40 UTC).
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model hostile referee. I did not write any part of the package.

**Isolation:**
- I wrote only this file and `scratch/` in `recurrence/independent_audit_general_k_and_slow_drift_20261218/`. `REVIEW_GENERAL_K.md` is Audit 1.
- Every other directory was treated as read-only. That includes the package, `track_b_alltime/`, `track_b_positive/`, `general_k_analytic_stability/`, `fable_phase5/` and `alltime_shell_rigidity/`.
- All replays ran on the copy `scratch/snapshot_slow_drift/`.
- I ran no git, GitHub, network or research-handoff registry commands, and updated no registry.
- One slip: a shell command in the end pin wrote a throwaway file listing to `/tmp/x_list_unused`. I deleted it at once, and the slip is logged. Nothing else was written outside the audit directory.
- The blind protocol is logged with SHA-256 freezes in `scratch/blind_timeline_sd.log`.

---

## 0. Verdict

**Supported as an analytic research draft. No falsification.**
- I re-derived by hand every displayed identity in §§2–6 and §10. Every exact coefficient in §§5–6 was checked symbolically: $-24B_3$, $32/63$, $-256/21$, $\pm8/35$, $2/15$, $8/105$, and the identity (20).
- The orbit geometry of §8 agrees with direct orbit integration to $10^{-9}$ or better, on two true polytropes ($k=3/2$ and $k=3$). The phase measure $d\mu=8\pi^2wJT\,dE\,dJ$ reproduces the stellar mass to $10^{-6}$.
- Every exponent in §§7–9 that I recomputed agrees with the paper. These include the axial rates $1/32,1/32,1/16,1/32$ with endpoint $27/32$, which fix $\beta<1/32$; the clipping exponents; the $L^{6/5}$ tail $\delta^{2/3}$; and the block parameters.
- In total I ran 72 symbolic and 50 numerical blind checks, and 13 post-unblind checks. All pass.

| Class | Count | Items |
|---|---|---|
| Fatal (F) | 0 | none |
| Substantial gap (SG) | 0 | none |
| Locally repairable gap (LRG) | 3 | LRG-1 (unquantified polynomial chart/primitive bounds $\xi^{-m_0'}$, $\rho^{-m}$ in Lemma 8.1 and §9.1), LRG-2 (uniform sublevel bound (44) at the two corners), LRG-3 (the angular $C^2$ bound (17) behind Theorem 4.2(2)) |
| Formula/sign slip (FS) | 0 | none found in the paper or in `verify/` |
| Exposition/scope (ES) | 8 | ES-1 … ES-8 (§5) |

**Seam to the imported manuscripts.** Every input imported from [B] = `track_b_alltime` §§1–4, from [Positive] = `track_b_positive` §2, and from LMR is present as used, with identical normalization (§3). Two attributions are loose (ES-3, ES-4); neither is a gap.

**Scope.** The brief's phrasing matches what the paper proves. Specifically:
- rotating bars are tracked through $c\sqrt{\log(1/\delta)}/\delta$;
- the principal bar is tracked, including its phase, through $\delta^{-1-\beta_*}$ with $\beta_*$ existential;
- the full projected field is locked through $\delta^{-1-\beta}$, $0<\beta<1/32$, only under exact axial symmetry; without symmetry only the spherical component is locked;
- all-time control holds only for spherical launches and for launches saturating a constrained Casimir minimum;
- full-field mean-square statements need (MS) except in the saturated and prepared cases.

The paper's "Limits of the conclusions" paragraph and STATUS "Open" state this correctly. Nothing here settles a fixed-amplitude orbit (Rung 7). The paper says the same.

---

## 1. Integrity pin (start and end)

| Object | Required SHA-256 | Start 14:22:40Z | End 15:22:55Z |
|---|---|---|---|
| `PACKAGE.sha256` | `4d105485ed57e071c8c917ac4937bf08a7a83def55ce9cf14ffaa998c266caae` | match | match |
| `paper/main.tex` | `7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000` | match | match |
| `paper/main.pdf` | `52b2f80fbb48ca1645cccc5aa7b74a569fffe9e56339f30b9794bd3b334e6751` | match | match |
| `shasum -a 256 -c PACKAGE.sha256` | 19 entries | 19/19 OK | 19/19 OK |
| Unlisted / missing files | — | 0 / 0 | 0 / 0 |
| Files newer than the audit start | — | — | 0 |

The snapshot `scratch/snapshot_slow_drift/` (`cp -Rp`) verified 19/19 before and after the replay. No `.replay*` residue remained.

---

## 2. Blind phase

**Protocol.**
- From 14:22:46Z to 15:18:44Z I read only `paper/main.tex`.
- At 15:18:44Z I froze `scratch/blind_notes_sd.md` (`834d60eb…a034f`) together with all blind scripts and outputs; 7 hashes are in the timeline.
- Stage 2 followed (§3 below). Its notes were frozen at 15:20:02Z (`stage2_seam_notes_sd.md`, `921af008…f8ea`).
- Only then (15:20:02Z) did I open STATUS.md, HANDOFF.md, milestone.json, `verify/AUDIT.md` and `verify/*`.

### 2a. Symbolic checks (`scratch/sd_blind_symbolic.py`, SymPy; 72/72 PASS)
Two initial FAILs were harness artefacts, both fixed before the freeze:
- float contamination through `nsimplify` in the $Z^4$ rotation test, replaced by an exact Cayley rational rotation;
- summed powers passed to a log-exponent extractor, replaced by term-by-term exponents.

| Item | Check |
|---|---|
| Funk multiplier | $p_\ell=P_\ell(0)$; $p_2^2=1/4$, $p_4=3/8$, $9/16$ ratio, monotone $\lvert p_\ell\rvert$, $\sqrt\ell\lvert p_\ell\rvert\to\sqrt{2/\pi}$; Funk transform numerically; $\mathcal F^2$ zonal kernel $2/(\pi\sqrt{1-t^2})$ has multiplier $p_\ell^2$ |
| Green kernels | $k_\ell$ for $\ell=2,3,4,7$; $\int t\,k_\ell$ formula; tail ratios in (13) |
| Brackets | $\{L_1,L_2\}=L_3$; $\{f(\mathbf L),g(\mathbf L)\}=J^{-1}n\cdot(\nabla_nf\times\nabla_ng)$; $Y=-n\times\nabla_nH/J$; $[f,L_3]=\nabla f\cdot(e_3\times n)$ |
| (18) rotating bar | exact solution for an *arbitrary* traceless $M_2$; $A=-(b/\lambda)(H-\Omega L_3)$; $\dot A=-\Omega[A,L_3]$; period $\pi/\Omega$ |
| Thm 5.2 moments | $\int Z^2=\tfrac2{15}\operatorname{tr}N^2$, $\int Z^3=\tfrac8{105}\operatorname{tr}N^3$, $\int Zn_3^2=\tfrac2{15}N_{33}$, $\int Z^2n_3^2=(2\operatorname{tr}N^2+8(N^2)_{33})/105$; third- and fourth-moment coefficients; $Z^4$ rotation invariance ($768/35$ both); Vandermonde recovery |
| (19) and Prop 6.1 | $[x,y]_1=z$; $[Q,Z]_1=-24B_3$; $[B_3,Q]_1$; $\int W_4[B_3,Q]_1=32/63$; $\int W_4[B_3,Z]_1=0$; $\int Z[B_3,Q]_1=-8/35$, $\int Q[B_3,Z]_1=+8/35$; $\dot A(0)=-24B_3(ug-vh)/J$; $\int W_4\ddot A(0)=-\tfrac{256}{21}h(ug-vh)/J^2$; $\dot H(0)=0$ by oddness |
| Prop 6.2 (20) | exact in a 3-label rational model with arbitrary symmetric $G$, $\widetilde G$: both sides $-5623306/7875$; $d\mathcal W/d\tau=0$ in the same model |
| Thm 6.3 | Legendre identity; $[3z^2-1,F]_1=-6z\partial_\varphi F$; nonzero degree $\ell\pm1$ parts ($\ell=2,4,6$); operator monotonicity behind $c'<1$; Woodbury $G=K(1+K)^{-1}$ |
| §7 | $N''(f_*)=1/w$; exterior $L^1$ exponent $(k-1)/(k+1)$ |
| §8 geometry | $2Ey-B_0-J^2=(y-a)(d-y)C_0$; $J^2=adC_0(0)$; chord formulas; Jacobian $-(B_0'')^2/2$; $\int dm/y=\pi/\sqrt{ad}$; $B_0''=M/(2r^3)+2\pi\rho$; Binet rate; $\kappa^2$ and circular advance $2\pi/\sqrt{1+rM'/M}$; Lemma 8.1 primitive identities |
| §9 exponents | (47): $1/32,1/32,1/16$, errors $1/16$ and $1/32$, endpoint $27/32$; block parameters $N=1/b$, $\omega=b^q$, $\eta=b^3$, $\epsilon=b^{q+6}$ give $O(b)$ for every non-$\delta$ term; $\xi=\eta^6$; clip exponent |

### 2b. Numerical checks (`scratch/sd_blind_numeric.py`, SciPy; written from the paper only; 50/50 PASS)
Stars: true Lane–Emden polytropes $k=3/2$ ($p=3$, $R=6.896849$, $M=2.018236$) and $k=3$ ($p=9/2$, $R=31.836463$, $M=1.737799$), in units $y(0)=1$, $4\pi\rho=y^p$.

Harness fixes made before PASS, none affecting the paper:
- Hermite–Genocchi quadrature for $C_0$, graded toward the smallest node;
- a centre-clustered radial FE mesh;
- an explicit small-$l$ near-circular selector;
- thresholds made scale-aware;
- quadrature order raised across the $C^2$ kink at $R^2$.

| Test | Result |
|---|---|
| Phase measure $\int f_*\,dz/M$ with $d\mu=8\pi^2wJT\,dE\,dJ$ | **1.000000 / 1.000000**; $\int U(\varphi_i\varphi_j)\,d\mu=W_{ij}$ to $\le10^{-2}$ (discretization); Jensen $\le1.0004$ |
| (32) $T$, $\Delta$ vs direct orbit ODE | rel. err **1.7e-9** ($k=3/2$), **2.4e-12** ($k=3$); $J^2=adC_0(0)$ to 2.6e-11 / 1.7e-6 |
| §8 ranges on $E\le e_b$, $e_0<e_b<e_0/2$ | all pericentres $<R$; $\pi<\Delta<2\pi$; $(\Delta-\pi)/J\in[0.41,0.92]$; $B_0''>0$ and decreasing; $(J_c^2-J^2)/(d-a)^2\in[C_0(m_0)/4,\max C_0/4]$; circular limit error $9\times10^{-5}\to9\times10^{-7}$ |
| $2\pi-\Delta\ge c_1$ | min **1.1e-2** ($k=3/2$), **6.0e-6** ($k=3$), attained at near-circular orbits $r_c\approx0.9R$ and matching the circular formula (5.1e-6). See ES-1. |
| Prop 5.1 (discrete $\mathcal G$, 120 FE nodes) | $\lambda_*=0.1548/0.1453\in(0,1)$; Perron vector sign-definite; top eigenvalue simple; $\lambda_{\max}(G_4)=0.023/0.021<\lambda_*$; $K_4\le\tfrac9{16}K_2$; $u_*>0$ near $J=0$, $u_*/J$ nonconstant |
| Prop 6.1 input | $G_2$ kernel positive up to discretization (min/max $\ge-7\times10^{-7}$), positive diagonal |
| Prop 6.2 independence | rows of $\widetilde G$ and $G$ not proportional ($\lvert\cos\rvert\le0.99985$) |
| Lemma 3.1 (11) rate | $\ell^2\sup_r\|Uk_\ell\|_\mu/\sqrt{\log}=0.54,0.70,0.79,0.83,0.85$ ($\ell=2\ldots32$), slope $-1.80$; $\ell^3\sup_s\|g_\ell\|/\sqrt{\log}=0.41\to0.50$ ($\ell=2\ldots8$). This supports $\ell^{-3}\sqrt{\log}$. |

`scratch/sd_blind_debug.{py,out}`: the $k=3$ $J^2$ residual converges with quadrature order ($4.8\times10^{-1}\to3\times10^{-2}\to1.7\times10^{-6}$ at $n=12/40/120$, median $4\times10^{-14}$). The worst case is a near-radial orbit with outer turn $d=3261>R^2=1014$, where $C_0$ crosses the $C^2$ surface kink.

### 2c. Frozen blind verdict
No falsification. Five LRG candidates and the imported inputs were carried to Stage 2 and unblinding.

---

## 3. Stage 2: seam to [B], [Positive] and LMR (frozen before unblinding)

Sources checked (read-only). The frozen Stage 2 notes cite [B]'s signed correlation and windows results as "Lemma 4.3" and "Cor. 4.4". The [B] PDF numbers them Lemma 4.2 and Corollary 4.3, which this table uses.
- `track_b_alltime/paper/main.tex` lines 1–720, sha `e0a16aa7…d578`;
- `track_b_positive/paper/main.tex` §2, sha `c164a8dd…d52b`.

Both hashes equal those recorded in the package's `AUDIT.md` input table.

| Imported item | Source | Finding |
|---|---|---|
| "inverse-window result is Thm 1.1; slow equation in §4; Thm 1.2 concerns launch sizes; only analytic parts of §§1–4" | [B] Thm 1.1 (field variance), Thm 1.2 (two launch sizes; part (2) is the CAP radial gap mode, proved in [B] §§7–8), §4 (slow) | **Correct.** The CAP in [B] is confined to Thm 1.2(2), which slow drift does not use. |
| (3) gap, centred slice $X$ | [B] (lmr), (dual): $X=\{\langle\Delta h,b\rangle=0\}$, constant $1-\gamma$ | **Identical** |
| (5) static form | [B] (static): $(V,h)-((1-\Pi)\mathcal JV,(1-\Pi)\mathcal Jh)=-(A,\mathcal Jh)_{\mathcal X}$ for all $h\in\dot H^1$ | **Identical**, since $(A,\mathcal Jh)_{\mathcal X}=(A,\Pi\mathcal Jh)$ |
| (9) slow equation | [B] (slow), valid with or without eigenmodes by the signed-correlation Lemma 4.2; [B] §4.2 gives $\Pi\{P,\mathcal JV\}=-J^{-1}\nabla P\cdot(n\times\nabla H)$ | **Identical** to $[b,H]$ |
| §7 item 1: $\mathcal D(F)=O(\delta^2)$, $\|g\|_2+\|u\|=O(1)$, $\lvert a'\rvert=O(\delta^2)$, limits $wq_1$, lsc | [B] Thm 1.1, Lemma 2.1 (lem:cost) | **Present.** The stronger (deficit) is proved in slow drift itself. |
| §7 item 2: instantaneous limits $\Pi q_1=A(\tau)$ with no spectral hypothesis; $\mathcal T$ compact, $\mathcal T(wq)=\mathcal R\Pi q$ | [B] §4 ("holds whenever $\tau_n\to\tau$"), §4.3 | **Present** |
| §7 item 3: (27) fast / (MS) | [B] Cor. 4.3 (windows), stated on the full $\mathcal Y$ | **Present**; symmetry-sector restriction see ES-4 |
| $\mathcal D$ with exterior price | [B] (cost), $Q'(f_*)=(e_0-E)_+$ | **Identical** |
| Lemma 8.2: $L^{6/5}$ interpolation | [B] lem:cost proof: $\|\rho\|_{5/3}^{5/3}\le C\|F\|_\infty^{2/3}\int\lvert v\rvert^2F$, then $L^1$ weight $7/12$ | **Present.** $7/12+\tfrac35\cdot\tfrac5{12}=5/6$, giving tail field $\delta^{2/3}$ (post-check). |
| (45): "two translation terms of [B, §4]"; frame identity | [B] (weak): $-(a'/\delta)\cdot\int f_*\nabla\psi-a'\cdot\int G\nabla\psi$; $\int f_*\nabla P=-\int wPDv=0$ | **Identical** |
| $d\mu=8\pi^2wJT\,dE\,dJ$ "from [B, Lemma 3.1]" | [B] Lemma 3.1 gives conditional averaging, uniform angles by the polar volume element, $T$ and $\Delta$. It does **not** display the constant. | Constant correct (my numerics). Attribution loose: ES-3. |
| (44) sub adapts "[Positive, §2]" | [Positive] §2 "Uniform sublevel bound": fixed outer turn $b_1$, $p=\sqrt a$, analyticity, $\Delta-\pi\asymp J$, $\Delta\le2\pi-c$ | **Present.** Slow drift's interior version is a specialization plus a central-corner argument (LRG-2). |

---

## 4. Result-by-result table

| Result | Claim | Hand derivation | Independent numerics / symbolic | Verdict |
|---|---|---|---|---|
| §2 static metric | $4\pi B=S_\ell-W+p_\ell^2U^*U$; $V_\ell=-p_\ell D_\ell^{-1}U^*A_\ell$; $G_\ell=p_\ell^2UD_\ell^{-1}U^*=K_\ell(1+K_\ell)^{-1}$; $\mathcal W=B(V,V)$ | ✔ (no $4\pi$ / $2\ell+1$ slip) | ✔ Woodbury, measure 1.000000 | **Correct** |
| (9) → (1) | weak slow equation = Hamiltonian transport $\dot A+[A,H]=0$, $H=\Pi\mathcal JV=-\mathcal GA$ | ✔ (skewness, $\{b,w\}=0$, odd $h$ invisible) | ✔ bracket identities | **Correct** |
| Lemma 3.1 / (11) | $\|H_\ell(s,\cdot)\|\le C\ell^{-3}\sqrt{\log}\,a_\ell$; log-Lipschitz $\nabla_nH$; compactness | ✔ (joint density (12), split at $1/\ell$) | ✔ rates, slope $-1.80$ | **Correct** |
| Thm 1.1 existence, strong continuity | global weak solutions, strongly continuous; sphere distributions, $\mathbf M$, $\mathcal W$, $\mathcal E$ conserved | ✔ ((14), (15) smallJ with cutoff $h$ and $N=h^{-1/10}$; renormalized transport on each sphere) | ✔ $d\mathcal W/d\tau=0$ in label model | **Correct**; ES-8 (cite DiPerna–Lions) |
| Spherical / common-axis locking | axial solutions constant; spherical data rigid among all solutions; equilibria $m+aQ_\ell$ | ✔ | ✔ `algebra.log` "common axis 0" reproduced | **Correct** |
| Prop 4.1 | comparison with a regular solution, $\exp(C\int K)$ | ✔ | — | **Correct** |
| Thm 4.2(1) | uniqueness for $a=0$ on $J<j_0$ (Osgood $z'\le Cz\log(1/z)$) | ✔ | — | **Correct** |
| Thm 4.2(2) | uniqueness for $\lvert a\rvert\le M_0e^{-\kappa/J}$ via (17) | ✔ given (17) | — | **Correct modulo LRG-3** |
| Prop 5.1 | top eigenvalue $\lambda_*\in(0,1)$, eigenspace $u_*Q$ | ✔ (Perron on undressed inverse; $K_4\le\tfrac9{16}K_2$; monotone $x/(1+x)$) | ✔ $\lambda_*=0.155/0.145$ | **Correct** |
| (18) exact rotating bars | $A=u\,Q(R_{-\Omega\tau}n)+d\,n_3$ with matched odd dipole | ✔ | ✔ arbitrary traceless $M_2$ | **Correct** |
| Thm 5.2 | orbital stability mod rotations (about $e_3$ if $\Omega\ne0$, all of $SO(3)$ if $\Omega=0$) | ✔ (strict gap, conserved dipole, moments, Vandermonde) | ✔ moment identities | **Correct** |
| Prop 6.1 | $\dot A(0)\ne0$, $\dot V(0)=0$, $\|\mathsf P_4V(\tau)\|\ge c\tau^2$, so not a rigid motion | ✔ (test beyond outer turns of the first support kills $ug$; $p_4=3/8$) | ✔ $-256/21$, $32/63$; **post**: rotated $Q$, $Z$ have zero $W_4$ moment, so a fresh $R\in SO(3)$ at each time cannot cancel $\mathsf P_4$ | **Correct** |
| Prop 6.2 (20) | $\tfrac{d}{d\tau}\|V\|^2_{\dot H^1}\ne0$ for some data | ✔ (independence by turning singularity and Abel inversion) | ✔ exact rational model; rows non-proportional | **Correct** |
| Thm 6.3 | all continuous linear invariants $=\ell(m)+\alpha\cdot\mathbf M$; rotation-invariant conserved quadratic forms $=Q_0(m)+\int cA^2+c_1\lvert\mathbf M\rvert^2+c_2\mathcal W$ | ✔ (degree $\ell\pm1$ ranges, codimension one at $2\times2$, compact label compressions) | ✔ Legendre, $\ell\pm1$; package `invariants.log` agrees | **Correct** (as scoped: quadratic and rotation-invariant) |
| Thm 7.1 (sat) | saturation $\Rightarrow$ uniform phase-$L^2$ and field tracking | ✔ (orth + gap + deficit) | — | **Correct** |
| Thm 1.2 / (30) prepared launches | compact $C^1$, same positive set, mass, inversion symmetry; tangent $wq[A_0]$ | ✔ (relative change $\le C\delta^{1/2}$; $\mathcal L(0)=O(\delta^{1/4})$; $C^1$ since $n=\mathbf L/J$ is smooth on the label support and $V\in C^{1,\alpha}$) | ✔ exponents | **Correct** |
| §8 / Lemma 8.1 | primitive $W_0$ inverting planar orders $0,\pm2$; bounds $C\xi^{-m_0'}$ | ✔ identities and divisor $\lvert e^{2i\Delta}-1\rvert\gtrsim J$ | ✔ $T$, $\Delta$ to 1e-9; $2\pi-\Delta\ge c_1$ | **Correct; LRG-1** for the exponent |
| Lemma 8.2 (modcoer) | $\mathcal L\ge c(\|r\|^2+\|h\|^2)-C\delta^\nu$ | ✔ (convex conjugate $N^{*\prime\prime}=w$; $L^{6/5}$ tail) | ✔ | **Correct** |
| §8 horizon | Gronwall gives $c\sqrt{\log(1/\delta)}/\delta$ for the rotating family | ✔ ($\xi=\eta^6$, $\xi^{1/2}/\eta=\eta^2$) | ✔ | **Correct**; constants tiny (ES-1) |
| (50) block identity | block length $L=\delta^{-1/2}$, $\delta^{b_*}\le\rho\le\rho_0$, error $C\rho^{-m}\|P\|_{(2)}\delta^{a_1}$ | ✔ (two smoothing radii: action radius $\ll$ normal radius; symmetric partition split of $B_j$ is skew; the scalar divisor depends only on actions; every $1/J$ factor sits on $J\ge\rho$ or in the logarithmic lift (54)) | ✔ (PDF eq. (50) = this estimate) | **Correct; LRG-1/LRG-2** for $m$, $\kappa$ |
| Thm 9.1 (adbound) | $\lvert\mathcal W_\delta(t)-\mathcal W_\delta(p)\rvert\le C\delta^\alpha(1+\delta\lvert t-p\rvert)$ | ✔ (polarization exact for the regularized functional; only outer endpoints pay) | — | **Correct** ($\alpha$ existential) |
| (43)/(47) axial and spherical locking | $\sup_{\lvert t-p\rvert\le\delta^{-1-\beta}}\|V_\delta(t)-V_\delta(p)\|=o(1)$, $0<\beta<1/32$; spherical component without symmetry | ✔ | ✔ exponents; **post**: package `windows.py` gives the same 5-tuple | **Correct** |
| Thm 9.2 (principal bar) | tracking incl. phase through $\delta^{-1-\beta_*}$ with rate $\delta^{c_{\rm tr}}$ | ✔ (57) clip: coefficient $(1-C\xi)/w$ on $G$; off-core $L^1$: $\xi^{1/2}+\delta\xi^{-k-1}+\delta^{(k-1)/(k+1)}$ with $\epsilon<1/(2(k+1))$; (58) via $L^1$–$L^2\to L^{6/5}$ against $L^6$ lift; (59) budget; five regular moments; skew $\mathsf L$; error $\delta^{-\beta_*}(\delta^c+\delta^{1/2})$ | **post**: $\mathsf L$ skew on the 5-dim quadrupole space, spectrum $\{0,\pm i,\pm2i\}$, so $e^{h_0\mathsf L}$ is orthogonal and there is no amplification; turn average of the bar vanishes, so the optimal constant-subtraction variance $=\|V(0)\|^2$ | **Correct** |
| Thm 10.1 | $\mathcal Pq_1=\mathcal PA_0$ for the three symmetry rows; spherical all-time projected field; unique constrained minimizer (60); (61) uniform bound | ✔ (Casimir construction; cross term $(p,(1-\mathcal G)A_c)=0$; example (62)) | — | **Correct** |

---

## 5. Findings

### LRG-1 — polynomial dependence of chart and primitive bounds (Lemma 8.1, lines 1185–1207; §9.1 and (50), lines 1427–1680)
**Where.** Lemma 8.1 asserts phase derivatives of the primitive $W_0$, through order two and after two slow derivatives, bounded by $C\xi^{-m_0'}$ on $J,\ d-a\ge\xi$. §9.1 and the proof of (50) assert $C^1$ bounds $C\rho^{-m}N$ for $b_j$ and $C\rho^{-m}$ for $Y$ in the angular charts. Both are justified by "differentiating (32), the period and flow estimates, and the chart map".

**Gap.** Every power-law conclusion in §§8–9 needs these bounds to be *polynomial* in $\xi^{-1}$, $\rho^{-1}$. The derivative orders are fixed and the dependence is plausible, but neither exponent is computed:
- the divisor $\lvert e^{2i\Delta}-1\rvert\gtrsim J$ near radial orbits;
- the degenerate circular end, where $d-a\to0$ and $(J_c^2-J^2)\asymp(d-a)^2$ (my numerics confirm the two-sided bracket);
- the $C^4$ (not analytic) surface kink of $B_0$ at $y=R^2$ for crossing orbits.

**Why not SG.**
- Only the existence of *some* finite $m$ is used. The $\delta$-exponents $a_1$, $\beta_*$, $c$ are explicitly existential, and the parameter balances leave room ($\rho\ge\delta^{b_*}$ with $b_*$ free).
- My symbolic chart identities and the orbit-integration check (1e-9) leave no doubt that the quantities are smooth with polynomially degenerating derivatives at the boundary strata.

**Repair.** One lemma listing, per stratum (near-radial, near-circular, surface crossing), the order of vanishing of $T$, $\Delta-\pi$, $2\pi-\Delta$, $\det$ of the action map and $J_c^2-J^2$, and deducing $m_0'$ and $m$ by the chain rule.

### LRG-2 — uniformity of the sublevel bound (44) at the two corners (lines 1450–1495)
**Where.** (44) $\lvert\{\lvert\nu_j\rvert\le\omega\}\rvert\le C\omega^\kappa$, $\kappa>0$, proved by covering the closed label domain with finitely many rectangles on each of which some $p$-derivative of order $\le q_*$ is bounded away from zero.

**Gap.** Two points carry the argument:
- at the central corner, analyticity of $\Delta$ in $p=\sqrt a$ through $p=0$ is obtained by a contraction on even analytic functions;
- at the surface corner, $d\to R^2$ where analyticity fails, the bound is "positive first derivative".

The compactness step then needs these neighbourhoods to be *uniform*. This is asserted in one sentence each. $\kappa$ and $q_*$ are never estimated.

**Why not SG.**
- [Positive] §2 proves the same structure with a fixed outer turn, and the two corner arguments are standard.
- The explicit axial theorem ((43), $\beta<1/32$) does not depend on $\kappa$. It uses only compact noncritical patches plus an $O(\rho)$ strip, as `AUDIT.md` also states, and I confirmed that its exponents need no $\kappa$.

**Repair.** State $\kappa$ (e.g. $1/q_*$ for the order realized at each corner) and write the uniform-neighbourhood argument as a short lemma.

### LRG-3 — the angular $C^2$ bound (17) behind Theorem 4.2(2) (lines 517–540)
**Where.** (17) $\|\nabla_n^2\mathcal Ga\|_\infty\le C\|a\|_\infty$. Its proof is a paragraph:
- the $L^1$ rotation modulus $O(h\log(e/h))$ of the $\mathcal F^2$ kernel;
- angular $1/2$-Hölder continuity of the source of $\mathcal FV$;
- "two angular derivatives of its Newton integral are bounded … subtract at each source radius the value in the observation direction".

**Gap.** The final step is a Hölder-potential estimate in mixed coordinates, with Hölder continuity in angle only and $L^\infty$ in radius. I checked that the subtracted kernel integral converges absolutely: $\int(a+b)^{-3}a^{1/2}\,a\,da\,db<\infty$, with $a$ the angular and $b$ the radial separation. So the claim holds. But this is the only place where the exponential-tail uniqueness class gets its $L^\infty$ strain bound, and it is not written out.

**Why not SG.** It is standard potential theory and my convergence check closes it.

**Repair.** Add the three-line kernel estimate. Note that $C$ depends on the stellar radius through the support of the source.

### ES notes

| ID | Note |
|---|---|
| **ES-1 (constants are qualitative)** | $c_1$ in $\Delta\le2\pi-c_1$ is star- and $e_b$-dependent. On $E\le e_b$ ($e_0<e_b<e_0/2$) I find $\min(2\pi-\Delta)=1.1\times10^{-2}$ for $k=3/2$ but $6.0\times10^{-6}$ for $k=3$, attained at near-circular orbits with $r_c\approx0.9R$; it is $2.9\times10^{-6}$ at the $e_b$ circle. $c_1\to0$ as $e_b\to e_0/2$, since $rM'/M\to0$ where the density vanishes. This feeds every §8 constant. So "$c\sqrt{\log(1/\delta)}/\delta$" and "$\delta^{-1-\beta_*}$" carry no numerical content for centrally concentrated stars. Say so next to Theorem 1.2. |
| **ES-2 (existential exponents)** | $\alpha,\beta_*,c_{\rm tr},\kappa,a_0,a_1,b_*,m,m_0',\nu$ are all existential. Only $1/32$ (axial) and the clipping exponents are explicit. The paper and STATUS say so. A one-table summary of which exponent depends on which would help the reader. |
| **ES-3 (attribution of the phase measure)** | Line 170 attributes $d\mu=8\pi^2wJT\,dE\,dJ$ to [B, Lemma 3.1]. [B] Lemma 3.1 contains the polar volume element and the conditional-averaging statement but not this constant. The constant is correct (my $\int f_*dz/M=1.000000$ on two stars). Add the two-line polar integration. |
| **ES-4 ((MS) on symmetry sectors)** | [B] Cor. 4.3 is stated on the full $\mathcal Y$. The restriction "the sampling argument restricts to each closed preserved symmetry subspace" (lines 988–989) is correct: sampled invariant laws are supported in the closed invariant subspace, and the point-spectrum argument applies to the restricted unitary group. But it is new and should be stated as a remark with this one-line proof. |
| **ES-5 (symbol overloading)** | Overloaded symbols: $b$ (test function in (9), dipole bump $b(s)$ in (18), block parameter $N=1/b$); $L$ (block length, $L_3$, $\mathsf L$, $\mathcal L$); $D$ (generator, $D_\ell$, $D_*$, $D_0$, $D_j$); $m$ (sphere mean, finite power, Fourier order); $\beta$ (renormalization $\beta(a)=\sqrt{1+a^2}-1$, dipole coefficient in §5, exterior exponent $(k-1)/(k+1)$ in §8, window exponent, $\beta_*$); $c$ (odd profile, rate exponent "may decrease finitely many times"). |
| **ES-6 (replay warning filter)** | `verify/replay.py` line 82 matches `warning:` but not `pdfTeX warning (dest):`-style lines. My broad case-insensitive rebuild grep found no warning of any kind, so there is no consequence. Widen the regex. |
| **ES-7 (receipt)** | `milestone.json` is an unfiled local proposal whose `base_revision` is copied from the neighbouring receipt and "has not been checked against a live revision". This is correct as an isolation choice. A future filing must re-base it. Nothing in this audit filed or updated it. |
| **ES-8 (citations)** | §3's renormalized transport on each sphere ($A\in L^2$, $Y\in L^2_\tau H^1$, mollifier commutator) is the DiPerna–Lions argument with exponents $(2,2)$, and is correctly applied. Cite DiPerna–Lions. Likewise cite Osgood's lemma for Thm 4.2(1). |

**Checked and found sound (HANDOFF "review priority").**
- *Two torus angles and the Jacobian:* symbolic $-(B_0'')^2/2$; orbit integration 1e-9.
- *Uniform sublevels of $\Delta$:* LRG-2.
- *Skew pieces of the normal derivative:* $(\lambda B_j+B_j\lambda)/2$ is skew, and the extra term is $\tfrac12Y\cdot\nabla\lambda$.
- *Distinct smoothing radii:* the action radius is much smaller than the normal radius; the commutator in (52) costs the former, the differentiated norm the reciprocal of the latter, and the zero mode is retained.
- *Every $1/J$:* each sits on the cut $J\ge\rho$ or in the logarithmic lift (54) with numerator $\lvert x\rvert$.
- *Core clipping and off-core $L^1$:* (57)–(58) as in §4.
- *Upper norm budget:* (59).
- *Independent radial and momentum controls:* (56).
- *Five-dimensional orthogonal rotation:* post-check.
- *§8 primitive before commuting the invariant bracket:* (40), re-derived.
- *Centre of the modulated energy:* $N^{*\prime\prime}=w$.
- *Logarithmic velocity integral:* (54).

---

## 6. Replay of `verify/reproduce.sh` on the snapshot

`sh verify/reproduce.sh` (Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0; pdfTeX 1.40.29, TeX Live 2026; Poppler 26.02.0) passed in 5.9 s.
- 19/19 manifest and receipt references before and after.
- `algebra`, `controls`, `invariants`, `windows` and `response` all **MATCH** their saved logs byte for byte. The negative controls are rejected as recorded: wrong rotation sign $-8\Omega xy$; wrong metric; broken reciprocity; uncorrected primitive; dropped radial or momentum control; isotropic smoothing; cross-frequency multiplier.
- Three pdfLaTeX passes with shell escape disabled gave a clean final log. All 28 pages render.
- The rebuilt PDF and `build.log` are **byte-identical** to the pinned files.

Log: `scratch/replay_slow_drift.log`.

**Independent PDF verification.** I rebuilt from the snapshot's `main.tex` in `scratch/pdf_rebuild_sd/` with the same `SOURCE_DATE_EPOCH`. The PDF is byte-identical (`52b2f80f…6751`), 28 pages. A broad case-insensitive grep of the log for warning/overfull/underfull/undefined/missing character gives **0** hits (only the `infwarerr` package banner), and there is no `??` in the text. The PDF's equation (50) is the block estimate, as the brief assumes.

**Post-unblind checks** (`scratch/sd_post_checks.{py,out}`, 13/13 PASS):
- Thm 9.2 skew generator, spectrum, orthogonal propagation and variance identity;
- Prop 6.1 rotation-degree invariance with an exact Cayley rotation, and $p_4=3/8$;
- Lemma 8.2 interpolation weight and the $\delta^{2/3}$ tail;
- package `windows.py` exponents equal to my blind (47) set.

The package's diagnostics are spot checks on toy models ("no error bounds or spectral conclusions"), and its own text says they play no role in the proofs. My blind scripts are independent of them and cover:
- the true polytropes;
- the $8\pi^2$ measure;
- orbit integration of $T$ and $\Delta$;
- the $\ell^{-3}\sqrt{\log}$ rate;
- the discrete Perron structure for Prop 5.1;
- the size of $c_1$.

The package's reported quadrupole eigenvalue $0.0453$ ("for the chosen bump") is a different, bump-weighted quantity from my global $\lambda_*\approx0.155$, so the two are not compared.

---

## 7. End-of-audit hash pin

| Object | SHA-256 at 15:22:55Z |
|---|---|
| `PACKAGE.sha256` | `4d105485ed57e071c8c917ac4937bf08a7a83def55ce9cf14ffaa998c266caae` (= required) |
| `paper/main.tex` | `7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000` (= required) |
| `paper/main.pdf` | `52b2f80fbb48ca1645cccc5aa7b74a569fffe9e56339f30b9794bd3b334e6751` (= required) |
| Manifest | 19/19 OK; listing identical (0 unlisted / 0 missing); 0 files newer than the 14:22:40Z start |

Artefacts are in `scratch/`:
- `blind_timeline_sd.log`, `blind_notes_sd.md`, `stage2_seam_notes_sd.md`;
- `sd_blind_symbolic.{py,out}`, `sd_blind_numeric.{py,out}`, `sd_blind_debug.{py,out}`;
- `sd_post_checks.{py,out}`;
- `replay_slow_drift.log`, `pdf_rebuild_sd/` and `snapshot_slow_drift/`.

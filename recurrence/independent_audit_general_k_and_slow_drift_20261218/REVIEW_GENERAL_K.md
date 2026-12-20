# Independent blind referee audit of `recurrence/general_k_analytic_stability/` ("Real frequency response through the polytropic interval", draft of 18 Dec 2026)

**Object:** `recurrence/general_k_analytic_stability/`: the paper (`main.tex` plus `geometry.tex`, `explicit.tex`, `limits.tex`, `thresholds.tex`) and its `verify/` package.
**Date:** 18 December 2026, 13:56–14:21 UTC (report written 14:21–14:30 UTC).
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model hostile referee. I did not write any part of the package.

**Isolation:**
- I wrote only this file and `scratch/` in `recurrence/independent_audit_general_k_and_slow_drift_20261218/`. `REVIEW_SLOW_DRIFT.md` is Audit 2.
- Every other directory was treated as read-only. That includes the package, `track_b_alltime/`, the four CAP packages, `track_b_slow_drift/`, `fable_phase5/` and `alltime_shell_rigidity/`.
- All replays ran on the copy `scratch/snapshot_general_k/`.
- I ran no git, GitHub, network or research-handoff registry commands, and updated no registry.
- The blind protocol is logged with SHA-256 freezes in `scratch/blind_timeline_gk.log`.

---

## 0. Verdict

**Supported as an analytic research draft. No falsification.**
- I re-derived every identity in §2 (the B3 bridge) by hand.
- I independently checked the normalization in §2 numerically. Phase measure, harmonic weights and the sign convention of $W_{nj}$ all agree to $\le 2\times10^{-6}$.
- No displayed formula, constant or exponent that I tested in §§3–7 failed: 61 symbolic checks, 22 blind numerical checks and 11 post-unblind numerical checks.

| Class | Count | Items |
|---|---|---|
| Fatal (F) | 0 | none |
| Substantial gap (SG) | 0 | none |
| Locally repairable gap (LRG) | 3 | LRG-1 (§6.3 uniform polynomial geometry near $p=5$), LRG-2 (§5 vacuum-arc cover near $p=5/2$), LRG-3 (finiteness of a few $\Lambda$ entries in Lemma 3.1 / §4) |
| Formula/sign slip (FS) | 0 | none found in the paper or in `verify/` |
| Exposition/scope (ES) | 8 | ES-1 … ES-8 (§5). ES-1 and ES-2 concern the downstream "weld" claim. |

**The B3 bridge (§2) is correct, and the seam to Paper 5A and to the four CAP packages is clean.** My checks found:
- Paper 5A's centered space, energy product, generator and static kernel are *identical* to §2 after the stated scaling.
- Each CAP package states its theorem for exactly the $(\ell,m)$-block eigenproblem of §2: the same units ($y(0)=1$, $4\pi\int G\,dv=y_+^p$), the same $e^{-i\omega t}$ sign, $g\in L^2(dx\,dv/\varpi)$ on the occupied set, $\Psi\in\dot H^1$, and every $\omega>0$ including thresholds.
- I found no missing normalization, $4\pi$, $2\ell+1$ or magnetic order; no static or zero-mode leak; and no exterior-population mismatch.

The weld therefore gives the following. *Conditional on the CAP packages*, for $k=3/2$ and $k=2$ the centered all-time group $S(t)$ on $\mathcal Y$ has no nonzero eigenfrequency.

**However, the brief's phrase "full 3D non-spherical unconditional open-ball relaxation" is not what the weld yields (ES-1, ES-2):**
- (i) It covers only the two CAP indices.
- (ii) In Paper 5A the spectral hypothesis upgrades the field-variance theorem to strong $L^2_\tau\dot H^1$ slaving of the field to the static response of the slowly evolving invariant projection. This is not decay to equilibrium.
- (iii) For general $k$ the claim is false at some indices: Paper 5A Thm 1.2(2) itself asserts a computer-assisted *nonzero radial gap mode* for $1<k\le1+10^{-10}$ and $1.01\le k\le1.01+10^{-10}$.

The paper itself makes none of these overclaims (see its §1 "Scope" and STATUS "Remaining problem").

---

## 1. Integrity pin (start and end)

| Object | Required SHA-256 | Start 13:56:27Z | End 14:20:49Z |
|---|---|---|---|
| `PACKAGE.sha256` | `70271aedafc6a1052e37762e4fae2a85b2edff6339b213f197b3dcb3d48d80da` | match | match |
| `paper/main.tex` | `48b974f2fce21c158716d861200c679bb1af5eae508b64ac094e749a3e973f4c` | match | match |
| `paper/main.pdf` | `aa68a3f063d29e8cd4cb10a897f7cbfebb40384617dd31706bb202c5e5c98e8a` | match | match |
| `shasum -a 256 -c PACKAGE.sha256` | 15 entries | 15/15 OK | 15/15 OK |
| Unlisted / missing files | — | 0 / 0 | 0 / 0 |
| Files newer than the audit start | — | — | 0 |

The snapshot `scratch/snapshot_general_k/` (`cp -Rp`) verified 15/15 before and after the replay. No `.replay.*` residue remained.

---

## 2. Blind phase

**Protocol.**
- From 13:56:34Z to 14:14:25Z I read only `paper/main.tex` and its four `\input` files.
- At 14:14:25Z I froze `scratch/blind_notes_gk.md` (`148d0a47…8c18b5`) together with all blind scripts and outputs; 9 hashes are in the timeline.
- Stage 2 followed. Before unblinding, I checked the external references the bridge must weld to: Paper 5A §§1–4 and the "conventions" sections of the four CAP packages. Its notes were frozen at 14:16:09Z (`stage2_seam_notes_gk.md`, `c708ac87…4c70`).
- Only then (14:16:09Z) did I open STATUS.md, HANDOFF.md, milestone.json, `verify/AUDIT.md` and `verify/*`.

### 2a. Symbolic checks (`scratch/gk_blind_symbolic.py`, SymPy; 61/61 PASS)
The two initial FAILs were artefacts of my harness: an unreduced $y'''$, and a sqrt simplification. Both were fixed before the freeze.

| Item | Check |
|---|---|
| Pohozaev (3.2) | $\mathcal P'=\frac{5-p}{2(p+1)}r^2y^{p+1}$ |
| Milne system | $\dot m,\dot t,\dot g$; $mt=pr^2y^{p-1}=(1+b_0)d$; $\dot X$ formula; $\dot w,\dot d$; barrier derivative $3w(1/4-b_0)(1-w/2)$ |
| Jets (3.4) | $F'=-f$, $f'=B''=(1+m)g/2s$, $f''$, $(sB)^{(4)}$ exactly as displayed |
| Apsidal section | $D_0=g^2q/(2sa_0)$; **$P_0$ reduction** (first line); last-line inequality = first line − $3t(q-m+1-z_0t)$; **factorization in $(\eta,\sigma)$**; bracket discriminant and roots $7/12,2/3$ |
| Circular curvature | $C_0-\text{(displayed lower bound)}\equiv0$ at $z_0=2/5$. It is an exact identity, and the $z_0$ coefficient is $\le0$. |
| §2 | $-D^2s/s=y^p+M/r^3$ along orbits; pair multiplier; $\nu^4/(\nu^2-z^2)$ identity; $\sum_j\gamma_{\ell j}=1$ with parity, $\ell\le6$; $\gamma_{2,0}=1/4$ |
| Scaling | $\rho=4\pi\sqrt2\,C\,\mathrm B(3/2,k+1)\Psi^p$; the $b$ formula normalizes Lane–Emden; $c_k$ gives $4\pi\rho=y^p$ |
| Plummer | solves LE; $M_\infty=\sqrt3$; $\int r^2y^6=3\sqrt3\pi/16$; $(5-p)R\to32\sqrt3/\pi$; $X\equiv0$; $F/(sF')$; zero-energy inverse $r(v)$ |
| Onsets | $R^{3/2}w_0\to2^{3/2}3^{1/4}$, $R^{7/2}w_1\to3^{9/4}/2^{5/2}$ from Kepler and $R^2m(r_c)\to9/8$ |
| Saddle (7.3) | exponent identity; $J-is=J^{-1/2}(1-ix)$; Laplace–Gaussian closed form (numerically, $d=2.5$) |
| Constants | $d(6)<13/8$; $(13/8)8^{3/2}\max(x-7.7)/x^{3/2}<27/5$; $\log^3(3x)\le100\sqrt x$; $\sum_n m_0^{-3/2}\le6/\sqrt H$ ($H\le1000$); $1200\Lambda^{40}\le\Lambda^{60}$; $[h^{k-1}]_{C^\beta}\le3$ |

### 2b. Numerical checks (`scratch/gk_blind_numeric.py`, SciPy; written from the paper only)

| Test | Result |
|---|---|
| Lemma 3.1 on 7 indices, $p=2.5$…$4.9$: $\max pr^2y^{p-1}\le5$ (4.32 at $p=5/2$), $X\ge0$, Milne barrier, (3.3) | PASS |
| **Phase measure** $\int d\mu\,\langle|V|^2\rangle_\theta=\int pr^2y^{p-1}|V|^2$ with $d\mu=8\pi^2\varpi TJ\,dE\,dJ$, $p=3$, two test fields | ratio **1.000000 / 1.000002** |
| **Sign convention of $W_{nj}$**: $W_{nj}b=\nu^2W_{nj}X$ with $\nu=n\Omega_r+j\Omega_\phi$ (dipole, $n=-4..4$) | rel. err **3.8e-11**; wrong sign detected (0.90) |
| Time reversal $W_{-n,-j}V=W_{nj}V$ on complex $V$; reality on real $V$ | 1e-15 |
| Parseval with $\gamma_{2j}=(3/8,1/4,3/8)$ | 1e-15 at $\lvert n\rvert\le200$ (FAIL at $\lvert n\rvert\le60$ was truncation; `gk_blind_debug.out`) |
| Dipole translation $(b,\mathcal M_{p,1}(0)b)=\|b\|_1^2$, $p=2.5,3,4,4.9$ | ratio 1.00000000 |
| Top eigenvalue of radial $\mathcal M_{p,0}(0)$ on a 10-dim basis (with projection) | 0.603 / 0.591 / 0.388 at $p=2.5/3/4$, all $\le3/4$ |
| Lemma signs $T_E>0$, $\Delta_J>0$, $\pi\le\Delta<2\pi$, $\det D\Psi<0$ on $3\times108$ actions | all hold. $\Delta_E=-T_J$ near radial orbits needed $N=8192$ (`gk_blind_debug2.out`); this was resolution, not the paper. |
| $(5-p)R$ at $p=4.9/4.95/4.98/4.99$ | 17.14/17.37/17.53/17.58 → 17.64 |
| $R^{3/2}\Omega_r$ at $E=0$ (radial; circular) | 3.713…3.721; 3.715…3.721 → 3.7224 |
| $R^{7/2}(\Omega_r-\Omega_\phi)_c$ | 3.25/2.70/2.36/2.24 → 2.0939. The slow approach is exactly the $R^{5-p}$ factor; see ES-6. |
| Parabolic angle $\Delta_\infty(J)$ | in $(\pi,2\pi)$, increasing; $(\Delta_\infty-\pi)/J\to1.07>0$ |

### 2c. Frozen blind verdict
No falsification. Three open seam questions (C1–C3) were carried to Stage 2: the identity of $\mathcal Y$ with Paper 5A, the exterior population, and the CAP conventions.

---

## 3. Stage 2: seam to Paper 5A and the CAP packages (frozen before unblinding)

| Seam item | Finding |
|---|---|
| $\mathcal Y$ and energy product | Paper 5A (track_b_alltime, line 366): $\mathcal Y=\{\Pi q=0,\int(x,v)wq=0\}$, $(q,h)_{\mathcal A}=(q,h)_{\mathcal X}-(\mathcal Kq,\mathcal Kh)_\dot H^1$, $Lq=-D(q+\mathcal J\mathcal K q)$ on $\operatorname{Dom}D$. **Identical** to (2.1), with $E_{\rm dimless}=(E_{\rm ph}-e_0)/a^2$. |
| Field norm / $G$ | Both use $\Delta U=4\pi\rho$ and $\|u\|^2=\int|\nabla u|^2/4\pi$. Phase and field squared norms both scale by $a^4b$ (I re-derived this). |
| Norm equivalence on $\mathcal Y$ | Paper 5A cites LMR coercivity (1-γ). §2 gives an independent proof from (2.4) and compactness. The two are consistent. |
| Static kernel | §2's $q=A_0-(1-\Pi)\mathcal J\Phi$, $(I-\mathcal M(0))\Phi=-\mathcal J^*A_0$ equals Paper 5A eq. (static), including the sign. Solvability uses $\Pi\mathcal J b_i=0$. |
| Exterior | Paper 5A's $S(t)$ acts on $\mathcal Y\subset L^2(\{E<e_0\},w\,dz)$, so "no exterior population" is the correct convention. |
| CAP conventions | radial / dipole v2 / quadrupole / high-degree all state: $(D-i\omega)g=-\varpi D\Psi$, $\Delta\Psi=4\pi\int g$, $g\in L^2(dx\,dv/\varpi)$ on $E<0$, $\Psi=\psi(r)Y_{\ell m}\in\dot H^1$, $y(0)=1$, $4\pi\int G=y^p$, all real $\omega>0$ incl. edges and internal thresholds. This **is** the $(\ell,m)$ block of §2, so no $\mathcal M$-normalization match is required. Where a package states a measure, it agrees: radial package $4\pi^2T\,dh\,d\lambda=8\pi^2TJ\,dJ\,dE$. |
| Coverage | $\ell=0,1,2$ and every $\ell\ge3$; $\omega=0$ by §2 ("$\mathcal Y$ has no static vector"); $\omega<0$ by conjugation; every $\lvert m\rvert\le\ell$ by rotation equivariance (§2). **No gap.** Only $k\in\{3/2,2\}$. |

---

## 4. Result-by-result table

| Result | Claim | Hand derivation | Independent numerics | Verdict |
|---|---|---|---|---|
| §2 scaling | $x=bX$, $v=aV$, $t=(b/a)\tau$; $q_{\rm ph}=a^2q$; norms $\times a^4b$; $\omega_{\rm ph}=(a/b)\omega$ | ✔ | ✔ symbolic | **Correct** |
| §2 group | $\dot q=-D(q+\mathcal J\mathcal K q)$ is attractive linearized VP for $g=\varpi q$; energy conserved; momentum by Newton 3 | ✔ | — | **Correct** |
| §2.1 measure/rotation | $d^3x\,d^3v=8\pi^2JT\,dE\,dJ\,d\theta\,d\text{Haar}$; $\gamma_{\ell j}$; one $m$ suffices | ✔ | ✔ ratio 1.000000 | **Correct** |
| (2.3) $W_{-n,-j}=W_{nj}$ | time reversal | ✔ | ✔ 1e-15 | **Correct** |
| (2.3) boxed test | two-way equivalence incl. phase integrability, no homogeneous part | ✔ | — | **Correct** |
| (2.4) static | $\le3/4$; $\le I$ with equality only at $b_1=M/r^2$; $\le5/\ell(\ell+1)$ | ✔ | ✔ 0.60, ratio 1, max 4.32 | **Correct** |
| §2.2 energy space | translations are the only null directions; first moment $=M\delta_{ij}$; $\mathcal Y$ invariant and unitary; no static vector | ✔ | — | **Correct** |
| Lemma 3.1 | signs, $pr^2y^{p-1}\le5$, $\pi\le\Delta<2\pi$, curvature | ✔ (all identities) | ✔ grids, (Te) to 1e-7 | **Correct**; LRG-3 for some finiteness claims |
| Thm 1.1 / (4.1)–(4.6) | $\|\mathcal M_{p,\ell}(z)\|_{\mathfrak S_1}\le\Lambda^{60}\beta^{-1}\min(H^{-1/2},\lvert z\rvert^{-1/2})$; $L=\lceil(4\Lambda^{60}/\beta)^2\rceil$ | exponent chain $14\to30\to40\to60$ ✔ | constants ✔ | **Correct.** Margin factor 1/4; covers embedded, edge and threshold $\omega$ (bound uniform on the closed half-plane; line densities vanish continuously at support ends because $f_c''<0$ and the radial/vacuum weight is zero for $k>1$) |
| Thm 1.2 interior continuity | §4 continuity observation | ✔ | — | **Correct** |
| Thm 1.2 at $p\to5/2$ | vacuum-arc transversality via $\partial_J^8T$ ($b^{(5)}\sim -c\,x^{p-3}$; coefficient $8!/4!$) | ✔ structure | — | **Plausible; LRG-2** |
| Thm 1.2 at $p\to5$ | Kepler (6.2), (6.3), first variation (6.5)–(6.6), dyadic summation (6.9)–(6.10) | exponents ✔ | ✔ **var1 at $p=4.99$, $b_0>0$: 4e-4**; var2 consistent; package's $p=5$ check reproduced | **Plausible; LRG-1** |
| Thm 1.2 uniform $\eta$ | static bounds + norm continuity; translation test (6.12) with bilinear pairing $M_\infty\delta_{ij}$ | ✔ | ✔ $Wb=\nu^2WX$ | **Correct given the limits** |
| Thm 1.3 onsets | $(5-p)R$, $R^{3/2}w_0$, $R^{7/2}w_1$; minima on $E=0$ | ✔ | ✔ (slow, ES-6); circular edge monotone ✔ | **Correct** |
| Thm 1.3 gap tests at $k\to1$ | $\lambda_1(B_{p,0}(1))>1$ / $\lambda_2(B_{p,1}(1))>1$ ⇔ open-gap mode | ✔ (min–max, strict monotonicity on positive eigenvalues) | — | **Correct.** Sign left open (ES-2) |
| Thm 1.3 exponents | $\xi^2,\xi^2,\xi^2\log(1/\xi)$; $\xi^{4/3},\xi^{4/7},\xi^{4/7}$ | ✔ (dyadic sums, Kepler boxes) | — | **Correct** |
| §7.3 parabolic traces | (7.4) necessary; compact support / super-exponential decay / analytic tails excluded | ✔ (saddle algebra, Laplace positivity) | ✔ symbolic | **Correct**; leaves the problem open, as stated |

---

## 5. Findings

### LRG-1 — §6.3 "polynomial bounds" near $p=5$ (limits.tex lines 377–453)
**Where.** The uniform-in-$p$ Plummer-limit summation needs every geometric input of §4 to be polynomially bounded in $B_0$, with exponents independent of $p$, $B_0$ and $L$.

**Gap.** The three bullets assert this for:
- the turn Hölder constants;
- the $1/2$-Hölder bounds of $D\Psi$ and $1/\det D\Psi$;
- the global inverse-Lipschitz constant;
- the inverse circular curvature, "$m\gtrsim B_0^{-2}$".

None of these exponents is written down. The choice "$C_1$ sufficiently large" in the Cauchy radius $(2+B_0+H+|n|)^{-C_1}$, and the interpolation exponent $\theta$ with $-7(1-\theta)/4+C_2\theta<-1$, depend on them.

**Why not SG.**
- The structure is sound.
- Each claimed bound follows from (6.2), (6.4) and the jets by a routine but long bookkeeping.
- My independent check of the differentiated Kepler first variation at $p=4.99$ with $b_0>0$ matches to $4\times10^{-4}$ (§2b, `gk_post_checks.out`). Before this, the package's own control tested only $p=5$, $b=0$, where $\mathcal F\equiv27/2$ is degenerate.

**Repair.** List explicit exponents per bullet. For example:
- inverse determinant $\lesssim B_0^{?}L^{?}$ from $T_E\Delta_J\gtrsim B_0^{5/2}(1+J)^{-5}$;
- circular curvature from $C_0\ge4a_*^3/9$ with $a_*\gtrsim1$;

and fix $C_1$, $C_2$.

### LRG-2 — §5 vacuum-arc estimate near $p=5/2$ (limits.tex lines 60–90)
**Gap.**
- The near-radial piece (8th derivative) and the analytic piece away from $J=0$ are joined by "a finite cover … finite list of derivative orders … persist for nearby indices by smooth dependence away from the radial corner".
- The sublevel exponent $\alpha$ is therefore not quantified.
- Its uniformity in $p\in[5/2,5/2+\epsilon)$ is asserted rather than shown on the overlap of the two regimes.
- The step "a common positive Hölder exponent for the slices even though $k-1\to0$" then feeds the uniform-in-$\ell$ decay near $5/2$ ("all other estimates … apply with uniform constants"). That step is also not written out.

**Why not SG.** Each ingredient is standard: van der Corput-type sublevel lemmas, and analyticity of the arc for $J>0$, since the $E=0$ orbit with $J>0$ stays strictly inside the star.

**Repair.**
- State $\alpha$ (e.g. $1/8$ from the eighth derivative) and the patch size.
- Write out the Hölder constant's dependence on $H$, which must be at most polynomial for the $\rho$ choice.

### LRG-3 — finiteness of some $\Lambda$ entries (Lemma 3.1; explicit.tex lines 11–35)
**Gap.** Theorem 1.1 is "explicit" only if every entry of the list is finite, and several finiteness proofs are one sentence:
- "compactness and local regular extensions yield the stated bi-Lipschitz bounds" for $\|\Psi^{-1}\|_{[1]}$;
- "These signs extend through the center by the series" for $\det D\Psi<0$ at $E=-1$, where $T_E$, $\Delta_J$ and $T_J$ all have harmonic-core limits;
- the $J^4$-weighted $1/2$-Hölder quotient for $\chi(\theta)$.

**Supporting checks.**
- I checked the centre by hand for $V=r^2/6+\alpha r^4$. The action Hessian $\propto\begin{psmallmatrix}24&12\\12&4\end{psmallmatrix}$ has determinant $-48\ne0$, so $\det D\Psi\ne0$ there.
- For near-radial orbits $|\chi-\chi'|\lesssim d/J$, giving $J^4|\chi-\chi'|/d^{1/2}\lesssim J^3d^{1/2}$, which is finite.

**Repair.** A short appendix giving the leading-order centre expansion and the near-radial $\chi$ estimate.

### ES notes

| ID | Note |
|---|---|
| **ES-1 (scope of the weld)** | §2 + Paper 5A + the four CAP packages give *only*: for $k\in\{3/2,2\}$, no nonzero eigenfrequency of $S(t)$ on $\mathcal Y$. This is conditional on the CAP packages, which are audited separately. Paper 5A then converts this into (i) strong $L^2_\tau\dot H^1$ convergence of the normalized field to $V(\tau)=\mathcal R A(\tau)$ along every subsequence (Thm 1.1) and (ii) Cor. "windows". Neither is decay to equilibrium, $A(\tau)$ need not vanish, and the statements hold for $\mathcal D(f_0)=O(\delta^2)$ launches. Any summary calling this "unconditional open-ball relaxation" should be corrected. |
| **ES-2 (cross-package consistency at $k\to1$)** | Paper 5A Thm 1.2(2) asserts a computer-assisted radial gap mode for $1<k\le1+10^{-10}$. By this paper's Thm 1.3 equivalence and Thm 1.2 norm continuity, that implies $\lambda_1(B_{5/2,0}(1))\ge1$. STATUS/HANDOFF call these signs "unresolved" and propose to "seek an analytic sign" without citing this. Cite it; it also shows that a uniform all-$k$ exclusion is false. |
| ES-3 | Thm 1.1 writes $\omega_*(k,\ell)=(a/b)L$, which has no $\ell$-dependence. Write $\omega_*(k)$. |
| ES-4 | $L$ is astronomically large ($\Lambda\ge100\Rightarrow L\ge1.6\times10^{241}\beta^{-2}$) and blows up at both ends ($\beta\to0$, $\Lambda\ge R^2\to\infty$). It is not uniform in $k$. The only uniform statement is the qualitative one in Thm 1.2. The paper says "deliberately large"; also say "not uniform in $k$". |
| ES-5 | Symbol overloading: $L$ (cutoff, dyadic scale, $J^2$); $a$ (velocity unit, binding energy, acknowledged); $d$ (action distance, $mw$, dyadic index, exponent $3/2$ or $7/2$); $D$ (generator, line density $D_{nj}$, $D_0$, $D_c$, $D_J$); $V$ (radial field, Binet potential); $\mathcal M$ vs $M$. |
| ES-6 | The onset limits converge only like $R^{5-p}=e^{(5-p)\log R}$. At $p=4.99$, $R^2m(r_c)=1.202$ against the limit $9/8$, and $R^{7/2}w_1=2.24$ against 2.09 (mine; the package's `profile.py` gives the same 2.23648). Remark on this in Thm 1.3 so the constants are not read as accurate at moderate $p$. |
| ES-7 | Thm 1.3 table row "Fixed $5/2\le p<5$" vs STATUS "at the lower endpoint". STATUS undersells this; the paper is right. |
| ES-8 | §2 cites only [twist] and [alltime]. Since the bridge's purpose is the block test of (2.3), a sentence stating that the CAP packages' systems coincide with that block would make the weld self-documenting. |

---

## 6. Replay of `verify/reproduce.sh` on the snapshot

`sh verify/reproduce.sh` (pdfTeX 1.40.29, TeX Live 2026, Python 3.10.14) passed in 2.4 s.
- 15/15 manifest before and after.
- `profile.py`, `plummer.py` and `checks.py` all pass.
- 9/9 negative controls were rejected with their exact expected reason.
- Three pdfLaTeX passes gave **zero final warnings, missing characters or boxes**.
- The rebuilt PDF is **byte-identical** to the pinned `main.pdf` (`cmp` silent).

Log: `scratch/replay_general_k.log`.

The package's diagnostics are spot checks: exact rationals and two float probes. My blind scripts are independent of them and cover more ground: the $8\pi^2$ phase measure, the $W_{nj}$ sign, the static spectra, (Te), $p<5$ with $b_0>0$, and the apsidal $\lambda$ formula.

---

## 7. End-of-audit hash pin

| Object | SHA-256 at 14:20:49Z |
|---|---|
| `PACKAGE.sha256` | `70271aedafc6a1052e37762e4fae2a85b2edff6339b213f197b3dcb3d48d80da` (= required) |
| `paper/main.tex` | `48b974f2fce21c158716d861200c679bb1af5eae508b64ac094e749a3e973f4c` (= required) |
| `paper/main.pdf` | `aa68a3f063d29e8cd4cb10a897f7cbfebb40384617dd31706bb202c5e5c98e8a` (= required) |
| Manifest | 15/15 OK; listing identical; 0 files newer than the audit start |

Artefacts are in `scratch/`:
- `blind_timeline_gk.log`, `blind_notes_gk.md`, `stage2_seam_notes_gk.md`;
- `gk_blind_symbolic.{py,out}`, `gk_blind_numeric.{py,out}`, `gk_blind_debug*.{py,out}`;
- `gk_post_checks.{py,out}`, `gk_post_edge_debug.{py,out}`;
- `replay_general_k.log` and `snapshot_general_k/`.
